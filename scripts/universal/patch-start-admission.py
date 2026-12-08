#!/usr/bin/env python3
"""Expose start refusal causes without bypassing admission or modifying GPU."""
from pathlib import Path
import subprocess

root = Path(__file__).resolve().parents[2] / "daemon"
assert subprocess.check_output(["git", "-C", str(root), "rev-parse", "HEAD"], text=True).strip() == "9989d1bb5f541d1637aca491d1901c64af8ce193"
path = root / "vm/runtime.cpp"
source = path.read_text()
changes = [
  [
    "        if (state_ != State::stopped || worker_) return false;",
    "        if (state_ != State::stopped || worker_) { start_refusal_ = \"VM is not stopped or its previous worker is still active\"; return false; }"
  ],
  [
    "        if (error.code() == ErrorCode::unavailable) return false;\n        throw;\n    }\n    if (retired_ || context_.shutting_down()) return false;",
    "        if (error.code() == ErrorCode::unavailable) { std::lock_guard state(state_mutex_); start_refusal_ = error.what(); return false; }\n        throw;\n    }\n    if (retired_ || context_.shutting_down()) { std::lock_guard state(state_mutex_); start_refusal_ = \"VM runtime retired or daemon shutting down\"; return false; }"
  ],
  [
    "        if (state_ != State::stopped && state_ != State::rebooting) return false;\n        relaunch = state_ == State::rebooting;\n        idle_.wait_for(state, 1s, [&] { return !worker_; });\n        if (worker_) return false;",
    "        if (state_ != State::stopped && state_ != State::rebooting) { start_refusal_ = \"VM is not in a startable state\"; return false; }\n        relaunch = state_ == State::rebooting;\n        idle_.wait_for(state, 1s, [&] { return !worker_; });\n        if (worker_) { start_refusal_ = \"Previous VM worker has not exited\"; return false; }"
  ],
  [
    "        if (!setup_taps()) { release_disks(); return false; }",
    "        if (!setup_taps()) { release_disks(); std::lock_guard state(state_mutex_); if (start_refusal_.empty()) start_refusal_ = \"Virtual network setup failed; check VM network configuration\"; return false; }"
  ],
  [
    "        context_.warn(\"Cannot start VM \" + config::string(config(), \"name\") + \": \" + error.what());\n        cleanup_taps();",
    "        context_.warn(\"Cannot start VM \" + config::string(config(), \"name\") + \": \" + error.what());\n        if (auto* output = log(\"stdio\")) output->append(std::string(\"start admission failed: \") + error.what() + \"\\n\");\n        if (!context_.private_console) { std::lock_guard state(state_mutex_); start_refusal_ = error.what(); }\n        cleanup_taps();"
  ],
  [
    "        if (auto* stdio = log(\"stdio\")) stdio->append(std::string(\"network setup failed: \") + error.what() + \"\\n\");",
    "        if (auto* stdio = log(\"stdio\")) stdio->append(std::string(\"network setup failed: \") + error.what() + \"\\n\");\n        if (!context_.private_console) { std::lock_guard state(state_mutex_); start_refusal_ = std::string(\"Network setup failed: \") + error.what(); }"
  ]
]
for before, after in changes:
    assert source.count(before) == 1, before
    source = source.replace(before, after, 1)
path.write_text(source)
print("VM admission failure reasons exposed; safety checks unchanged")
