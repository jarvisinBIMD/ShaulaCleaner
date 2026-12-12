"""ShaulaCleaner launcher.  Usage: pythonw run.py   (--debug opens the developer tools)

Windows, macOS and Linux (4.0.0): what differs between them is in shaulacleaner/platform."""
import os
import sys

if __name__ == "__main__" and getattr(sys, "frozen", False):
    # The storage scan reads the NTFS table with worker processes. In the installed exe a worker is started as
    # "ShaulaCleaner.exe --multiprocessing-fork ...": freeze_support() turns it into a worker and exits, instead of
    # letting it boot a whole second ShaulaCleaner (which made copies pile up and the window reopen by itself).
    # Only there: from source it does nothing (workers start as python -c ...), and importing multiprocessing cost
    # the source start 40-70 ms before anything else could begin (the exe imports it anyway, in PyInstaller's hook).
    import multiprocessing
    multiprocessing.freeze_support()

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from shaulacleaner.app import main  # noqa: E402

if __name__ == "__main__":
    main()
