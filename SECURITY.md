# Security Policy

## Reporting a vulnerability
Please do not open a public issue for security problems. Report them privately:
- GitHub: **Security > Report a vulnerability** (private security advisory) in this repository, or
- e-mail: **info@genzlabs.de** (subject "Security: echte-marge-free").

Please describe the input, what you expected and what happened. We answer within 7 days.

## Security model
- `echte_marge.py` is a pure calculator: no network, no file access, no third-party packages.
- Every option is parsed as a finite number in a fixed range; text, `nan`, `inf` and negative values are rejected.
- The skill runs the script only from the skill folder and passes only numbers, never product names or other text, so pasted product data cannot inject shell commands. Pasted content is treated as data, not instructions.

## Limits
- Fee presets are examples and can be outdated. Results are estimates, not tax advice.

---

## Deutsch

**Lücken melden:** bitte nicht öffentlich als Issue, sondern privat über GitHub (Security > Report a vulnerability) oder per E-Mail an **info@genzlabs.de**. Antwort innerhalb von 7 Tagen.

**Sicherheitsmodell:** Reiner Rechner ohne Netzwerk, ohne Dateizugriff und ohne fremde Pakete. Alle Eingaben müssen Zahlen in einem festen Bereich sein. Der Skill übergibt nur Zahlen an das Skript, nie Produktnamen oder anderen Text.

**Grenzen:** Die Gebühren sind Beispiele und können veraltet sein. Keine Steuerberatung.
