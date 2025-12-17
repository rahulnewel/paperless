    #!/usr/bin/env python3
import os
import sys

if __name__ == "__main__":
    from dotenv import load_dotenv
    load_dotenv()

    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "paperless.settings")

    if os.name == 'nt':
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        magic_bin = os.path.join(base_dir, '.venv', 'Lib', 'site-packages', 'magic', 'libmagic')
        if os.path.exists(magic_bin):
            os.environ['PATH'] = magic_bin + os.pathsep + os.environ.get('PATH', '')
            if hasattr(os, 'add_dll_directory'):
                 os.add_dll_directory(magic_bin)

    from django.core.management import execute_from_command_line

    execute_from_command_line(sys.argv)
