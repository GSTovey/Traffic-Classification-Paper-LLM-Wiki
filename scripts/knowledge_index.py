"""Build registered-paper views. Without --write this is a read-only integrity check."""
import argparse
import collections
import hashlib
import json
import re
import sys
import unicodedata
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
DASH = Path("00-dashboard")
FIELDS = ("research_area", "task", "method", "dataset")
FIELDS_CN = ("方向", "任务", "方法", "数据")
WIKI = re.compile(r"\[\[([^#|\]\n]+)")
START = "<!-- knowledge-index:start -->"
END = "<!-- knowledge-index:end -->"


def canonical(value):
    return re.sub(r"[-_\s]+", "-", unicodedata.normalize("NFC", value.strip()).casefold())


def alias_map(config):
    result = {}
    for field in FIELDS:
        result[field] = {}
        for key, terms in config[field].items():
            for term in [key, *terms]:
                other = result[field].setdefault(canonical(term), key)
                if key != other:
                    raise ValueError(f"同义词冲突 {field} {term}")
    return result


def read_yaml(text):
    header, delim, body = text.partition("\n---\n")
    if not delim or not header.startswith("---\n"):
        raise ValueError("缺少 YAML 分隔符")
    return yaml.safe_load(header[4:]), body


def view(path, content, changes):
    original = path.read_text() if path.is_file() else ""
    block = f"{START}\n{content.strip()}\n{END}"
    if not original:
        updated = block + "\n"
    else:
        if original.count(START) != 1 or original.count(END) != 1 or original.index(END) < original.index(START):
            raise ValueError(f"拒绝覆盖未标识的内容 {path}")
        updated = original.partition(START)[0] + block + original.partition(END)[2]
    if updated != original:
        changes[path] = updated


def registered(root):
    rows = []
    for line in (root / DASH / "paper-registry.md").read_text().splitlines():
        if not re.match(r"^\|\s*(?:\d+|NEW)\s*\|", line):
            continue
        parts = re.split(r"(?<!\\)\|", line)
        target = WIKI.search(line)
        if not target or len(parts) < 10:
            raise ValueError("注册行格式错误 " + line[:56])
        key = target[1].rstrip("\\").removeprefix("03-paper-notes/").removesuffix(".md")
        if "/" in key or key in ("", ".", ".."):
            raise ValueError(key)
        rows.append((key, parts[7].strip()))
    if not rows or len({r[0] for r in rows}) != len(rows):
        raise ValueError("注册笔记为空或重复")
    return rows


def build(root):
    aliases = alias_map(json.loads((root / DASH / "term-aliases.json").read_text()))
    rows = registered(root)
    notes = {}
    used = set()
    queue = {s.rstrip("\\").split("/")[-1].removesuffix(".md") for s in
             WIKI.findall((root / DASH / "reading-queue.md").read_text())}
    for key, filename in rows:
        path = root / "03-paper-notes" / (key + ".md")
        data, body = read_yaml(path.read_text())
        if data.get("type") != "paper" or key not in queue:
            raise ValueError(f"非论文或缺阅读队列 {key}")
        for field, folder in [("pdf", "00-inbox/PDFs"), ("mineru_md", "02-parsed-markdown")]:
            loc = Path(data[field])
            if loc.parent != Path(folder) or not (root / loc).is_file() or not (root / loc).stat().st_size:
                raise ValueError(f"原始路径错误 {key} {loc}")
            if field == "pdf" and loc.stem != filename:
                raise ValueError(f"注册 PDF 名称不符 {key}")
        uid = data.get("paper_id")
        if uid:
            if not re.fullmatch(r"TP-\d{5,}", str(uid)) or uid in used:
                raise ValueError(f"论文标识错误或重复 {uid}")
            used.add(uid)
        notes[key] = (path, data, body)
    serial = max([int(i[3:]) for i in used] or [0])
    changes, metadata = {}, {}
    lookup = collections.defaultdict(lambda: collections.defaultdict(set))
    unmatched = collections.Counter()
    cross = collections.defaultdict(set)
    targets = {k for k, _ in rows}
    for key, (path, data, body) in notes.items():
        uid = data.get("paper_id")
        original = path.read_text()
        if not uid:
            serial += 1
            uid = f"TP-{serial:05}"
            if "paper_id" in data:
                raise ValueError(f"已存在空标识，需核查 {key}")
            changes[path] = original.replace("\n---\n", f"\npaper_id: {uid}\n---\n", 1)
        values = {"raw_terms": {f: data.get(f, []) for f in FIELDS}}
        for field in FIELDS:
            raw = data.get(field) or []
            raw = raw if isinstance(raw, list) else [raw]
            values[field] = []
            for term in raw:
                if not isinstance(term, str):
                    raise ValueError(f"非文本字段 {key} {field}")
                name = aliases[field].get(canonical(term))
                if name:
                    lookup[(field, name)][term].add(uid)
                    values[field].append(name)
                else:
                    unmatched[(field, term)] += 1
            values[field] = sorted(set(values[field]))
        metadata[uid] = dict(note=key, level=data["reading_level"], **values)
        for target in WIKI.findall(body):
            if target.startswith(("00-inbox/", "02-parsed-markdown/", "01-mineru-output/")):
                continue
            other = target.rstrip("\\").split("/")[-1].removesuffix(".md")
            if other in targets and key != other:
                cross[key].add(other)
    mapping = {d["note"]: uid for uid, d in metadata.items()}
    for uid, d in metadata.items():
        d["cites_notes"] = sorted(mapping[k] for k in cross[d["note"]])
    topics = json.loads((root / DASH / "topic-supplement.json").read_text())
    for uid, topic in topics.items():
        metadata[uid]["supplementary_topic"] = topic
    index = root / DASH / "paper-entities.json"
    if index.exists():
        previous = json.loads(index.read_text())
        if set(previous) - set(metadata):
            raise ValueError("已有论文 ID 消失，检查改名或登记记录")
        for uid,d in previous.items():
            if d["note"] in mapping and mapping[d["note"]] != uid:
                raise ValueError("已有笔记 ID 变更 " + uid)
    payload = json.dumps(metadata, ensure_ascii=False, indent=1, sort_keys=True) + "\n"
    if not index.exists() or index.read_text() != payload:
        changes[index] = payload
    lines = ["# 领域术语与论文检索", "", "[[research-workbench|工作台]] · [[paper-catalog|按编号找论文]]",
             "", "按主笔记原始字段整项匹配，折叠大小写、连字符、下划线和空格。只合并词典中声明的别名。计数表示字段提及，可能包括比较对象。未知版本、子任务和派生语料不能据此认定同源。"]
    for field, label in zip(FIELDS, FIELDS_CN):
        lines.extend(["", "## " + label, "", "| 规范名 | 命中的原词 | 篇数 | 论文编号 |", "| --- | --- | ---: | --- |"])
        for f, name in sorted(lookup):
            if field != f:
                continue
            synonyms = lookup[f, name]
            ids = sorted(set.union(*synonyms.values()))
            refs = " ".join("[[03-paper-notes/" + metadata[u]["note"] + "\\|" + u + "]]" for u in ids)
            terms = "、".join(sorted(synonyms)).replace("|", "\\|")
            lines.append(f"| {name} | {terms} | {len(ids)} | {refs} |")
    lines.extend(["", "## 补充主题", "", "对没有精确命中词典的长尾描述，按研究范围单独归类。主题仅供检索，不改变原论文任务，也不证明实验可比。"])
    for title in sorted(set(topics.values())):
        links = ["[[03-paper-notes/" + metadata[uid]["note"] + "|" + uid + "]]"
                 for uid in sorted(topics) if topics[uid] == title]
        lines.extend(["", "### " + title, "", " · ".join(links)])
    untagged = [uid for uid, d in metadata.items() if uid not in topics and not any(d[f] for f in FIELDS)]
    if untagged:
        lines.extend(["", "## 待分主题", "", " · ".join(untagged)])
    lines.extend(["", "## 同义词待复核", "", "以下为高频未映射词的候选清单，按出现次数排序。原值保留于 YAML。",
                  "", "| 字段 | 原值 | 次数 |", "| --- | --- | ---: |"])
    for (field, term), count in sorted(unmatched.items(), key=lambda it: (-it[1], it[0])):
        if count >= 3 and term not in ("unknown", "论文未明确说明"):
            lines.append(f"| {field} | {term.replace('|', '／')} | {count} |")
    view(root / DASH / "term-index.md", "\n".join(lines), changes)
    lines = ["# 论文目录", "", "[[research-workbench|工作台]] · [[term-index|术语反查]]",
             "", "编号随论文保留。规范词缺项时查看论文原字段。出链只统计指向其他注册主笔记的 Wiki 链接。",
             "", "| 编号 | 主笔记 | 深度 | 任务 | 数据集 | 出链 |", "| --- | --- | --- | --- | --- | ---: |"]
    for uid, d in sorted(metadata.items()):
        key = d["note"]
        title = str(notes[key][1].get("title_original") or key).replace("|", "／").replace("\n", " ").replace("]", "］").replace("[", "［")
        if d.get("supplementary_topic"):
            title += "（主题：" + d["supplementary_topic"] + "）"
        lines.append(f"| {uid} | [[03-paper-notes/{key}\\|{title}]] | {d['level']} | {'、'.join(d['task']) or '—'} | {'、'.join(d['dataset']) or '—'} | {len(d['cites_notes'])} |")
    view(root / DASH / "paper-catalog.md", "\n".join(lines), changes)
    return changes, metadata


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="补新 ID 和同步派生索引")
    parser.add_argument("--root", type=Path, default=ROOT)
    args = parser.parse_args()
    from vault_audit import LEDGER, audit_vault
    root = args.root.resolve()
    evidence = [json.loads(row) for row in (root / LEDGER).read_text().splitlines() if row.strip()]
    changed, records, _ = audit_vault(root, evidence)
    if args.write:
        for path, text in changed.items():
            path.write_text(text)
    print(f"{len(records)} 篇注册论文，{'已写入' if args.write else '待同步'} {len(changed)} 个文件")
    sys.exit(int(not args.write and bool(changed)))
