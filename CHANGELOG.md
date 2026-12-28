# Changelog

## 1.1.0 (2026-12-28)

Security and robustness release. Thanks to the community member who reported security problems in our tools.

### Security
- **Medium:** the skill told Claude to run `python3 echte_marge.py` without a path, which can pick up a file with that name from the current project. It now runs the script from the skill folder only.
- **Medium:** the skill now passes only numbers to the script and treats pasted product pages as data, so product names or descriptions cannot inject shell commands or instructions.
- **Low:** `nan`, `inf` and negative numbers were accepted and produced nonsense results. All inputs are validated now.
- **Low:** README downloads used `main`. They now use a tagged version.

### Fixed
- Target margins that cannot be reached returned a meaningless price (100,000 €). Now a clear error (or a note per marketplace with `--compare`).
- Windows: no crash on consoles without UTF-8 (emoji, `─`), PowerShell install commands.
- Decimal commas are accepted (`--price 24,99`). `--version`.

### Added
- Test suite (`python3 -m unittest discover tests`).

## 1.0.0
- First release.
