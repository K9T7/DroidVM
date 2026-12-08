#!/usr/bin/env python3
"""Reproduce the reference phone's R13 host, with only a new app-private path."""
import copy
import hashlib
import io
import json
from pathlib import Path, PurePosixPath
import subprocess
import sys
import tarfile
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parents[2]
ASSETS = ROOT / "app/src/main/assets"
ARC = "prebuilt-arm64-v8a.tar.xz"
MAN = "prebuilt-arm64-v8a.json"
BUNDLE = "e6dca02ec7a461dc327159ff04ea883e310c5d8bf1037d9cdc598ba39693ce32"
BASE_ARC = "597eb792bc43f2e4f6cbfe280ec465aaa6a2f3bc0b85f948e075b17d7f4d6f21"
BASE_MAN = "a8fa37eefd0932eb113aacc8e305237dc90e0087ff7d36e04607a1c56fa19271"
WRAPPER_SHA = "2f68a5f9a97a824dc8093934b6150fc837253e4ada6fa1d922d2402d60d91fdd"
WRAPPER = "usr/bin/crosvm"
REAL = "usr/bin/crosvm-v3-real"
SOURCE_WRAPPER = Path(__file__).with_name("reference-crosvm-wrapper.sh")
BASE = {
    WRAPPER: "ddc1059a74dc61bc55238842401c413dda6d0037ce8fd6860b86739c30f2eb51",
    "usr/lib/libvirglrenderer.so": "f625d424c89c9c9fb682a81edfa1531ed128e92dc32fe0356a3696e2c00ee47b",
    "usr/lib/libgfxstream_backend.so": "ed5395e443fb2b3f71f647e80e6f434e93b342b463ce841c9319903affedbf52",
    "usr/lib/libvncserver.so": "eaf7d95c7f4fe0ca8a935192442f332e9313ba51563c5990a063759348eeeb00",
}
# Actual installed hashes reported by the working reference phone.
REFERENCE = {
    REAL: "123a0a757806e0d00db3ad4f461c7cf4b83b89bc40d03519f842a4596f6469db",
    "usr/lib/libvirglrenderer.so": "a163484eb04a8448d773a1e00c1e77fe2745e08ffc6f11dc98e4728ce5d156c1",
    "usr/lib/libgfxstream_backend.so": "ed5395e443fb2b3f71f647e80e6f434e93b342b463ce841c9319903affedbf52",
    "usr/lib/libvncserver.so": "eaf7d95c7f4fe0ca8a935192442f332e9313ba51563c5990a063759348eeeb00",
}

def sha(data):
    return hashlib.sha256(data).hexdigest()

def wrapper():
    original = SOURCE_WRAPPER.read_bytes()
    assert len(original) == 696 and sha(original) == WRAPPER_SHA
    old = b"/data/data/cn.classfun.droidvm/usr/bin/crosvm-v3-real"
    new = b"/data/data/cn.classfun.droidvr/usr/bin/crosvm-v3-real"
    assert original.count(old) == 1
    return original.replace(old, new)

def expected():
    return dict(REFERENCE, **{WRAPPER: sha(wrapper())})

def canonical(name):
    p = PurePosixPath(name)
    assert not p.is_absolute() and ".." not in p.parts
    return str(p)

def rows(manifest):
    out = {r["file"]: r for r in manifest["hash"]}
    assert len(out) == len(manifest["hash"])
    return out

def verify(archive, manifest, hashes):
    lookup = rows(manifest)
    seen = set()
    with tarfile.open(fileobj=archive, mode="r:xz") as tar:
        for m in tar:
            if not m.isfile():
                assert m.isdir(), m.name
                continue
            name = canonical(m.name)
            assert name in lookup and name not in seen, name
            data = tar.extractfile(m).read()
            assert sha(data) == lookup[name]["sha256"], name
            if name in hashes:
                assert sha(data) == hashes[name], name
            if name in (REAL, WRAPPER):
                assert m.mode & 0o111
                if name == WRAPPER and REAL in hashes:
                    assert data == wrapper()
                else:
                    assert data[:4] == b"\x7fELF"
            seen.add(name)
    assert seen == set(lookup)
    assert set(hashes) <= seen

def test_wrapper():
    with tempfile.TemporaryDirectory() as d:
        fake = Path(d) / "real"
        fake.write_text("#!/bin/sh\nprintf '%s\\n' \"$@\"\n")
        fake.chmod(0o755)
        w = Path(d) / "wrapper"
        w.write_bytes(wrapper().replace(b"/data/data/cn.classfun.droidvr/usr/bin/crosvm-v3-real", str(fake).encode()))
        cases = [
            (["run","--input","stylus[path=/tmp/pen,name=Pen]","--input","mouse[path=/tmp/m]","--mem","4096"], ["run","--input","mouse[path=/tmp/m]","--mem","4096"]),
            (["run","--input=stylus[path=/tmp/pen]","--input","keyboard[path=/tmp/k]"], ["run","--input","keyboard[path=/tmp/k]"]),
            (["run","--input","multi-touch[path=/tmp/t,name=Touch]","--gpu","backend=virgl"], ["run","--input","multi-touch[path=/tmp/t,name=Touch]","--gpu","backend=virgl"]),
            (["run","--help"], ["run","--help"]),
        ]
        for args, want in cases:
            result = subprocess.run(["/bin/sh", str(w), *args], check=True, capture_output=True, text=True)
            assert result.stdout.splitlines() == want, (args, result.stdout)
    print("Reference wrapper argument regression tests passed")

def prepare(bundle_path):
    test_wrapper()
    bundle = bundle_path.read_bytes()
    assert sha(bundle) == BUNDLE
    payload = {}
    with tarfile.open(fileobj=io.BytesIO(bundle), mode="r:gz") as tar:
        for m in tar:
            if m.isdir():
                continue
            name = canonical(m.name)
            assert m.isfile() and "/" not in name and name not in payload
            payload[name] = tar.extractfile(m).read()
    for line in payload["SHA256SUMS.txt"].decode().splitlines():
        digest, name = line.split(maxsplit=1)
        assert sha(payload[name.strip().lstrip("*")]) == digest
    replacements = {REAL: payload["crosvm"], WRAPPER: wrapper()}
    for p in REFERENCE:
        if p != REAL:
            replacements[p] = payload[PurePosixPath(p).name]
    assert {p: sha(data) for p, data in replacements.items()} == expected(), "Reference phone runtime mismatch"
    archive = ASSETS / "prebuilts" / ARC
    manifest_path = ASSETS / "prebuilts" / MAN
    assert sha(archive.read_bytes()) == BASE_ARC, "Base archive differs from uploaded official APK"
    assert sha(manifest_path.read_bytes()) == BASE_MAN, "Base manifest differs from uploaded official APK"
    manifest = json.loads(manifest_path.read_text())
    lookup = rows(manifest)
    assert REAL not in lookup
    with archive.open("rb") as src:
        verify(src, manifest, BASE)
    tmp = archive.with_suffix(".reference.tmp")
    with tarfile.open(archive, "r:xz") as src, tarfile.open(tmp, "w:xz", format=tarfile.GNU_FORMAT, preset=6) as dst:
        for m in src:
            name = canonical(m.name)
            if m.isfile():
                data = replacements[name] if name in replacements else src.extractfile(m).read()
                m.size = len(data)
                dst.addfile(m, io.BytesIO(data))
                if name == WRAPPER:
                    binary = copy.copy(m)
                    binary.name = m.name + "-v3-real"
                    binary.size = len(replacements[REAL])
                    dst.addfile(binary, io.BytesIO(replacements[REAL]))
            else:
                assert m.isdir()
                dst.addfile(m)
    for p, digest in expected().items():
        if p == REAL:
            manifest["hash"].append(dict(lookup[WRAPPER], file=p, sha256=digest))
        else:
            lookup[p]["sha256"] = digest
    with tmp.open("rb") as src:
        verify(src, manifest, expected())
    tmp.replace(archive)
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n")
    marker = ASSETS / "universal/R13-host-receipt.txt"
    marker.parent.mkdir(parents=True, exist_ok=True)
    marker.write_text(json.dumps({"official_revision": "54005d71200d5432f67a0b1fa50c904df27251bc", "original_wrapper_sha256": WRAPPER_SHA, "host_files": expected()}, indent=2) + "\n")
    print("Reference host archive verified:", expected())

def verify_apk(apk):
    with zipfile.ZipFile(apk) as z:
        marker = json.loads(z.read("assets/universal/R13-host-receipt.txt"))
        assert marker["host_files"] == expected()
        manifest = json.loads(z.read("assets/prebuilts/" + MAN))
        with z.open("assets/prebuilts/" + ARC) as data:
            verify(data, manifest, expected())
    print("Final APK matches reference runtime, wrapper and all manifest entries")

if __name__ == "__main__":
    assert len(sys.argv) == 3
    if sys.argv[1] == "prepare":
        prepare(Path(sys.argv[2]))
    elif sys.argv[1] == "verify-apk":
        verify_apk(Path(sys.argv[2]))
    else:
        raise SystemExit("Use prepare or verify-apk")
