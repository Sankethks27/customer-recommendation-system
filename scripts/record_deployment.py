"""Record a manually verified cloud deployment (or preserve local-only status)."""
from pathlib import Path
from datetime import datetime, timezone
from urllib.parse import urlparse
import json, hashlib
ROOT=Path(__file__).resolve().parents[1]
R=ROOT/"reports"; P=ROOT/"data/deployment_audit/day9_release_approval.json"
def read(p):return json.loads(p.read_text(encoding="utf-8-sig"))
def write(p,d):p.write_text(json.dumps(d,indent=4),encoding="utf-8")
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def block(p,tag,text):
    a=f"<!-- {tag} -->";b=f"<!-- /{tag} -->";old=p.read_text(encoding="utf-8-sig")
    new=f"{a}\n{text}\n{b}"
    if a in old and b in old:
        l,r=old.split(a,1);_,r=r.split(b,1);new=l+new+r
    else:new=old.rstrip()+"\n\n"+new+"\n"
    p.write_text(new,encoding="utf-8")
def main():
    path=R/"182_day9_summary.json"; d=read(path)
    if not d["local_application_validated"] or d["validation"]["failed_checks"]!=0:
        raise SystemExit("Local validation not complete.")
    if d["deployment"]["cloud_deployed"]:raise SystemExit("Deployment already recorded.")
    if not P.is_file():raise SystemExit("No approved external deployment bundle. Local-only remains valid.")
    a=read(P)
    if a["route"] not in ["public","restricted"] or a["files"]!=d["release_files"] or a["day8_summary_sha256"]!=d["day8_summary_sha256"]:
        raise SystemExit("Approval does not match this build.")
    for name,h in a["files"].items():
        if sha(ROOT/a["bundle"]/name)!=h or sha(ROOT/name)!=h:raise SystemExit("File changed: "+name)
    url=input("Actual deployed Streamlit app URL: ").strip();u=urlparse(url)
    if u.scheme!="https" or not u.hostname or not u.hostname.endswith(".streamlit.app") or u.username or u.password or u.port or u.query or u.fragment or u.path not in ("","/"):
        raise SystemExit("Use the actual HTTPS Streamlit app root URL.")
    if input("Have you tested all five live pages, selected-item and empty-profile recommendations, and verified the intended app access? (yes/no): ").strip().lower()!="yes":
        raise SystemExit("No deployment recorded.")
    record={"status":"CLOUD_VERIFIED_MANUALLY","cloud_deployed":True,"publication_approved":a["route"]=="public","external_hosting_approved":True,"route":a["route"],"application_url":url if a["route"]=="public" else None,"verified_at":datetime.now(timezone.utc).isoformat(),"manual_cloud_verification":True}
    if a["route"]=="restricted":
        write(ROOT/"data/deployment_audit/restricted_cloud_url.json",{"application_url":url})
    write(R/"182_day9_summary.json",{**d,"deployment":record})
    write(R/"183_day9_cloud_deployment.json",record)
    msg="Cloud deployment manually verified. "+(f"[Open the live app]({url})" if a["route"]=="public" else "Restricted access; URL kept local.")
    block(ROOT/"README.md","DAY9-CLOUD",msg)
    block(ROOT/"CHANGELOG.md","DAY9-CLOUD","- "+msg)
    print("Cloud deployment recorded.")
if __name__=="__main__":main()
