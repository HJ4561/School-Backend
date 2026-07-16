#!/usr/bin/env python
"""Django's command-line utility for administrative tasks."""
import os
import sys
from pathlib import Path


def main():
    # Ensure the parent directory of `school_assistant/` is on sys.path.
    # This fixes ModuleNotFoundError when the current working directory differs.
    # `manage.py` is inside .../School-Management-System-Backend/school_assistant/
    # We need .../School-Management-System-Backend/ on sys.path so apps like
    # `accounts`, `administration`, etc can be imported as top-level modules.
    school_assistant_dir = Path(__file__).resolve().parent
    backend_root = school_assistant_dir.parent
    sys.path.insert(0, str(backend_root))


    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "school_assistant.config.settings")

    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc

    execute_from_command_line(sys.argv)


if __name__ == "__main__":
    main()

