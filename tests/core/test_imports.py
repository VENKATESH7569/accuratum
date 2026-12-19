"""Keep the rendering dependency out of the computation layer."""

import subprocess
import sys
from pathlib import Path


def test_core_imports_do_not_load_matplotlib():
    # A fresh interpreter avoids imports made by pytest or the renderer tests.
    script = """
import importlib
import pkgutil
import sys

import accuratum.core

modules = pkgutil.walk_packages(accuratum.core.__path__, accuratum.core.__name__ + ".")
for module in modules:
    importlib.import_module(module.name)
    if "matplotlib" in sys.modules:
        raise RuntimeError(f"matplotlib loaded while importing {module.name}")
"""
    subprocess.run([sys.executable, "-c", script], cwd=Path(__file__).resolve().parents[2], check=True)
