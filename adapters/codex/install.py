#!/usr/bin/env python3
"""Compatibility wrapper forwarding to adapters/install.py."""

from __future__ import annotations

from pathlib import Path
import sys

if __name__ == "__main__":
    _repo_root = str(Path(__file__).resolve().parents[2])
    if _repo_root not in sys.path:
        sys.path.insert(0, _repo_root)

from adapters.install import (  # noqa: E402,F401
    EXTENSIONS_ROOT,
    HOST_PRESETS,
    ROOT,
    ConfigurationError,
    Entry,
    configure_cli_output,
    create_link,
    install,
    is_builtin_extension,
    is_junction,
    list_builtin_extensions,
    load_catalog,
    load_extension,
    main,
    owned_link,
    remove_owned_link,
    resolve_extension_dir,
    resolve_target_dir,
    status,
    target_lock,
    uninstall,
)


if __name__ == "__main__":
    configure_cli_output()
    sys.exit(main())
