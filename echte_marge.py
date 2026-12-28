#!/usr/bin/env python3
"""
echte-marge-free
Real profit per unit for Amazon.de, eBay.de, OTTO, Kaufland and your own shop, with
German VAT (19 % / 7 %), commission, fixed fees, shipping, packaging, returns and ads.

Usage:
  python3 echte_marge.py --price 24.99 --cost 7.50 --market amazon
  python3 echte_marge.py --price 24.99 --cost 7.50 --compare          # all marketplaces side by side
  python3 echte_marge.py --cost 7.50 --market ebay --target 25        # price for 25 % margin
  python3 echte_marge.py --price 24.99 --cost 7.5 --market amazon --commission 8 --fixed 0 --ship 3.9 --returns 5 --ads 1.2

All fee presets are EXAMPLES. Marketplace fees differ by category and change over time.
Always check the current fee page and pass --commission / --fixed for your category.

Free tool by Genzlabs, https://genzlabs.de  (MIT license)
Full version with live fee data, product lookup and portfolio: https://genzlabs.de/en/echte-marge/
"""
from __future__ import annotations

import argparse
import json
import math
import sys

__version__ = "1.1.0"

# Example presets only. Commission in % of the gross selling price, fixed fee in EUR per order.
PRESETS = {
    "amazon":   {"name": "Amazon.de",   "commission": 15.0, "fixed": 0.00},
    "ebay":     {"name": "eBay.de",     "commission": 11.0, "fixed": 0.35},
    "otto":     {"name": "OTTO",        "commission": 13.0, "fixed": 0.00},
    "kaufland": {"name": "Kaufland",    "commission": 10.5, "fixed": 0.00},
    "shop":     {"name": "Own shop",    "commission": 2.9,  "fixed": 0.25},   # e.g. payment provider fee
}


def calc(price: float, cost: float, vat: float, commission: float, fixed: float, ship: float,
         pack: float, return_rate: float, return_cost: float, ads: float, vat_registered: bool = True) -> dict:
    net = price / (1 + vat / 100) if vat_registered else price
    vat_amount = price - net
    fee = price * commission / 100 + fixed
    # VAT-registered sellers reclaim the VAT on fees, so the fee counts net.
    fee_cost = fee / 1.19 if vat_registered else fee
    ret = return_rate / 100 * return_cost
    costs = cost + ship + pack + fee_cost + ret + ads
    profit = net - costs
    margin = profit / net * 100 if net else 0.0
    light = "🟢" if margin >= 20 else "🟡" if margin >= 10 else "🔴"
    return {"price_gross": round(price, 2), "revenue_net": round(net, 2), "vat": round(vat_amount, 2),
            "purchase": round(cost, 2), "marketplace_fee": round(fee_cost, 2), "shipping": round(ship, 2),
            "packaging": round(pack, 2), "returns": round(ret, 2), "ads": round(ads, 2),
            "profit": round(profit, 2), "margin_pct": round(margin, 1), "light": light}


class Unreachable(ValueError):
    pass


def price_for_margin(target: float, **kw) -> float:
    lo, hi = 0.01, 100000.0
    if calc(hi, **kw)["margin_pct"] < target:
        raise Unreachable(f"a margin of {target:g} % is not reachable with these fees")
    for _ in range(80):
        mid = (lo + hi) / 2
        if calc(mid, **kw)["margin_pct"] < target:
            lo = mid
        else:
            hi = mid
    return round(hi + 0.004, 2)


def eur(x: float) -> str:
    return f"{x:,.2f} €".replace(",", "X").replace(".", ",").replace("X", ".")


def show(title: str, r: dict) -> None:
    print(f"\n  {title}")
    rows = [("Selling price (gross)", r["price_gross"]), ("VAT", -r["vat"]), ("Revenue (net)", r["revenue_net"]),
            ("Purchase", -r["purchase"]), ("Marketplace fee", -r["marketplace_fee"]), ("Shipping", -r["shipping"]),
            ("Packaging", -r["packaging"]), ("Returns", -r["returns"]), ("Ads", -r["ads"])]
    for label, v in rows:
        if v:
            print(f"  {label:<24}{eur(v):>12}")
    print("  " + "─" * 36)
    print(f"  {'Profit per unit':<24}{eur(r['profit']):>12}   {r['light']} {r['margin_pct']} % margin")


def money(v: str) -> float:
    """A finite, non-negative amount (rejects nan, inf and negative numbers)."""
    try:
        x = float(v.replace(",", ".")) if isinstance(v, str) else float(v)
    except ValueError:
        raise argparse.ArgumentTypeError(f"not a number: {v!r}")
    if not math.isfinite(x) or x < 0 or x > 1_000_000:
        raise argparse.ArgumentTypeError(f"must be between 0 and 1,000,000: {v!r}")
    return x


def percent(v: str) -> float:
    x = money(v)
    if x >= 100:
        raise argparse.ArgumentTypeError(f"must be below 100: {v!r}")
    return x


def setup_console() -> None:
    for stream in (sys.stdout, sys.stderr):  # Windows consoles: never crash on emoji or box characters
        try:
            stream.reconfigure(errors="replace")
        except (AttributeError, ValueError):
            pass


def main() -> None:
    setup_console()
    ap = argparse.ArgumentParser(description="Real profit per unit for German marketplaces.")
    ap.add_argument("--version", action="version", version=f"echte-marge-free {__version__}")
    ap.add_argument("--price", type=money, help="selling price gross (incl. VAT) in EUR")
    ap.add_argument("--cost", type=money, required=True, help="purchase cost per unit net")
    ap.add_argument("--market", choices=sorted(PRESETS), default="amazon")
    ap.add_argument("--compare", action="store_true", help="compare all marketplaces")
    ap.add_argument("--vat", type=percent, default=19.0, help="VAT rate in %% (19 or 7)")
    ap.add_argument("--commission", type=percent, help="override commission %%")
    ap.add_argument("--fixed", type=money, help="override fixed fee per order in EUR")
    ap.add_argument("--ship", type=money, default=0.0, help="shipping cost net")
    ap.add_argument("--pack", type=money, default=0.0, help="packaging cost net")
    ap.add_argument("--returns", type=percent, default=0.0, help="return rate in %%")
    ap.add_argument("--return-cost", type=money, default=5.0, help="cost per return net")
    ap.add_argument("--ads", type=money, default=0.0, help="ad cost per unit")
    ap.add_argument("--kleinunternehmer", action="store_true", help="not VAT registered (§19 UStG)")
    ap.add_argument("--target", type=percent, help="target margin %% -> print the needed price")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()

    def kw(market: str) -> dict:
        p = PRESETS[market]
        return dict(cost=a.cost, vat=0.0 if a.kleinunternehmer else a.vat,
                    commission=a.commission if a.commission is not None else p["commission"],
                    fixed=a.fixed if a.fixed is not None else p["fixed"], ship=a.ship, pack=a.pack,
                    return_rate=a.returns, return_cost=a.return_cost, ads=a.ads,
                    vat_registered=not a.kleinunternehmer)

    markets = list(PRESETS) if a.compare else [a.market]
    out = {}
    for m in markets:
        if a.target is not None:
            try:
                p = price_for_margin(a.target, **kw(m))
            except Unreachable as e:
                if not a.compare:
                    ap.error(str(e))
                out[m] = {"error": str(e)}
                continue
            out[m] = {"price_for_target": p, **calc(p, **kw(m))}
        elif a.price is not None:
            out[m] = calc(a.price, **kw(m))
        else:
            ap.error("give --price or --target")
    if a.json:
        print(json.dumps(out, ensure_ascii=False, indent=2))
        return
    for m, r in out.items():
        if "error" in r:
            print(f"\n  {PRESETS[m]['name']}: {r['error']}")
            continue
        title = PRESETS[m]["name"] + (f"  ·  price for {a.target:g} % margin: {eur(r['price_for_target'])}" if a.target is not None else "")
        show(title, r)
    print("\n  Fee presets are examples. Check your category's current fees.")
    print("  Live fees on every product page: Echte Marge Chrome extension")
    print("  https://chromewebstore.google.com/detail/aljdpnffmdemecpjedihglhbllbhgclc")
    print("  In Claude / ChatGPT: https://genzlabs.de/en/echte-marge/mcp/\n")


if __name__ == "__main__":
    main()
