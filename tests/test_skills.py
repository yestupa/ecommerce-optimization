"""Static checks and black-box examples. Run with python3 -m unittest discover -s tests -v."""
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
PROFIT = "store-profit-calculator"
INVENTORY = "store-inventory"
AB = "ecommerce-ab-testing"
TRACKING = "store-tracking-audit"


def cli(folder, *args, error=False):
    script, = (folder / "scripts").glob("*.py")
    result = subprocess.run([sys.executable, str(script), *map(str, args)],
                            cwd=folder, capture_output=True, text=True, timeout=10)
    if error:
        if result.returncode == 0 or "Traceback" in result.stderr:
            raise AssertionError(result)
        return result.stderr
    if result.returncode:
        raise AssertionError(result.stderr)
    return json.loads(result.stdout)


class Catalog(unittest.TestCase):
    def test_metadata_and_index(self):
        descriptions = set()
        readme = (ROOT / "README.md").read_text(encoding="utf8")
        for folder in SKILLS.iterdir():
            with self.subTest(skill=folder.name):
                data = (folder / "SKILL.md").read_text(encoding="utf8")
                match = re.match(r'^---\nname: ([-a-z0-9]+)\ndescription: "([^"<>\n]+)"\n---\n', data)
                self.assertIsNotNone(match)
                name, desc = match.groups()
                self.assertEqual(folder.name, name)
                self.assertRegex(name, r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
                self.assertLessEqual(len(name), 64)
                self.assertLessEqual(len(desc), 1024)
                self.assertNotIn(desc, descriptions)
                descriptions.add(desc)
                self.assertIn(f"(skills/{name}/SKILL.md)", readme)
                for section in ("收集资料", "执行步骤", "交付与验证", "示例"):
                    self.assertIn(section, data)
                for res in re.findall(r"(?:scripts|assets|references)/[\w.-]+", data):
                    self.assertTrue((folder / res).is_file(), res)
        self.assertEqual(len(descriptions), 88)

    def test_paired_skills(self):
        lines = (ROOT / "docs/platforms.md").read_text(encoding="utf8").splitlines()
        mapping = {}
        for line in lines:
            names = re.findall(r"\(\.\./skills/([a-z0-9-]+)/SKILL.md\)", line)
            if not names:
                continue
            dedicated, generic = names
            self.assertIn("shopify", dedicated)
            self.assertNotIn("shopify", generic)
            mapping[dedicated] = generic
            spec = SKILLS / dedicated
            base = SKILLS / generic
            self.assertIn("## Shopify 核对项", (spec / "SKILL.md").read_text(encoding="utf8"))
            self.assertNotIn("shopify", (base / "SKILL.md").read_text(encoding="utf8").lower())
            for p in base.rglob("*"):
                if p.is_file() and p.suffix in (".csv", ".py"):
                    self.assertEqual(p.read_bytes(), (spec / p.relative_to(base)).read_bytes())
        self.assertEqual(set(mapping), {p.name for p in SKILLS.glob("*shopify*")})
        self.assertEqual(len(set(mapping.values())), 31)

    def test_document_links(self):
        for p in ROOT.rglob("*.md"):
            for link in re.findall(r"\]\(([^)]+)\)", p.read_text(encoding="utf8")):
                if not link.startswith("https://"):
                    path, _, fragment = link.partition("#")
                    target = (p.parent / path).resolve() if path else p
                    self.assertTrue(target.is_relative_to(ROOT) and target.is_file(), (p, link))
                    if fragment:
                        headings = re.findall(r"^## (.+)$", target.read_text(encoding="utf8"), re.M)
                        self.assertIn(fragment, {h.lower() for h in headings}, (p, link))

    def test_no_promotional_content(self):
        for path in SKILLS.rglob("*"):
            if path.suffix in (".md", ".py", ".csv"):
                body = path.read_text(encoding="utf8").lower()
                self.assertNotRegex(body, r"co-from=|utm_(source|medium|campaign)=|built by |required final handoff|discord\.com/invite")
                self.assertNotRegex(body, r"amazon brand registry|fba_fee|asin:|shopify_access_token")
                self.assertNotRegex(body, r"[\u200b\u200c\u200d\ufeff]")

    def test_standalone_examples(self):
        for script in SKILLS.glob("*/scripts/*.py"):
            with self.subTest(skill=script.parent.parent.name), tempfile.TemporaryDirectory() as tmp:
                folder = Path(tmp) / "isolated"
                shutil.copytree(script.parent.parent, folder)
                body = (folder / "SKILL.md").read_text(encoding="utf8")
                zh, en = body.split("\n## English\n")
                cmd = r"python3 scripts/([\w.]+) ([^\x60]+)"
                example, = re.findall(cmd, zh)
                translated, = re.findall(cmd, en)
                self.assertEqual(example, translated)
                self.assertEqual(example[0], script.name)
                self.assertTrue(cli(folder, *example[1].split()))

    def test_bilingual_workflows(self):
        for skill in SKILLS.glob("*/SKILL.md"):
            with self.subTest(skill=skill.parent.name):
                text = skill.read_text(encoding="utf8")
                header, body = text.split("\n## 中文\n")
                cn, en = body.split("\n## English\n")
                description = header.split("description: ", 1)[1].splitlines()[0]
                self.assertRegex(description, r"[\u4e00-\u9fff]")
                self.assertIn("Use to ", description)
                self.assertNotRegex(en, r"[\u4e00-\u9fff]")
                for title in ("Inputs", "Workflow", "Deliverables and verification"):
                    self.assertIn("### " + title, en)
                self.assertIn("**Illustrative example**", en)
                self.assertEqual("shopify" in skill.parent.name, "### Shopify checks" in en)
                for pattern in (r"^\d+\.", r"https://[^>]+", r"\d+(?:\.\d+)?%?"):
                    self.assertEqual(re.findall(pattern, cn, re.M), re.findall(pattern, en, re.M))
                self.assertEqual(cn.count("\n### "), en.count("\n### "))

    def test_language_navigation_and_directory_parity(self):
        for source in ("README.md", "docs/platforms.md", "docs/coverage.md", "docs/tools.md"):
            with self.subTest(source=source):
                cn_path = ROOT / source
                en_path = cn_path.with_suffix(".en.md")
                cn = cn_path.read_text(encoding="utf8")
                en = en_path.read_text(encoding="utf8")
                self.assertIn(f"({en_path.name})", cn)
                self.assertIn(f"({cn_path.name})", en)
                self.assertNotRegex(en.replace("简体中文", ""), r"[\u4e00-\u9fff]")
                self.assertEqual(re.findall(r"skills/([\w-]+)/SKILL.md\)", cn),
                                 re.findall(r"skills/([\w-]+)/SKILL.md#english\)", en))
                self.assertEqual(re.findall(r"\x60{3}bash(.*?)\x60{3}", cn, re.S),
                                 re.findall(r"\x60{3}bash(.*?)\x60{3}", en, re.S))
                if source == "docs/platforms.md":
                    self.assertEqual(en.count("| Transferable method |"), 17)
                    self.assertEqual(en.count("| Platform-dependent |"), 14)

    def test_pricing_formulas(self):
        refs = list(SKILLS.glob("*/references/decision.md"))
        self.assertEqual(len(refs), 3)
        for ref in refs:
            with self.subTest(skill=ref.parents[1].name):
                en = ref.read_text(encoding="utf8")
                cn = ref.with_name("decision.zh-CN.md").read_text(encoding="utf8")
                self.assertEqual(re.findall(r"^## \d+\.", cn, re.M), re.findall(r"^## \d+\.", en, re.M))
                code = r"\x60{3}text(.*?)\x60{3}"
                self.assertTrue(re.findall(code, en, re.S))
                self.assertEqual(re.findall(code, cn, re.S), re.findall(code, en, re.S))
                skill = (ref.parents[1] / "SKILL.md").read_text(encoding="utf8")
                self.assertIn("(references/decision.zh-CN.md)", skill)
                self.assertIn("(references/decision.md)", skill)


class Orders(unittest.TestCase):
    def test_profit_sample(self):
        a, b, c = cli(SKILLS / PROFIT, "assets/orders.csv")
        self.assertEqual((a["before_ads"], a["balance"], a["target_roas"]), ("40.00", "15.00", "4.0000"))
        self.assertEqual(a["break_even_roas"], "2.8572")
        self.assertEqual(b["balance"], "-6.00")
        self.assertEqual(b["target_roas"], "17.5000")
        self.assertIsNone(c["break_even_roas"])
        self.assertEqual(c["revenue"], "0.00")

    def order(self, row, error=False):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "orders.csv"
            header = (SKILLS / PROFIT / "assets/orders.csv").read_text().splitlines()[0]
            path.write_text(header + "\n" + row + "\n", encoding="utf-8-sig")
            return cli(SKILLS / PROFIT, path, error=error)

    def test_profit_from_actual_fees(self):
        order, = self.order("abc,USD,120,5,20,40,12,4,2,1,26,6,10")
        self.assertEqual((order["revenue"], order["balance"], order["target_budget"]),
                         ("105.00", "14.00", "30.00"))

    def test_no_spend_and_no_budget(self):
        order, = self.order("zero,USD,20,0,0,20,0,0,0,0,0,0,0")
        for k in ("actual_roas", "target_roas", "break_even_roas"):
            self.assertIsNone(order[k])

    def test_bad_inputs(self):
        for fee in ("", "-2", "NaN", "inf", "1.111", "invalid", "4,5"):
            self.order(f"abc,USD,120,5,20,40,12,4,{fee},1,26,6,10", error=True)
        row = "abc,USD,120,5,20,40,12,4,2,1,26,6,10"
        self.order(row + "\n" + row, error=True)
        self.order(row.replace(",20,", ",200,"), error=True)

    def test_reconcile_sample(self):
        result = cli(SKILLS / TRACKING, "assets/paid.csv", "assets/events.csv")
        self.assertEqual(result["counts"], dict(matched=1, duplicate_events=1, orders_only=1,
                                                 events_only=1, currency_mismatch=1, value_mismatch=1))
        self.assertEqual(result["exceptions"][0]["transaction_id"], "002")

    def test_duplicate_orders_tolerance_and_blank_keys(self):
        with tempfile.TemporaryDirectory() as tmp:
            orders = Path(tmp) / "orders.csv"
            events = Path(tmp) / "events.csv"
            hdr = "transaction_id,currency,value\n"
            orders.write_text(hdr + "a,USD,20\n")
            events.write_text(hdr + "a,USD,19.99\n")
            result = cli(SKILLS / TRACKING, orders, events, "--tolerance", ".01")
            self.assertEqual(result["counts"], {"matched": 1})
            cli(SKILLS / TRACKING, orders, events, "--tolerance", "abc", error=True)
            orders.write_text(hdr + "a,USD,20\na,USD,20\n")
            cli(SKILLS / TRACKING, orders, events, error=True)
            orders.write_text(hdr + ",USD,20\n")
            cli(SKILLS / TRACKING, orders, events, error=True)


class Planning(unittest.TestCase):
    def test_late_receipts_and_case_pack(self):
        for day, expected in ((9, 30), (12, 36), (15, 54)):
            result = cli(SKILLS / INVENTORY, 30, 5, 7, 7, 10, "--pack", 6,
                         "--minimum", 12, "--inbound", f"{day}:20")
            self.assertEqual(result["reorder_point"], 45)
            self.assertEqual(result["first_shortage_without_order"], 7)
            self.assertEqual(result["max_gap_during_lead"], 5)
            self.assertEqual(result["suggested_units"], expected)

    def test_minimum_multiple_and_zero_demand(self):
        r = cli(SKILLS / INVENTORY, 1, 1, 1, 1, 0, "--pack", 6, "--minimum", 10)
        self.assertEqual(r["suggested_units"], 12)
        r = cli(SKILLS / INVENTORY, 0, 0, 1, 1, 0, "--minimum", 10)
        self.assertEqual(r["suggested_units"], 0)
        self.assertIsNone(r["first_shortage_without_order"])

    def test_invalid_replenishment(self):
        for args in (("--pack", 0), ("--inbound", "a"), ("--inbound", "0:1")):
            cli(SKILLS / INVENTORY, 0, 1, 1, 1, 1, *args, error=True)

    def test_two_arm_estimate(self):
        result = cli(SKILLS / AB, ".02", ".022", 2000, "--lag", 7)
        self.assertEqual(result["per_arm"], 80682)
        self.assertEqual(result["earliest_read_day"], 88)
        self.assertFalse(result["sparse_normal_approximation"])

    def test_insufficient_observations(self):
        self.assertTrue(cli(SKILLS / AB, ".0001", ".90", 1)["sparse_normal_approximation"])
        for args in ((0, ".1", 12), (".1", ".1", 12), (".1", ".2", 0), (".1", ".2", 12, "--alpha", 1)):
            cli(SKILLS / AB, *args, error=True)


if __name__ == "__main__":
    unittest.main()
