# 🧪 Python Pytest-BDD + Playwright Automation

> Behavior-Driven Development (BDD) automation framework in **Python** combining **Gherkin**, **pytest-bdd**, and **Playwright** with self-contained HTML & Allure reports.

## ✨ Highlights
- **Living Documentation**: Business-readable `.feature` files mapped to strongly typed Python step definitions.
- **Marker-Driven Execution**: Run `@smoke` or `@regression` suites independently in CI.
- **Zero-Config HTML Reporting**: Generates `reports/report.html` automatically per run.

## 🚀 Quick Start
```bash
pip install -r requirements.txt
playwright install chromium
pytest -m smoke
```
