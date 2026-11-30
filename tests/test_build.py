import subprocess
import sys
from pathlib import Path

import pytest


@pytest.mark.skipif(
    sys.platform == "win32", reason="Uses a Unix generator to target FreeBSD"
)
def test_freebsd_has_no_prebuilt_archive(tmp_path):
    result = subprocess.run(
        [
            "cmake",
            "-S",
            str(Path(__file__).resolve().parents[1]),
            "-B",
            str(tmp_path / "build"),
            "-G",
            "Unix Makefiles",
            "-DCMAKE_SYSTEM_NAME=FreeBSD",
            "-DCMAKE_TRY_COMPILE_TARGET_TYPE=STATIC_LIBRARY",
            "-DBUILD_CMAKE_FROM_SOURCE=OFF",
            f"-DCMakeProject_SOURCE_DIR={tmp_path}",
        ],
        capture_output=True,
        text=True,
        check=False,
    )

    assert result.returncode != 0
    assert "No pre-built CMake archive is available for FreeBSD" in result.stderr
    assert "CMakeProject-binary-download" not in result.stdout
