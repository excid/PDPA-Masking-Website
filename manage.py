#!/usr/bin/env python
"""Django command-line utility."""
import os
import sys


def main() -> None:
    # Vercel sets VERCEL=1 at build and runtime, and runs manage.py to discover settings.
    default_settings = "config.settings.prod" if os.environ.get("VERCEL") else "config.settings.dev"
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", default_settings)
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:  # pragma: no cover
        raise ImportError(
            "ไม่พบ Django — สร้าง virtualenv แล้ว pip install -r requirements-dev.txt หรือรันผ่าน docker"
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == "__main__":
    main()
