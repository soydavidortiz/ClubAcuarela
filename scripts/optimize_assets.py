import json, os, re, subprocess, sys, hashlib
from pathlib import Path
from urllib.parse import urlparse, unquote
from urllib.request import urlopen, Request

BASE = Path(r"c:\wamp64\www\acuarela\propuesta")
ASSETS = BASE / "assets"
ORIG = ASSETS / "original"
PC = ASSETS / "pc"
TAB = ASSETS / "tablet"
MOB = ASSETS / "mobile"
MANIFEST = ASSETS / "manifest.json"
MAGICK = r"C:\Program Files\ImageMagick-7.1.2-Q16-HDRI\magick.exe"

sizes = {"pc": 1600, "tablet": 1024, "mobile": 640}
raster_exts = {".jpg", ".jpeg", ".png", ".webp", ".avif"}

def safe_name(url):
    path = urlparse(url).path
    name = os.path.basename(unquote(path)) or "file"
    name = re.sub(r'[^A-Za-z0-9._-]+', '_', name)
    if not name:
        name = hashlib.md5(url.encode()).hexdigest()
    return name

def run(cmd):
    r = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    return r.returncode == 0, (r.stdout + r.stderr).strip()

def main():
    urls = json.loads((ASSETS / "media-unique-all.json").read_text(encoding="utf-8"))
    manifest = []
    for i, url in enumerate(urls, 1):
        entry = {"url": url, "status": "pending"}
        try:
            name = safe_name(url)
            ext = os.path.splitext(name)[1].lower()
            # avoid collisions
            stem = os.path.splitext(name)[0]
            key = hashlib.md5(url.encode()).hexdigest()[:8]
            base_name = f"{stem}-{key}{ext}"
            orig_path = ORIG / base_name
            if not orig_path.exists():
                req = Request(url, headers={"User-Agent": "Mozilla/5.0"})
                with urlopen(req, timeout=30) as resp:
                    data = resp.read()
                orig_path.write_bytes(data)
            entry["original"] = str(orig_path.relative_to(BASE)).replace('\\','/')
            entry["bytes_original"] = orig_path.stat().st_size

            if ext in raster_exts:
                variants = {}
                out_stem = os.path.splitext(base_name)[0]
                for label, w in sizes.items():
                    out_dir = {"pc": PC, "tablet": TAB, "mobile": MOB}[label]
                    out_path = out_dir / f"{out_stem}.webp"
                    ok = True
                    err = ""
                    if not out_path.exists() or out_path.stat().st_size == 0:
                        # -resize Wx> only shrink larger
                        ok, err = run([MAGICK, str(orig_path), "-auto-orient", "-strip", "-resize", f"{w}x{w}>", "-quality", "82", "-define", "webp:method=4", str(out_path)])
                    if ok and out_path.exists():
                        variants[label] = {"path": str(out_path.relative_to(BASE)).replace('\\','/'), "width": w, "format": "webp", "bytes": out_path.stat().st_size}
                    else:
                        variants[label] = {"error": err[:300]}
                entry["variants"] = variants
                entry["type"] = "image"
            elif ext == ".svg":
                # copy as-is to each bucket for simplicity
                for label, out_dir in [("pc",PC),("tablet",TAB),("mobile",MOB)]:
                    dst = out_dir / base_name
                    if not dst.exists():
                        dst.write_bytes(orig_path.read_bytes())
                entry["variants"] = {k: {"path": str(({"pc":PC,"tablet":TAB,"mobile":MOB}[k]/base_name).relative_to(BASE)).replace('\\','/'), "format":"svg"} for k in sizes}
                entry["type"] = "svg"
            elif ext == ".pdf":
                entry["type"] = "pdf"
            else:
                entry["type"] = "other"
            entry["status"] = "ok"
        except Exception as e:
            entry["status"] = "error"
            entry["error"] = str(e)[:300]
        manifest.append(entry)
        if i % 20 == 0:
            print(f"processed {i}/{len(urls)}", flush=True)
    MANIFEST.write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
    okc = sum(1 for m in manifest if m.get('status')=='ok')
    errc = len(manifest)-okc
    print(json.dumps({"total": len(manifest), "ok": okc, "errors": errc}, ensure_ascii=False))

if __name__ == '__main__':
    main()
