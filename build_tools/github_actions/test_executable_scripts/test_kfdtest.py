# Copyright Advanced Micro Devices, Inc.
# SPDX-License-Identifier: MIT

import logging
import os
import platform
import shlex
import subprocess
from pathlib import Path

THEROCK_BIN_DIR = os.getenv("THEROCK_BIN_DIR")
AMDGPU_FAMILIES = os.getenv("AMDGPU_FAMILIES")
os_type = platform.system().lower()

logging.basicConfig(level=logging.INFO)

cwd_dir = Path(THEROCK_BIN_DIR)
environ_vars = os.environ.copy()

# kfdtest should be run via run_kfdtest.sh script which handles
# platform-specific test exclusions from kfdtest.exclude
cmd = ["./run_kfdtest.sh"]

# Commented out: CI sets TEST_TYPE=QUICK by default, which would always use core_sws
# For now, always run the full test suite
# test_type = os.getenv("TEST_TYPE", "standard")
# if test_type == "quick":
#     cmd.extend(["-p", "core_sws"])

logging.info(f"++ Exec [{cwd_dir}]$ {shlex.join(cmd)}")
subprocess.run(cmd, cwd=cwd_dir, check=True, env=environ_vars)
