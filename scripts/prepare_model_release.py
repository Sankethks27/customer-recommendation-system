"""Prepare an explicitly approved, minimal release bundle; never uploads."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, shutil, sys
ROOT = Path(__file__).resolve().parents[1]
REPORTS = ROOT / "reports"
AUDIT = ROOT / "data/deployment_audit"
def read(p): return json.loads(p.read_text(encoding="utf-8-sig"))
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def write(p, obj): p.write_text(json.dumps(obj, indent=4), encoding="utf-8")
def main():
    summary = read(REPORTS / "182_day9_summary.json")
    if summary["validation"]["failed_checks"] or not summary["local_application_validated"]:
        raise SystemExit("Finish successful local validation before release.")
    d8 = read(REPORTS / "166_day8_summary.json")
    if sha(REPORTS/"166_day8_summary.json") != summary["day8_summary_sha256"]:
        raise SystemExit("Day 8 summary changed.")
    for name, expected in summary["release_files"].items():
        if not (ROOT/name).is_file() or sha(ROOT/name) != expected:
            raise SystemExit("File changed since local validation: " + name)
    print("Choose local, public or restricted. Public = permission for public redistribution; restricted = permission for restricted external hosting. Private hosting is not a substitute for authorization.")
    route = input("Release route [local/public/restricted]: ").strip().lower()
    if route == "local":
        print("Local only. No bundle created and no files uploaded.")
        return
    if route not in {"public","restricted"}:
        raise SystemExit("Invalid route.")
    print("Review: dataset attribution and permission; catalog/text/vectorizer, support counts and co-occurrence graph disclosure (including rare products); security and host terms. Aggregated item artifacts are not a formal privacy guarantee. No raw or customer-level records are included.")
    if input("Enter APPROVE only after confirming this route is authorized: ").strip() != "APPROVE":
        raise SystemExit("No approval. Remain local.")
    AUDIT.mkdir(parents=True,exist_ok=True)
    bundle = AUDIT / f"day9_{route}_bundle"
    if bundle.exists():
        raise SystemExit("Bundle already exists. Inspect it rather than overwriting it.")
    bundle.mkdir()
    for name in summary["release_files"]:
        dest=bundle/name;dest.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(ROOT/name,dest)
        if sha(dest)!=summary["release_files"][name]:raise SystemExit("Bundle copy hash mismatch.")
    (bundle/"README.md").write_text("# Customer Recommendation System\n\nItem-only Streamlit portfolio demo. Start with `streamlit run app/app.py`.\n\nDataset: Daqing Chen (2012), Online Retail II, UCI Machine Learning Repository, https://doi.org/10.24432/C5CG6D, CC BY 4.0. Derived artifacts and aggregate metrics. No raw or customer-level data.\n",encoding="utf-8")
    # Preserve exact metadata/model and source bytes on Windows -> Linux Git checkout.
    (bundle/".gitattributes").write_text("* -text\n", encoding="utf-8")
    (bundle/".gitignore").write_text("__pycache__/\n*.pyc\n.venv/\n.streamlit/secrets.toml\n.env\n",encoding="utf-8")
    approval={"route":route,"approved_at":datetime.now(timezone.utc).isoformat(),"bundle":str(bundle.relative_to(ROOT).as_posix()),"files":summary["release_files"],"day8_summary_sha256":summary["day8_summary_sha256"]}
    write(AUDIT/"day9_release_approval.json",approval)
    print("Bundle:",bundle)
    print("Review contents before creating a separate GitHub repository. No upload or deployment has occurred.")
if __name__=="__main__": main()
