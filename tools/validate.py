"""Validate this curated export offline. Never follows external indicator URLs."""
from pathlib import Path
import csv, hashlib, json, re, sys
ROOT = Path(__file__).resolve().parents[1]
errors = []
files = [p for p in ROOT.rglob("*") if p.is_file() and ".git" not in p.parts and "__pycache__" not in p.parts]
allowed = {".md", ".json", ".csv", ".py", ".yml", ".png", ".svg", ".jpg", ".patch", ".html", ".css", ".js", ".txt"}
for p in files:
    rel = p.relative_to(ROOT).as_posix()
    if p.suffix not in allowed and p.name not in {"LICENSE", ".gitignore", ".nojekyll"}: errors.append(f"unexpected file type: {rel}")
    if p.suffix in {".png", ".jpg"}: continue
    text = p.read_text()
    # Patterns assembled to avoid making the scanner match its own source.
    forbidden = [r"/"+r"(?:home|data|mnt|root)/", r"-----BEGIN "+r"(?:RSA |OPENSSH |EC )?PRIVATE KEY", r"gh"+r"[opusr]_[A-Za-z0-9]{20,}", r"AK"+r"IA[0-9A-Z]{16}", r"\b192\.168\.\d+\.\d+\b", r"\b10\.\d+\.\d+\.\d+\b"]
    for pattern in forbidden:
        if re.search(pattern, text): errors.append(f"private/secret-pattern review required: {rel}")
    if p.suffix == ".md":
        for target in re.findall(r"\]\(([^)]+)\)", text):
            if target.startswith(("https://", "http://", "#", "mailto:")): continue
            target = target.split("#",1)[0]
            if not (p.parent / target).exists(): errors.append(f"broken local link: {rel}: {target}")
        for target in re.findall(r'src="([^"]+)"', text):
            if not target.startswith("https://") and not (p.parent/target).is_file(): errors.append(f"missing image: {rel}")
rows = list(csv.DictReader((ROOT/"samples/catalog.csv").open()))
hashes = [r["sha256"] for r in rows]
if len(set(hashes)) != len(hashes) or any(not re.fullmatch("[a-f0-9]{64}", h) for h in hashes): errors.append("invalid/duplicate sample identity")
manifest = json.loads((ROOT/"content-manifest.json").read_text())
actual = {p.relative_to(ROOT).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in files if p.name != "content-manifest.json"}
if actual != manifest["files"]: errors.append("content manifest differs from export")
if errors:
    print("\n".join(errors));sys.exit(1)
print(f"PASS: {len(actual)} files; {len(rows)} unique identities; local links, content hashes and scoped disclosure checks")
