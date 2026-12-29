"""Committed document resource lookup for local review; no MCP transport/authentication."""
import argparse
import hashlib
import json
import re
import subprocess
from pathlib import Path, PurePosixPath
from urllib.parse import quote

def git(root,*args):
    return subprocess.check_output(["git","-C",str(root),*args])

def blob(root,revision,path):
    p=PurePosixPath(path)
    if p.is_absolute() or ".." in p.parts or p.as_posix()!=path or any(x.startswith(".") for x in p.parts):
        raise ValueError("Unsafe source path")
    entry=git(root,"ls-tree",revision,"--",path).decode().strip()
    if not entry.startswith("100644 blob ") or entry.split("\t",1)[-1]!=path:
        raise ValueError("Source is not a committed regular file: "+path)
    sha=entry.split()[2]
    data=git(root,"cat-file","blob",sha)
    if hashlib.sha1(f"blob {len(data)}\0".encode()+data).hexdigest()!=sha:
        raise ValueError("Git object mismatch")
    return sha,data

def resources(root,revision,restricted_review=False):
    root=Path(root)
    if not re.fullmatch(r"[a-f0-9]{40}",revision) or git(root,"rev-parse","--verify",revision+"^{commit}").decode().strip()!=revision:
        raise ValueError("Select a full committed snapshot SHA")
    _,raw=blob(root,revision,"integration/resources.json")
    m=json.loads(raw)
    if not re.fullmatch(r"Double-FW/[A-Za-z0-9_.-]+",m["repository"]) or m["visibility"] not in ("public","restricted") or m["default_production_retrieval"]!="empty":
        raise ValueError("Invalid source manifest")
    if m["visibility"]=="restricted" and not restricted_review:
        raise ValueError("Restricted local review requires explicit acknowledgement and authorised checkout")
    ids=[r["id"] for r in m["resources"]]
    paths=[r["path"] for r in m["resources"]]
    if len(ids)!=len(set(ids)) or len(paths)!=len(set(paths)):
        raise ValueError("Duplicate resource")
    out={}
    for r in m["resources"]:
        if r["access"]!=m["visibility"] or not set(r["required_context_ids"])<=set(ids) or r["id"] in r["required_context_ids"]:
            raise ValueError("Invalid access or companion reference")
        if "/assurance/" in r["path"] or r["path"].startswith(("tests/","huggingface/","scripts/")) or "example-case" in r["path"] or r["path"].endswith(".py"):
            raise ValueError("Evaluation, code or synthetic fixture not a resource")
        sha,data=blob(root,revision,r["path"])
        meta=dict(r,repository=m["repository"],revision=revision,blob_sha=sha,sha256=hashlib.sha256(data).hexdigest(),
            uri="https://github.com/"+m["repository"]+"/blob/"+revision+"/"+quote(r["path"]),
            mimeType="application/json" if r["path"].endswith(".json") else "text/markdown")
        out[r["id"]]=(meta,data.decode("utf-8"))
    return out

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root",type=Path,required=True)
    p.add_argument("--revision",required=True)
    p.add_argument("--restricted-review",action="store_true",help="Local acknowledgement only, not authentication")
    g=p.add_mutually_exclusive_group(required=True)
    g.add_argument("--list",action="store_true")
    g.add_argument("--read")
    a=p.parse_args()
    try:
        index=resources(a.root,a.revision,a.restricted_review)
        result=[index[k][0] for k in sorted(index)] if a.list else dict(metadata=index[a.read][0],text=index[a.read][1])
        print(json.dumps(result,ensure_ascii=False,indent=2))
    except (KeyError,ValueError,subprocess.CalledProcessError) as ex:
        p.exit(1,str(ex)+"\n")
if __name__=="__main__": main()
