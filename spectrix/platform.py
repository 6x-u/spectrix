import os
import sys
import struct


def detect_os():
    p = sys.platform.lower()
    if p.startswith("win"):
        return "windows"
    if p.startswith("linux"):
        if "ANDROID_ROOT" in os.environ or "TERMUX_VERSION" in os.environ:
            return "android"
        return "linux"
    if p.startswith("darwin"):
        return "macos"
    if p.startswith("freebsd"):
        return "freebsd"
    return p


def supports_truecolor():
    ct = os.environ.get("COLORTERM", "").lower()
    if ct in ("truecolor", "24bit"):
        return True

    term = os.environ.get("TERM", "").lower()
    if "256color" in term or "24bit" in term:
        return True

    term_program = os.environ.get("TERM_PROGRAM", "").lower()
    if term_program in ("iterm.app", "hyper", "mintty"):
        return True

    if detect_os() == "windows":
        try:
            ver = sys.getwindowsversion()
            if ver.major >= 10 and ver.build >= 14393:
                return True
        except AttributeError:
            pass

    return False


def supports_256color():
    term = os.environ.get("TERM", "").lower()
    if "256color" in term:
        return True
    if supports_truecolor():
        return True
    return False


def supports_ansi():
    if os.environ.get("NO_COLOR"):
        return False

    if hasattr(sys.stdout, "isatty") and sys.stdout.isatty():
        return True

    if os.environ.get("TERM"):
        return True

    return False


def get_terminal_width():
    try:
        columns = os.get_terminal_size().columns
        return columns
    except (AttributeError, ValueError, OSError):
        pass

    try:
        columns = int(os.environ.get("COLUMNS", 80))
        return columns
    except (ValueError, TypeError):
        pass

    return 80


def enable_windows_ansi():
    if detect_os() != "windows":
        return

    try:
        import ctypes
        kernel32 = ctypes.windll.kernel32
        handle = kernel32.GetStdHandle(-11)
        mode = ctypes.c_ulong()
        kernel32.GetConsoleMode(handle, ctypes.byref(mode))
        kernel32.SetConsoleMode(handle, mode.value | 0x0004)
    except Exception:
        pass


PLATFORM = detect_os()
TRUECOLOR = supports_truecolor()
COLOR256 = supports_256color()
ANSI = supports_ansi()
WIDTH = get_terminal_width()
