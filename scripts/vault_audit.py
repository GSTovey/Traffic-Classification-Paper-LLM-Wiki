"""Whole-vault checks and generated views. No inference of scientific approval."""
import hashlib
import json
import re
import subprocess
from collections import Counter
from pathlib import Path

from knowledge_index import DASH, build, read_yaml, view

LEDGER = Path("09-claims/evidence-ledger.jsonl")
INDEX = LEDGER.with_name("proposition-index.md")
SOURCE = "EV-V2-SWEET-SPLIT"
DOMAINS = ["04-concepts", "05-methods", "06-tasks", "07-surveys", "08-comparisons",
           "09-claims", "12-research-fronts", "13-datasets", "14-evaluation-protocols",
           "15-features", "16-research-problems"]
PAIR = {"0802", "0803", "0804"}


def cell_check(records, source_pages, index):
    """Tables 4/5 each have two tasks × two update modes × AC and F1."""
    rows = []
    for page in source_pages:
        choices = re.findall(r"ET-BERT[ \t]+((?:\d+\.\d+[ \t]+){7}\d+\.\d+)(?![ \t]+\d+\.\d+)", page)
        if len(choices) != 1 or "TLS-120" not in page or "Unfrozen" not in page:
            raise ValueError("Sweet Danger 表头或 ET-BERT 行不唯一，需对照 PDF")
        rows.append(choices[0].split())
    for mode, offset in [("F", 4), ("U", 6)]:
        item = records["EV-20261228-0801-" + mode]
        expected = [r[offset:offset+2] for r in rows]
        pairs = re.findall(r"(\d+\.\d+) / (\d+\.\d+)", item["reported_result"])
        if [list(t) for t in pairs] != expected:
            raise ValueError(f"Sweet Danger {mode} 错列或数值变化")
    proposed = [line for line in index.splitlines() if line.startswith("| CLM-0801 |")]
    if not proposed or re.findall(r"(\d+\.\d+)%", proposed[0]) != [r[j] for j in (5, 7) for r in rows]:
        raise ValueError("CLM-0801 与 PDF 表 4–5 不匹配")


def check_evidence(root, records, index):
    signed = index.partition("## 正式命题\n")[2].partition("\n## ")[0]
    baseline = json.loads((root / "09-claims/review-20261228.json").read_text())
    for key, review in baseline.items():
        if review["source"] not in records:
            raise ValueError(f"复核来源缺失 {key}")
        row = next((l for l in signed.splitlines() if l.startswith("| " + key + " |")), "")
        if not row:
            raise ValueError(f"历史命题缺失 {key}")
        if key == "CLM-0003":
            if ("暂停引用" not in row or "CLM-0801" not in row
                    or "| superseded |" not in row or not records[SOURCE].get("citation_hold")):
                raise ValueError("CLM-0003 停用标记缺失，签审替代时需同步修订回归规则")
        elif hashlib.sha256(row.encode()).hexdigest() != review["original_digest"]:
            history = index.partition("## 签审历史")[2]
            if row.split("|")[-2].strip() <= "2026-12-28" or key not in history:
                raise ValueError(f"{key} 签审行变化，需更新审核日期和签审历史")
    reviews = json.loads((root / "09-claims/semantic-checks-20261228.json").read_text())
    for rid, audit in reviews.items():
        current = records.get(rid, {})
        cl = audit["claim"]
        if (current.get("status") != "verified" or current.get("claim_id") != cl
                or current.get("source_sha256") != audit["source_sha256"]):
            raise ValueError(f"{rid} 已签审来源、归属或状态变化")
        row = next((s for s in signed.splitlines() if s.startswith("| " + cl + " |")), "")
        if rid not in row:
            raise ValueError(f"{rid} 缺签审命题的证据回指")
        if cl[-4:] in PAIR and "| superseded |" not in row:
            raise ValueError(f"{cl} 不得将已被反例排除的全称命题作为支持结论")
        if re.match(r"^\d+\s+设备图库", current["conditions"]["metric"]):
            raise ValueError(f"{rid} 指标混入拆列后的样本规模")
    pdfs = {}
    for rid, record in records.items():
        source = root / record["source_document"]
        if source not in pdfs:
            pdfs[source] = hashlib.sha256(source.read_bytes()).hexdigest()
        if record.get("source_sha256") != pdfs[source]:
            raise ValueError(f"{rid} 来源校验和不符或缺失")
        note = root / record["source_note"]
        if not note.is_file():
            note = Path(str(note) + ".md")
        if not note.is_relative_to(root / "03-paper-notes"):
            raise ValueError(f"{rid} 非主库来源")
        fm, _ = read_yaml(note.read_text())
        if fm.get("type") == "paper" and (root / fm["pdf"]) != source and source.suffix == ".pdf":
            raise ValueError(f"{rid} 论文与 PDF 对应错误")
        page = record["source_locator"].get("page")
        if page and not re.search(r"\d[\d\s、,，–—\-]*页|(?:\bp{1,2}\.|page)\s*\d+|^\d+$", page, re.I):
            raise ValueError(f"{rid} 页码疑似正文片段 {page}")
        if record.get("citation_hold") and any(rid in l and "暂停引用" not in l for l in signed.splitlines()):
            raise ValueError(f"{rid} 不可用于新增正式判断")
        if rid.startswith("EV-20261228-") and record["claim_id"][4:] in PAIR:
            refs = record["counterevidence_ids"]
            if not refs:
                raise ValueError(f"{rid} 缺反例")
            for oid in refs:
                other = records[oid]
                if (rid not in other["counterevidence_ids"] or other["claim_id"] != record["claim_id"]
                        or {record["polarity"], other["polarity"]} != {"supports", "challenges"}):
                    raise ValueError(f"{rid} 方向或反向引用不一致")
    src = root / records[SOURCE]["source_document"]
    raw = subprocess.check_output(["pdftotext", "-layout", "-f", "9", "-l", "10", str(src), "-"])
    pages = raw.decode().split("\f")
    cell_check(records, [pages[1], pages[0]], index)
    for rid, audit in reviews.items():
        if audit.get("approved_digest") != semantic_digest(records[rid]):
            raise ValueError(f"{rid} 已核验读数或适用条件变化，请核对原表与签审历史")
    return len(pdfs)


def register(records):
    lines = ["# 实验条件与反证", "", "[[research-workbench|工作台]] · [[proposition-index|签审状态]] · [[evidence-review-20261228|逐项复核]]",
             "", "按命题分组。方向只对对应命题成立。相同谱系不累加为独立验证。旧签审的暂停项不展示旧数值。"]
    for rid, r in sorted(records.items(), key=lambda kv: (kv[1]["claim_id"], kv[0])):
        c = r["conditions"]
        loc = r["source_locator"]
        page = re.search(r"\d+", loc.get("page", ""))
        anchor = "#page=" + page[0] if page and r["source_document"].endswith(".pdf") else ""
        lines += ["", "## " + rid, ""]
        if r.get("citation_hold"):
            lines.append("**暂停引用**。" + r["citation_hold"] + " [[evidence-review-20261228#四格复核|修订案]]")
            continue
        note = r["source_note"].removesuffix(".md")
        lines += [f"**{r['claim_id']}** · {r['status']} · {r['polarity']} · {r['directness']} · [[{note}|主笔记]] · [[{r['source_document']}{anchor}|原文]] " + "，".join(loc.values()),
                  "", r["reported_result"], "",
                  f"- 任务与数据　{c['task']}。{c['dataset']}",
                  f"- 观测位置与单位　{c['observation_point']} / {c['observation_unit']}",
                  f"- 输入与划分　{c['input']} / {c['split']}",
                  f"- 指标与边界　{c['metric']}。{c['scope']}",
                  "- 研究谱系　" + "、".join(r["study_lineage"]) + "。数据谱系　" + "、".join(r["data_lineage"])]
        if r["counterevidence_ids"]:
            lines.append("- 反向证据　" + "、".join("[[#" + x + "]]" for x in r["counterevidence_ids"]))
    return "\n".join(lines)


def semantic_digest(record):
    content = {key: record[key] for key in ("claim_id", "reported_result", "source_locator",
               "conditions", "study_lineage", "data_lineage", "directness", "polarity",
               "counterevidence_ids", "reviewed_by", "reviewed_on")}
    return hashlib.sha256(json.dumps(content, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def functional_gaps(text, mapped=None):
    """Check section function, using exact alternate titles only where explicitly reviewed."""
    topics = {"3.4": "问题发现|问题提出|问题定义|动机",
              "3.5": "假设|可检验|科学问题", "13": "叙事|写作|故事"}
    gaps = []
    headings = list(re.finditer(r"^(#{1,6}) +([^\n]+)", text, re.M))
    for key, topic in topics.items():
        for j, heading in enumerate(headings):
            title = heading[2].strip()
            if mapped:
                if title != mapped[key]:
                    continue
            elif not (re.match(r"§?\s*" + re.escape(key) + r"\b", title) and re.search(topic, title)):
                continue
            end = next((h.start() for h in headings[j+1:] if len(h[1]) <= len(heading[1])), len(text))
            content = re.sub(r"(?m)^(?:>|#|\|[-: |]+\|).*", "", text[heading.end():end])
            if len(content.strip()) >= 25:
                break
        else:
            gaps.append(key)
    return gaps


def reading(root, meta, records):
    mapping = json.loads((root / DASH / "deep-semantic-review.json").read_text())
    if set(mapping) - set(meta):
        raise ValueError("已复核笔记缺少稳定 ID")
    count = 0
    lines = ["# 定向补读与维护清单", "", "[[research-workbench|工作台]] · [[mechanism-comparisons|对读材料]]",
             "", "## 优先按问题补读", "",
             "1. 先核 [[environment-crossing|平台混杂]]。对照 ACK、同流隔离和网络条件，确认原始标签与采集平台能否交叉。",
             "2. 再核 [[decision-or-representation|决策与表示]]。按目标域可用信息重排论文，单列不更新和仅阈值更新。",
             "3. 盘点 [[stopping-cost|早期决策]] 的起点与未决样本。没有完整访问分母时维持待评估。",
             "", "## 解析范围与深读段落", "",
             "[[deep-semantic-review|深读语义复核]]保留等价章节。脚本检查已核对的标题、正文存在性及 PDF 版本，其他条目按编号与功能词初筛。仅首页解析是资料覆盖标记，研究结论以原 PDF 为准。",
             "", "| 论文 | 等级 | 核查点 |", "| --- | --- | --- |"]
    for uid, info in sorted(meta.items()):
        k = info["note"]
        fm, body = read_yaml((root / "03-paper-notes" / (k + ".md")).read_text())
        flags = []
        if fm.get("extraction_scope") == "title-page":
            flags.append("首页解析")
        if info["level"] in ("L3", "L4"):
            entry = mapping.get(uid)
            if entry:
                if hashlib.sha256((root / fm["pdf"]).read_bytes()).hexdigest() != entry["pdf_sha256"]:
                    raise ValueError(f"{uid} 语义复核的 PDF 版本变化")
                if not 1 <= entry["page"] or "#page=" + str(entry["page"]) not in body:
                    raise ValueError(f"{uid} 原文定位缺失")
            missing = functional_gaps(body, entry["headings"] if entry else None)
            if entry and missing:
                raise ValueError(f"{uid} 复核章节缺失或为空 {missing}")
            count += bool(missing)
            if missing:
                flags.append("未匹配章节 " + "、".join(missing))
        if flags:
            lines.append(f"| [[03-paper-notes/{k}\\|{uid} · {k[:48]}]] | {info['level']} | {'。'.join(flags)} |")
    lines.insert(12, f"深读结构待核 {count} 篇。本轮已有逐篇记录 {len(mapping)} 篇。")
    return "\n".join(lines)


def check_table(text, label):
    width = None
    for i, line in enumerate(text.splitlines(), 1):
        if not line.startswith("|"):
            width = None
            continue
        size = len(re.split(r"(?<!\\)\|", line)) - 1
        if width is not None and width != size:
            raise ValueError(f"{label}:{i} 表格错列，检查千分位、公式或 Wiki 别名")
        width = size


def check_links(root, meta):
    registered = {d["note"] for d in meta.values()}
    paths = [root / "03-paper-notes" / (d["note"] + ".md") for d in meta.values()]
    paths.extend(p for f in DOMAINS for p in (root / f).glob("*.md"))
    paths.extend(p for p in (root / DASH).glob("*.md") if p.stem not in ("log", "quality-check-report"))
    bare = Counter(p.stem for p in paths)
    bare.update(p.stem for p in (root / DASH).glob("*.md") if p.stem in {"quality-check-report", "log"})
    bare.update(p.name for p in (root / "00-inbox/PDFs").glob("*.pdf"))
    bare.update(p.stem for f in ("10-outputs/key-figures", "10-outputs") for p in (root / f).glob("*.md"))
    for p in (root / "03-paper-notes").glob("*.md"):
        if not bare[p.stem]:
            bare[p.stem] = 1
    for p in paths:
        body = p.read_text()
        body = re.sub(r"(?ms)^([~\x60]{3,})[^\n]*\n.*?^\1\s*$", "", body)
        body = re.sub(r"(?s)<!-- evidence-governance:archive:start -->.*?<!-- evidence-governance:archive:end -->", "", body)
        check_table(body, p.name)
        if p.parent.name == "03-paper-notes":
            for marker in ("网络流量安全任务存在挑战", "原始网络数据 → 论文定义", "按摘要所述方法处理", "具体模块、数据划分和数值结果以"):
                if marker in body:
                    raise ValueError(f"{p.name} 仍含通用模板段落 {marker}")
        body = re.sub(r"\x60[^\x60\n]+\x60", "", body)
        for raw in re.findall(r"\[\[([^\]#|\n]+)(?:#|\||\]\])", body):
            key = raw.rstrip("\\")
            if key.startswith("11-my-papers/") or key in ("my-research-thread", "my-paper-registry"):
                raise ValueError(f"{p.name} 指向隔离区")
            if key.removesuffix(".md") in registered and p.stem not in {"claim-migration-map", "front-review-2026-11-18", "weight-audit-2026-09-29"}:
                raise ValueError(f"{p.name} 笔记与解析稿同名，请指明目录 {key}")
            if "/" not in key and bare[key] == 1:
                continue
            if not (root / key).is_file() and not (root / (key + ".md")).is_file():
                raise ValueError(f"{p.name} 链接缺失或重名 {key}")
    return len(paths)


def audit_vault(root, records):
    changes, meta = build(root)
    v2 = {r["record_id"]: r for r in records if r.get("schema_version") == 2}
    count = check_evidence(root, v2, (root / INDEX).read_text())
    view(root / DASH / "experiment-register.md", register(v2), changes)
    view(root / DASH / "reading-priorities.md", reading(root, meta, v2), changes)
    return changes, meta, count
