#!/usr/bin/env python3
"""Poly Haven: ara ve indir (CC0). Yalnızca standart kütüphane.
  polyhaven.py search "mossy rock" --type textures
  polyhaven.py files <id>
  polyhaven.py get <id> --res 2k --format hdr|exr|blend|gltf|fbx|usd --out outputs/assets
"""
import argparse, hashlib, json, pathlib, urllib.parse, urllib.request
API = "https://api.polyhaven.com"
UA = {"User-Agent": "AnimationProject/1.0"}

def fetch(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r:
        return r.read()

def api(path):
    return json.loads(fetch(API + path))

def pick(files, res, fmt):
    """Dosya ağacında format/çözünürlük düğümünü bulur: {url, md5, include?}."""
    for group in files.values():
        if not isinstance(group, dict):
            continue
        node = group.get(res, {}).get(fmt)            # hdri/<res>/<fmt>
        if isinstance(node, dict):
            node = node if "url" in node else node.get(fmt)   # blend/<res>/blend
            if node and "url" in node:
                return node
    raise SystemExit(f"{res}/{fmt} yok; seçenekler için: polyhaven.py files <id>")

def save(node, dest):
    data = fetch(node["url"])
    if node.get("md5") and hashlib.md5(data).hexdigest() != node["md5"]:
        raise SystemExit(f"md5 uyuşmuyor: {node['url']}")
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(data)
    print(dest)

def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="cmd", required=True)
    a = s.add_parser("search"); a.add_argument("q"); a.add_argument("--type", default="all", choices=["hdris", "textures", "models", "all"]); a.add_argument("--limit", type=int, default=10)
    a = s.add_parser("files"); a.add_argument("id")
    a = s.add_parser("get"); a.add_argument("id"); a.add_argument("--res", default="2k"); a.add_argument("--format", required=True); a.add_argument("--out", default="outputs/assets")
    o = p.parse_args()
    if o.cmd == "search":
        print(json.dumps(api("/search?" + urllib.parse.urlencode({"q": o.q.strip().lower(), "t": o.type, "limit": o.limit})), indent=1))
        return
    files = api("/files/" + urllib.parse.quote(o.id))
    if o.cmd == "files":
        for g, rs in files.items():
            if isinstance(rs, dict):
                for r, fs in rs.items():
                    if isinstance(fs, dict): print(g, r, ", ".join(fs))
        return
    node = pick(files, o.res, o.format)
    root = (pathlib.Path(o.out) / o.id).resolve()
    save(node, root / pathlib.PurePosixPath(urllib.parse.urlparse(node["url"]).path).name)
    for rel, inc in node.get("include", {}).items():
        dest = (root / rel).resolve()
        if not dest.is_relative_to(root): raise SystemExit(f"geçersiz yol: {rel}")
        save(inc, dest)

if __name__ == "__main__":
    main()
