#!/usr/bin/env python
# Administrative Task Management Utility For Django Project
import os
import sys

# Entry Point Command Function For Administrative Script
def Main():
    # Set Default Settings Module Path For HabotServer Engine
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'HabotServer.Settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as ExceptionError:
        raise ImportError(
            "Could Not Import Django. Ensure It Is Installed And Available On Environment Path."
        ) from ExceptionError
    execute_from_command_line(sys.argv)

if __name__ == '__main__':
    Main()
