"""Run against the installed vault without modifying documents."""
import copy
import json
import unittest
from unittest.mock import patch

from knowledge_index import ROOT, alias_map, build, canonical
from vault_audit import INDEX, LEDGER, SOURCE, check_evidence, check_links, register


class VaultTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.index = (ROOT / INDEX).read_text()
        cls.rows = {r["record_id"]: r for r in map(json.loads, (ROOT / LEDGER).read_text().splitlines())
                    if r.get("schema_version") == 2}

    def test_current_sources(self):
        self.assertGreater(check_evidence(ROOT, self.rows, self.index), 0)

    def test_swapped_column_rejected(self):
        records = copy.deepcopy(self.rows)
        r = records["EV-20261228-0801-F"]
        r["reported_result"] = r["reported_result"].replace("17.5 / 10.2", "96.8 / 97.0")
        with self.assertRaisesRegex(ValueError, "错列"):
            check_evidence(ROOT, records, self.index)

    def test_old_value_in_proposition(self):
        with self.assertRaisesRegex(ValueError, "CLM-0801"):
            check_evidence(ROOT, self.rows, self.index.replace("10.2%", "97.0%"))

    def test_wrong_pdf(self):
        rows = copy.deepcopy(self.rows)
        rows[SOURCE]["source_sha256"] = "a" * 64
        with self.assertRaisesRegex(ValueError, "校验和"):
            check_evidence(ROOT, rows, self.index)

    def test_unusable_locator(self):
        rows = copy.deepcopy(self.rows)
        rows["EV-20261207-0713"]["source_locator"]["page"] = "DRAWNAPART 4.44%"
        with self.assertRaisesRegex(ValueError, "页码"):
            check_evidence(ROOT, rows, self.index)

    def test_missing_reverse_reference(self):
        rows = copy.deepcopy(self.rows)
        rows["EV-20261228-0802-B"]["counterevidence_ids"] = []
        with self.assertRaisesRegex(ValueError, "反例|反向"):
            check_evidence(ROOT, rows, self.index)

    def test_hold_is_enforced(self):
        rows = copy.deepcopy(self.rows)
        self.assertNotIn(rows[SOURCE]["reported_result"], register(rows))
        rows[SOURCE]["citation_hold"] = ""
        with self.assertRaisesRegex(ValueError, "停用"):
            check_evidence(ROOT, rows, self.index)

    def test_no_unmarked_alias_merge(self):
        cfg = json.loads((ROOT / "00-dashboard/term-aliases.json").read_text())
        terms = alias_map(cfg)
        self.assertEqual(terms["task"][canonical("traffic classification")], "traffic-classification")
        self.assertNotEqual(terms["dataset"]["iscx-vpn"], terms["dataset"]["iscx-vpn-app"])
        cfg["task"]["other"] = ["traffic classification"]
        with self.assertRaisesRegex(ValueError, "同义词"):
            alias_map(cfg)

    def test_repeatable_index_and_links(self):
        changes, records = build(ROOT)
        self.assertFalse(changes)
        self.assertGreater(check_links(ROOT, records), len(records))

    def test_split_thousands(self):
        from vault_audit import check_table
        check_table("| 结果 | 来源 |\n| --- | --- |\n| 21,000 | [[note\\|原文]] |", "ok")
        with self.assertRaisesRegex(ValueError, "表格错列"):
            check_table("| 结果 | 来源 |\n| --- | --- |\n| 21 | 000 | 原文 |", "bad")

    def test_wrong_section_functions(self):
        from vault_audit import functional_gaps
        sample = "## 13. 未来工作\n" + "文" * 40
        self.assertIn("13", functional_gaps(sample))
        self.assertIn("13", functional_gaps("## 13. 写作叙事\n"))
        sample = "## 14. 叙事分析\n" + "文" * 40
        self.assertNotIn("13", functional_gaps(sample, {"3.4":"a","3.5":"b","13":"14. 叙事分析"}))

    def test_counterexample_not_consensus(self):
        rows = [s.replace("| superseded |", "| supported |") if s.startswith("| CLM-0804 |") else s
                for s in self.index.splitlines()]
        with self.assertRaisesRegex(ValueError, "全称命题"):
            check_evidence(ROOT, self.rows, "\n".join(rows))

    def test_gallery_count_not_a_metric(self):
        rows = copy.deepcopy(self.rows)
        rows["EV-20261207-0713"]["conditions"]["metric"] = "022 设备图库"
        with self.assertRaisesRegex(ValueError, "指标"):
            check_evidence(ROOT, rows, self.index)

    def test_broken_link(self):
        _, records = build(ROOT)
        original = type(ROOT).read_text
        def broken(p, *a, **kw):
            text = original(p, *a, **kw)
            return text + "\n[[missing-vault-test-target]]\n" if p.stem == "research-map" else text
        with patch.object(type(ROOT), "read_text", broken):
            with self.assertRaisesRegex(ValueError, "missing-vault-test-target"):
                check_links(ROOT, records)


if __name__ == "__main__":
    unittest.main()
