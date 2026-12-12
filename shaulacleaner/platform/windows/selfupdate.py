"""Windows: ShaulaCleaner's own updates stay entirely in engine/selfupdate.py (base.selfupdate): the installer
(ShaulaCleaner-Setup-X.exe) or, in the portable version, ShaulaCleaner-Portable-X.zip, exactly as before 4.0."""

NATIVE = True


def asset_kind(portable):
    return "portable" if portable else "setup"
