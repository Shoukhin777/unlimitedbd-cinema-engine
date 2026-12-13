# Created and owned by Shoukhin.
import json,re,math
from pathlib import Path
def ident(x):
    if not isinstance(x,str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,63}",x):raise ValueError("invalid identifier")
    return x
def integer(x,lo=0,hi=10**9):
    if type(x) is not int or not lo<=x<=hi:raise ValueError("integer outside bounds")
    return x
def rows(x,n=256):
    if not isinstance(x,list) or len(x)>n:raise ValueError("invalid array")
    return x
def text(x,n=200):
    if not isinstance(x,str) or not x.strip() or len(x)>n or any(ord(c)<32 for c in x):raise ValueError("invalid text")
    return x
def resolve_app():
    import DaVinciResolveScript as sdk
    app=sdk.scriptapp("Resolve")
    if not app:raise RuntimeError("Resolve scripting unavailable")
    return app
def project(app):
    pm=app.GetProjectManager();p=pm.GetCurrentProject() if pm else None
    if not p:raise RuntimeError("no active project")
    return p
import hashlib,stat
ORDER=("scene","render","handoff","edit","color","audio","export","quality")
def sha(v):
    if not isinstance(v,str) or not re.fullmatch(r"[a-f0-9]{64}",v):raise ValueError("digest required")
    return v
def run(d):
    i=ident(d["project"]);by={};names=set()
    for x in rows(d["stages"],8):
        stage=x["stage"];name=ident(x["artifact"]);digest=sha(x["sha256"]);deps=[sha(v) for v in rows(x["depends_on"],8)];approved=x["approved"]
        if stage not in ORDER or stage in by or name.casefold() in names or type(approved) is not bool:raise ValueError("invalid stage")
        names.add(name.casefold());by[stage]={"stage":stage,"artifact":name,"sha256":digest,"depends_on":deps,"approved":approved}
    issues=[];prev=None
    for stage in ORDER:
        if stage not in by:issues.append({"stage":stage,"reason":"missing"});prev=None;continue
        x=by[stage]
        if not x["approved"]:issues.append({"stage":stage,"reason":"approval_missing"})
        if stage==ORDER[0]:
            if x["depends_on"]:issues.append({"stage":stage,"reason":"unexpected_dependency"})
        elif prev is None or x["depends_on"]!=[prev]:issues.append({"stage":stage,"reason":"dependency_mismatch"})
        prev=x["sha256"]
    return {"project":i,"stages":[by[s] for s in ORDER if s in by],"issues":issues,"evidence_ready":not issues,"release_ready":False,"files_verified":False}
def verify(d,workspace):
    result=run(d);p=Path(workspace).resolve(strict=True);issues=result["issues"][:];total=0
    for x in result["stages"]:
        f=p/x["artifact"]
        try:
            s=f.lstat()
            if not stat.S_ISREG(s.st_mode) or getattr(s,"st_file_attributes",0)&0x400 or s.st_size>512*1024**2:raise ValueError("unsupported artifact")
            total+=s.st_size
            if total>1024**3:raise ValueError("artifact limit")
            h=hashlib.sha256();n=0
            with f.open("rb") as stream:
                for b in iter(lambda:stream.read(1048576),b""):
                    n+=len(b)
                    if n>s.st_size:raise ValueError("file grew")
                    h.update(b)
            t=f.lstat()
            if n!=s.st_size or t.st_mtime_ns!=s.st_mtime_ns or t.st_size!=s.st_size or h.hexdigest()!=x["sha256"]:raise ValueError("artifact mismatch")
        except (OSError,ValueError):issues.append({"stage":x["stage"],"reason":"artifact_unverified"})
    result["issues"]=issues;result["files_verified"]=len(result["stages"])==len(ORDER) and not any(x["reason"]=="artifact_unverified" for x in issues);result["release_ready"]=result["files_verified"] and not issues
    return result
