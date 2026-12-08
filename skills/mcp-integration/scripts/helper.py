#!/usr/bin/env python3
"""Dependency-free local environment check for Powerful Marketer MCP."""

from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path


def main() -> int:
    root = Path(__file__).resolve().parents[3]
    required = ["server.py", "powerful_marketer_core.py", "pyproject.toml"]
    missing = [name for name in required if not (root / name).is_file()]
    result = {
        "project_root": str(root),
        "python_version": sys.version.split()[0],
        "python_supported": sys.version_info >= (3, 11),
        "mcp_sdk_importable": importlib.util.find_spec("mcp") is not None,
        "missing_required_files": missing,
        "ready": sys.version_info >= (3, 11) and not missing and importlib.util.find_spec("mcp") is not None,
        "note": "A local health check does not prove that an MCP host has connected.",
    }
    print(json.dumps(result, indent=2))
    return 0 if result["ready"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
