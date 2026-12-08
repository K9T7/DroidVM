#!/usr/bin/env python3
"""Integrate the pinned ARM64 R13 host into the existing upstream APK asset.
No device files are touched. Keep the exact upstream archive paths and modes,
update the corresponding manifest, and verify every regular file after repack.
"""
import hashlib
import io
import json
import pathlib
import sys
import tarfile
import zipfile

ROOT = pathlib.Path(__file__).resolve().parents[2]
ASSETS = ROOT / "app/src/main/assets"
ARC = "prebuilt-arm64-v8a.tar.xz"
MAN = "prebuilt-arm64-v8a.json"
BUNDLE = "e6dca02ec7a461dc327159ff04ea883e310c5d8bf1037d9cdc598ba39693ce32"
R13 = "123a0a757806e0d00db3ad4f461c7cf4b83b89bc40d03519f842a4596f6469db"
BASE = {
    "usr/bin/crosvm": "ddc1059a74dc61bc55238842401c413dda6d0037ce8fd6860b86739c30f2eb51",
    "usr/lib/libvirglrenderer.so": "f625d424c89c9c9fb682a81edfa1531ed128e92dc32fe0356a3696e2c00ee47b",
    "usr/lib/libgfxstream_backend.so": "ed5395e443fb2b3f71f647e80e6f434e93b342b463ce841c9319903affedbf52",
    "usr/lib/libvncserver.so": "eaf7d95c7f4fe0ca8a935192442f332e9313ba51563c5990a063759348eeeb00",
}

def sha(data):
    return hashlib.sha256(data).hexdigest()

def canonical(name):
    if name.startswith("./"):
        name = name[2:]
    p = pathlib.PurePosixPath(name)
    assert not p.is_absolute() and ".." not in p.parts, name
    return str(p)

def items(manifest):
    rows = manifest["hash"]
    result = {row["file"]: row for row in rows}
    assert len(result) == len(rows)
    return result

def verify_archive(archive, manifest, expected):
    rows = items(manifest)
    seen = set()
    with tarfile.open(fileobj=archive, mode="r:xz") as tar:
        for m in tar:
            if not m.isfile():
                assert m.isdir(), f"Unsupported entry: {m.name}"
                continue
            name = canonical(m.name)
            assert name in rows and name not in seen, name
            data = tar.extractfile(m).read()
            assert sha(data) == rows[name]["sha256"], name
            if name in expected:
                assert sha(data) == expected[name], name
            if name == "usr/bin/crosvm":
                assert m.mode & 0o111 and data[:4] == b"\x7fELF"
            seen.add(name)
    assert seen == set(rows), (set(rows) - seen, seen - set(rows))
    assert set(expected) <= seen

def prepare(bundle_path):
    bundle = bundle_path.read_bytes()
    assert sha(bundle) == BUNDLE, "Host bundle checksum mismatch"
    payload = {}
    receipts = {}
    with tarfile.open(fileobj=io.BytesIO(bundle), mode="r:gz") as t:
        for m in t:
            name = canonical(m.name)
            if m.isdir():
                continue
            assert m.isfile() and "/" not in name and name not in payload, name
            payload[name] = t.extractfile(m).read()
    for line in payload["SHA256SUMS.txt"].decode().splitlines():
        digest, name = line.split(maxsplit=1)
        assert sha(payload[name.strip().lstrip("*")]) == digest
    for name in ("R3-receipt.txt", "R5-receipt.txt", "R13-receipt.txt"):
        receipts[name] = payload[name].decode()
    assert sha(payload["crosvm"]) == R13
    replacements = {p: payload[pathlib.PurePosixPath(p).name] for p in BASE}
    expected = {p: sha(data) for p, data in replacements.items()}
    archive = ASSETS / "prebuilts" / ARC
    manifest_path = ASSETS / "prebuilts" / MAN
    manifest = json.loads(manifest_path.read_text())
    rows = items(manifest)
    assert all(rows[p]["sha256"] == h for p, h in BASE.items()), "Unexpected upstream runtime; use pinned submodule"
    with archive.open("rb") as src:
        verify_archive(src, manifest, BASE)
    tmp = archive.with_suffix(".r13.tmp")
    with tarfile.open(archive, "r:xz") as src, tarfile.open(tmp, "w:xz", format=tarfile.GNU_FORMAT, preset=6) as dst:
        for m in src:
            name = canonical(m.name)
            if m.isfile():
                data = replacements[name] if name in replacements else src.extractfile(m).read()
                m.size = len(data)
                dst.addfile(m, io.BytesIO(data))
            else:
                assert m.isdir()
                dst.addfile(m)
    for p, h in expected.items():
        rows[p]["sha256"] = h
    with tmp.open("rb") as src:
        verify_archive(src, manifest, expected)
    tmp.replace(archive)
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n")
    marker = ASSETS / "universal/R13-host-receipt.txt"
    marker.parent.mkdir(parents=True, exist_ok=True)
    marker.write_text(json.dumps({"host_bundle_sha256": BUNDLE, "host_files": expected, "receipts": receipts}, indent=2) + "\n")
    print("R13 embedded host verified", expected)

def verify_apk(apk):
    with zipfile.ZipFile(apk) as z:
        marker = json.loads(z.read("assets/universal/R13-host-receipt.txt"))
        expected = marker["host_files"]
        assert marker["host_bundle_sha256"] == BUNDLE
        assert set(expected) == set(BASE) and expected["usr/bin/crosvm"] == R13
        manifest = json.loads(z.read("assets/prebuilts/" + MAN))
        with z.open("assets/prebuilts/" + ARC) as data:
            verify_archive(data, manifest, expected)
    print("APK R13 host and all manifest entries verified")

if __name__ == "__main__":
    assert len(sys.argv) == 3
    if sys.argv[1] == "prepare":
        prepare(pathlib.Path(sys.argv[2]))
    elif sys.argv[1] == "verify-apk":
        verify_apk(pathlib.Path(sys.argv[2]))
    else:
        raise SystemExit("Use prepare or verify-apk")
