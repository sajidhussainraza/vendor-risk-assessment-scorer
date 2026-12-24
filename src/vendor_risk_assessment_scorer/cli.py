"""CLI for Vendor Risk Assessment Scorer."""
import argparse, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from vendor_risk_assessment_scorer.core import analyze

DEMO = json.loads('[{"vendor": "CloudCRM Ltd", "data_sensitivity": "high", "domains": {"access_control": 80, "encryption": 90, "incident_response": 40, "sub_processors": 60, "compliance_certs": 70}}, {"vendor": "PrintShop Co", "data_sensitivity": "low", "domains": {"access_control": 60, "encryption": 50, "incident_response": 50, "sub_processors": 80, "compliance_certs": 40}}]')

def main(argv=None):
    ap = argparse.ArgumentParser(description="Vendor Risk Assessment Scorer - Cyber Legends")
    ap.add_argument("input", nargs="?", help="JSON input file (see examples/sample.json)")
    ap.add_argument("--demo", action="store_true", help="run with built-in demo data")
    ap.add_argument("--output", help="write JSON report to this file")
    args = ap.parse_args(argv)
    data = DEMO if (args.demo or not args.input) else json.loads(Path(args.input).read_text(encoding="utf-8"))
    text = json.dumps(analyze(data), indent=2)
    print(text)
    if args.output:
        Path(args.output).write_text(text + "\n", encoding="utf-8")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
