"""Tests for echte_marge.py (stdlib unittest, also runs under pytest)."""
import json
import os
import subprocess
import sys
import unittest

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPT = os.path.join(REPO, "echte_marge.py")
sys.path.insert(0, REPO)
import echte_marge as em  # noqa: E402


def cli(*args, env=None):
    return subprocess.run([sys.executable, SCRIPT, *args], capture_output=True, text=True, timeout=30, env=env)


class CalcTest(unittest.TestCase):
    def test_readme_example(self):
        r = em.calc(24.99, cost=7.5, vat=19, commission=15, fixed=0, ship=3.9, pack=0, return_rate=0,
                    return_cost=5, ads=0)
        self.assertEqual(r["revenue_net"], 21.0)
        self.assertEqual(r["profit"], 6.45)

    def test_target_price_reaches_target(self):
        kw = dict(cost=7.5, vat=19, commission=11, fixed=0.35, ship=3.9, pack=0, return_rate=0, return_cost=5, ads=0)
        p = em.price_for_margin(25, **kw)
        self.assertGreaterEqual(em.calc(p, **kw)["margin_pct"], 25)

    def test_unreachable_target(self):
        with self.assertRaises(em.Unreachable):
            em.price_for_margin(99, cost=1, vat=19, commission=15, fixed=0, ship=0, pack=0, return_rate=0,
                                return_cost=5, ads=0)


class CliTest(unittest.TestCase):
    def test_json(self):
        p = cli("--price", "24.99", "--cost", "7.50", "--compare", "--json")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertEqual(set(json.loads(p.stdout)), set(em.PRESETS))

    def test_rejects_bad_numbers(self):
        for args in (["--price", "nan", "--cost", "1"], ["--price", "inf", "--cost", "1"], ["--price", "-5", "--cost", "1"],
                     ["--price", "5", "--cost", "1", "--vat", "150"], ["--cost", "1", "--target", "100"],
                     ["--price", "5", "--cost", "$(id)"]):
            self.assertEqual(cli(*args).returncode, 2, args)

    def test_comma_decimal(self):
        p = cli("--price", "24,99", "--cost", "7,50", "--json")
        self.assertEqual(p.returncode, 0, p.stderr)

    def test_unreachable_in_compare_does_not_crash(self):
        p = cli("--cost", "7", "--target", "95", "--compare")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn("not reachable", p.stdout)

    def test_non_utf8_console(self):
        env = dict(os.environ, PYTHONIOENCODING="cp1252")
        p = subprocess.run([sys.executable, SCRIPT, "--price", "24.99", "--cost", "7.5"], capture_output=True,
                           env=env, timeout=30)
        self.assertEqual(p.returncode, 0, p.stderr)


if __name__ == "__main__":
    unittest.main()
