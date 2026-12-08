#!/usr/bin/env python3
"""Build-only compatibility patch for the pinned R13 host, not upstream CrosVM.
R13 does not accept --input stylus; keep all other input devices and GPU intact.
"""
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[2]
DAEMON = ROOT / "daemon"
PIN = "9989d1bb5f541d1637aca491d1901c64af8ce193"
assert subprocess.check_output(["git", "-C", str(DAEMON), "rev-parse", "HEAD"], text=True).strip() == PIN
path = DAEMON / "vm/crosvm_command.cpp"
source = path.read_text()
old = '''    void pens(CrosvmLaunch& launch) {
        for (const auto& id : launch.native_input_screens) {
            const auto path = socket_path(id, "pen", true);
            launch.input_sockets.push_back({id, input_channel_pen, path});
            args.push_back("--input");
            args.push_back("stylus[path=" + path + ",name=DroidVM Pen (" + id + ")]");
        }
    }'''
new = '''    void pens(CrosvmLaunch& launch) {
        // Universal R13 host predates the stylus input variant. Do not create
        // either the unsupported device or its corresponding input socket.
        if (!launch.native_input_screens.empty())
            launch.warnings.push_back("R13 crosvm has no stylus input; pen disabled");
    }'''
assert source.count(old) == 1, "Unexpected daemon input implementation"
patched = source.replace(old, new, 1)
assert 'args.push_back("stylus[' not in patched
assert 'launch.input_sockets.push_back({id, input_channel_pen, path});' not in patched
for device in ("multi-touch", "absolute-mouse", "keyboard", "mouse"):
    assert f'args.push_back("{device}[path=' in patched, device
assert patched.replace(new, old, 1) == source
path.write_text(patched)
print("R13 input compatibility: stylus argument and socket removed; other launch logic unchanged")
