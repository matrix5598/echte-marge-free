<div align="center">

# Echte Marge (free)

**What do you really earn per sale on Amazon, eBay, OTTO and Kaufland?**
A free profit calculator for German marketplace sellers: VAT 19 % / 7 %, commission, fixed fees, shipping, packaging, returns and ads. Terminal, Claude Code skill, or the full version as Chrome extension and MCP connector.

[![Chrome extension](https://img.shields.io/badge/Chrome-extension-ff6b00)](https://chromewebstore.google.com/detail/aljdpnffmdemecpjedihglhbllbhgclc)
[![MCP for Claude](https://img.shields.io/badge/MCP-Claude%20%26%20ChatGPT-black)](https://genzlabs.de/en/echte-marge/mcp/)
[![Python](https://img.shields.io/badge/python-3.8+-black)](#quick-start)
[![License: MIT](https://img.shields.io/badge/license-MIT-black)](LICENSE)

</div>

```
  Amazon.de
  Selling price (gross)        24,99 €
  VAT                          -3,99 €
  Revenue (net)                21,00 €
  Purchase                     -7,50 €
  Marketplace fee              -3,15 €
  Shipping                     -3,90 €
  ────────────────────────────────────
  Profit per unit               6,45 €   🟢 30.7 % margin
```

## Quick start

macOS / Linux:
```bash
curl -fsSLO https://raw.githubusercontent.com/matrix5598/echte-marge-free/v1.1.0/echte_marge.py

python3 echte_marge.py --price 24.99 --cost 7.50 --ship 3.90 --market amazon   # one marketplace
python3 echte_marge.py --price 24.99 --cost 7.50 --ship 3.90 --compare         # all side by side
python3 echte_marge.py --cost 7.50 --ship 3.90 --market ebay --target 25       # price for 25 % margin
```

Windows (PowerShell):
```powershell
Invoke-WebRequest https://raw.githubusercontent.com/matrix5598/echte-marge-free/v1.1.0/echte_marge.py -OutFile echte_marge.py
py -3 echte_marge.py --price 24.99 --cost 7.50 --ship 3.90 --market amazon
```

Download a tagged version (`v1.1.0`) instead of `main`, so the file cannot change under you. Decimal commas work too (`--price 24,99`).

All options: `--vat 7`, `--commission 8 --fixed 0.35` (your category's real fees), `--pack`, `--returns 5 --return-cost 6`, `--ads 1.20`, `--kleinunternehmer`, `--json`.

> ⚠️ The built-in fee presets are **examples**. Marketplace fees depend on the category and change over time. Pass your real `--commission` and `--fixed`, or use the full version below, which keeps fees up to date.

## The full version: Echte Marge

| | Free (this repo) | Echte Marge |
|---|---|---|
| Profit and margin per unit | ✅ | ✅ |
| Compare marketplaces | ✅ | ✅ |
| Price for a target margin | ✅ | ✅ |
| Fees per category, kept up to date | ❌ | ✅ |
| Works directly on Amazon / eBay / OTTO / Kaufland product pages | ❌ | ✅ [Chrome extension](https://chromewebstore.google.com/detail/aljdpnffmdemecpjedihglhbllbhgclc) |
| Ask in Claude or ChatGPT: "is this product profitable?" | ❌ | ✅ [MCP connector](https://genzlabs.de/en/echte-marge/mcp/) |
| Portfolio, cost presets, batch calculations | ❌ | ✅ |

👉 **[Get Echte Marge](https://genzlabs.de/en/echte-marge/)** (free to start)

## Use it as a Claude Code skill

macOS / Linux:
```bash
mkdir -p ~/.claude/skills/echte-marge
cp SKILL.md echte_marge.py ~/.claude/skills/echte-marge/
```
Windows (PowerShell):
```powershell
New-Item -ItemType Directory -Force "$env:USERPROFILE\.claude\skills\echte-marge" | Out-Null
Copy-Item SKILL.md, echte_marge.py "$env:USERPROFILE\.claude\skills\echte-marge\"
```

Then ask: *"Is this product profitable on Amazon at 24.99 if I buy it for 7.50?"*

## Security

Runs offline, reads and writes no files, accepts only numbers. See [SECURITY.md](SECURITY.md) and [CHANGELOG.md](CHANGELOG.md).

## Feedback

Missing a marketplace or a cost type? Open an [issue](../../issues). Using it for your shop? We would love to hear about it on [genzlabs.de](https://genzlabs.de/en/echte-marge/).

## More from Genzlabs

- 🛍️ [Free Shopify sections](https://github.com/matrix5598/shopify-sections-starter) and [premium animated sections](https://genzlabs.de/en/products/)
- 🧩 [Free Claude Code skills](https://github.com/matrix5598/claude-code-skills-free)
- 🔒 [Firebase Security Check](https://github.com/matrix5598/firebase-security-check)
- ⏱️ [Claude Limit Tracker](https://github.com/matrix5598/claude-limit-tracker)

## Deutsch

Kostenloser Gewinnrechner für Händler auf Amazon.de, eBay.de, OTTO und Kaufland: Umsatzsteuer 19 % / 7 %, Provision, Fixgebühren, Versand, Verpackung, Retouren und Werbung. Läuft offline unter macOS, Linux und Windows (`py -3 echte_marge.py ...`). Version 1.1.0 prüft alle Eingaben (keine negativen Werte, kein `nan`), meldet unerreichbare Zielmargen sauber und stürzt in der Windows-Konsole nicht mehr ab. Die Gebühren sind Beispiele, bitte die aktuellen Werte deiner Kategorie eintragen.

Not tax advice. Check your numbers with your tax advisor.

---

<div align="center">
Made by <a href="https://genzlabs.de/en/">Genzlabs</a> · ⭐ Star it if it saved you from a loss-making product.
</div>
