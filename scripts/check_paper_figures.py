"""Verify all registered Open-Access paper & Wikimedia Commons original figures across AI-Architecture-Notes."""
from __future__ import annotations
import hashlib
import json
from pathlib import Path
import re
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
PAPERS_DIR = ROOT / "docs/assets/images/papers"


def main() -> int:
    manifest_path = PAPERS_DIR / "chapters-sources.json"
    assert manifest_path.is_file(), f"Missing manifest: {manifest_path}"
    data = json.loads(manifest_path.read_text(encoding="utf-8"))
    records = data.get("figures", [])
    assert records, "No figure records in chapters-sources.json"

    required = (
        "file",
        "kind",
        "title",
        "authors",
        "year",
        "doi",
        "article_url",
        "figure",
        "source_url",
        "license",
        "license_url",
        "sha256",
        "chapters",
        "modifications",
    )

    seen: set[str] = set()
    for rec in records:
        for k in required:
            assert rec.get(k), f"Missing field '{k}' in record {rec.get('file')}"
        lic = rec["license"].upper()
        assert "NC" not in lic and "ND" not in lic, f"Restricted license forbidden: {rec['file']} ({rec['license']})"
        fpath = PAPERS_DIR / rec["file"]
        assert fpath.is_file(), f"Missing image file on disk: {fpath}"
        assert fpath.name not in seen, f"Duplicate manifest entry: {fpath.name}"
        seen.add(fpath.name)
        raw_bytes = fpath.read_bytes()
        assert len(raw_bytes) >= 5000, f"Image suspiciously small ({len(raw_bytes)} bytes): {fpath.name}"
        assert raw_bytes.startswith(b"\x89PNG\r\n\x1a\n") or raw_bytes.startswith(b"\xff\xd8\xff"), (
            f"Invalid PNG/JPEG magic bytes in {fpath.name}: {raw_bytes[:16]!r}"
        )
        actual_sha = hashlib.sha256(raw_bytes).hexdigest()
        assert actual_sha == rec["sha256"], f"SHA-256 mismatch for {fpath.name}: {actual_sha} != {rec['sha256']}"
        for ufield in ("article_url", "source_url", "license_url"):
            assert urlparse(rec[ufield]).scheme == "https", f"Non-HTTPS URL in {fpath.name}.{ufield}: {rec[ufield]}"
        for ch_rel in rec["chapters"]:
            ch_file = ROOT / "docs" / ch_rel
            assert ch_file.is_file(), f"Missing chapter {ch_rel} for {fpath.name}"
            txt = ch_file.read_text(encoding="utf-8")
            assert f"assets/images/papers/{fpath.name}" in txt, (
                f"Registered figure {fpath.name} is not embedded in {ch_rel}"
            )

    disk_imgs = {
        p.name
        for p in PAPERS_DIR.iterdir()
        if p.is_file() and p.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp", ".gif", ".svg"}
    }
    assert seen == disk_imgs, f"Unregistered or missing files in papers/: {seen ^ disk_imgs}"

    used: set[str] = set()
    pat = re.compile(r"assets/images/papers/([A-Za-z0-9._-]+)")
    for md in (ROOT / "docs").rglob("*.md"):
        if md.name == "原图来源与使用说明.md":
            continue
        for m in pat.finditer(md.read_text(encoding="utf-8")):
            if not m.group(1).endswith(".json"):
                used.add(m.group(1))
    assert seen == used, f"Manifest vs Markdown embedded paper figures mismatch: {seen ^ used}"

    print(
        f"Verified {len(records)} open-license original paper & Wikimedia figures: "
        f"100% SHA-256 intact, open-license compliant, and embedded in target chapters."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
