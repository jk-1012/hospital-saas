from django.core.management import execute_from_command_line
import os
import sys

if __name__ == "__main__":
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "app.settings.production")
    try:
        execute_from_command_line(sys.argv)
    except Exception as exc:
        raise SystemExit(f"Error: {exc}")