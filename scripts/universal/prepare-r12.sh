#!/usr/bin/env bash
# SPDX-License-Identifier: GPL-3.0-or-later
set -euo pipefail
ROOT=$(cd "$(dirname "$0")/../.." && pwd)
REPO=https://github.com/K9T7/droidvm-gpu-build
TAG=wingpu-a830-48029114197
PIN=63df36a26dd114ee37f5b210edb3edc2a3e2cd5f
ASSETS="$ROOT/app/src/main/assets/universal"
WORK=$(mktemp -d)
trap 'rm -rf "$WORK"' EXIT
# Confirm the release tag points to the exact audited source.
REFS=$(git ls-remote "$REPO.git" "refs/tags/$TAG" "refs/tags/$TAG^{}")
ACTUAL=$(printf '%s\n' "$REFS" | awk '$2 ~ /\^\{\}$/ {print $1}')
if [ -z "$ACTUAL" ]; then ACTUAL=$(printf '%s\n' "$REFS" | awk -v t="refs/tags/$TAG" '$2==t {print $1}'); fi
test "$ACTUAL" = "$PIN"
cd "$WORK"
for f in DroidVM-GPU-Setup.exe SHA256SUMS.txt; do
  curl --fail --location --retry 4 --silent --show-error "$REPO/releases/download/$TAG/$f" -o "$f"
done
python3 - <<'PY'
from pathlib import Path
import hashlib, re
p=Path("DroidVM-GPU-Setup.exe")
s=Path("SHA256SUMS.txt").read_text(encoding="utf-8-sig")
entries=[m.group(1).lower() for l in s.splitlines() if (m:=re.fullmatch(r"([a-fA-F0-9]{64})\s+\*?DroidVM-GPU-Setup\.exe\s*", l))]
assert len(entries)==1, "missing or duplicate installer checksum"
assert hashlib.sha256(p.read_bytes()).hexdigest()==entries[0], "installer hash mismatch"
assert p.read_bytes()[:2]==b"MZ"
PY
truncate -s 256M fat.raw
mkfs.fat -F 32 -h 2048 -n WINGPU_R12 fat.raw
mcopy -i fat.raw DroidVM-GPU-Setup.exe ::/
mdir -i fat.raw ::/
python3 - <<'PY'
import os, struct, shutil
size=os.path.getsize("fat.raw")//512
mbr=bytearray(512)
mbr[440:444]=os.urandom(4)
mbr[446:462]=struct.pack("<B3sB3sII",0,b"\x20\x21\x00",0x0C,b"\xfe\xff\xff",2048,size)
mbr[510:512]=b"\x55\xaa"
with open("disk.raw","wb") as out:
    out.write(mbr)
    out.seek(2048*512)
    with open("fat.raw","rb") as src: shutil.copyfileobj(src,out)
PY
qemu-img convert -f raw -O qcow2 -o compat=1.1 disk.raw Windows-GPU-R12.qcow2
qemu-img check Windows-GPU-R12.qcow2
qemu-img compare -f raw -F qcow2 disk.raw Windows-GPU-R12.qcow2
mkdir -p "$ASSETS"
cp Windows-GPU-R12.qcow2 "$ASSETS/"
sha256sum Windows-GPU-R12.qcow2 | awk '{print $1}' > "$ASSETS/Windows-GPU-R12.sha256"
printf '%s\n' "$REPO/tree/$PIN" "$REPO/releases/tag/$TAG" > "$ASSETS/Windows-GPU-R12.source.txt"
echo "Verified R12 disk prepared."
