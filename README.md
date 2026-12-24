![Vendor Risk Assessment Scorer banner](assets/banner.png)

# Vendor Risk Assessment Scorer

Scores third-party vendor security questionnaire responses across domains such as access control, encryption, incident response and sub-processors, assigns a vendor risk tier and lists domain gaps for remediation clauses.

![Cyber Legends logo](assets/cyber-legends-logo.png)

**Cyber Legends** - Imagin The Possibility - https://cyberlegends.org - info@cyberlegends.org
Author: Sajid Hussain Raza, Co-founder and Director, Cyber Legends, Lahore.
Domain: GRC | Topics: `vendor-risk` `third-party-risk` `grc` `supplier-security` `questionnaire` `python`

## Sample output chart

![Sample chart](assets/chart.png)

## Quick start

No dependencies. Python 3.9+.

```bash
git clone https://github.com/sajidhussainraza/vendor-risk-assessment-scorer.git
cd vendor-risk-assessment-scorer
python3 src/vendor_risk_assessment_scorer/cli.py --demo
python3 src/vendor_risk_assessment_scorer/cli.py examples/sample.json --output report.json
```

## Tests

```bash
python3 -m unittest discover -s tests -v
```

## Input format

See `examples/sample.json`. The CLI accepts a JSON file in that shape and prints a JSON report. Use `--output report.json` to save it for audit evidence or GRC tooling.

## Standards mapping

- **ISO/IEC 27001:2022 A.5.19-A.5.23** - Supplier relationships
- **NIST CSF 2.0 GV.SC** - Supply chain risk management
- **SOC 2 CC9.2** - Vendor and business partner risk
- **CIS Controls v8 15** - Service provider management

Full table: [docs/standards-mapping.md](docs/standards-mapping.md)

## Why this exists

Security, GRC and audit teams repeat this analysis in spreadsheets before every assessment. This tool makes it repeatable, testable and evidence-friendly: same input, same output, every time.

## Responsible use

Use only on systems and data you own or are authorized to assess. This tool performs no scanning and makes no network calls. Outputs support professional judgement; they do not replace a certified auditor, assessor or legal advice.

## License

MIT - see [LICENSE](LICENSE). Security reports: [SECURITY.md](SECURITY.md).
