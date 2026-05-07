from spectrix._native import ansi_fg, ansi_bg, ansi_reset
from spectrix.rgb import Color


BOLD = "\033[1m"
DIM = "\033[2m"
ITALIC = "\033[3m"
UNDERLINE = "\033[4m"
BLINK = "\033[5m"
RAPID_BLINK = "\033[6m"
REVERSE = "\033[7m"
HIDDEN = "\033[8m"
STRIKE = "\033[9m"
DOUBLE_UNDERLINE = "\033[21m"
OVERLINE = "\033[53m"
RESET = "\033[0m"

BOLD_OFF = "\033[22m"
DIM_OFF = "\033[22m"
ITALIC_OFF = "\033[23m"
UNDERLINE_OFF = "\033[24m"
BLINK_OFF = "\033[25m"
REVERSE_OFF = "\033[27m"
HIDDEN_OFF = "\033[28m"
STRIKE_OFF = "\033[29m"


class Style:

    __slots__ = ("_fg", "_bg", "_attrs")

    def __init__(self):
        self._fg = None
        self._bg = None
        self._attrs = []

    def fg(self, r_or_color, g=None, b=None):
        s = Style()
        s._bg = self._bg
        s._attrs = list(self._attrs)
        if isinstance(r_or_color, Color):
            s._fg = r_or_color
        elif isinstance(r_or_color, str):
            s._fg = Color.from_hex(r_or_color)
        elif isinstance(r_or_color, (tuple, list)):
            s._fg = Color(r_or_color[0], r_or_color[1], r_or_color[2])
        elif g is not None and b is not None:
            s._fg = Color(r_or_color, g, b)
        else:
            s._fg = Color(r_or_color, r_or_color, r_or_color)
        return s

    def bg(self, r_or_color, g=None, b=None):
        s = Style()
        s._fg = self._fg
        s._attrs = list(self._attrs)
        if isinstance(r_or_color, Color):
            s._bg = r_or_color
        elif isinstance(r_or_color, str):
            s._bg = Color.from_hex(r_or_color)
        elif isinstance(r_or_color, (tuple, list)):
            s._bg = Color(r_or_color[0], r_or_color[1], r_or_color[2])
        elif g is not None and b is not None:
            s._bg = Color(r_or_color, g, b)
        else:
            s._bg = Color(r_or_color, r_or_color, r_or_color)
        return s

    def _add_attr(self, attr):
        s = Style()
        s._fg = self._fg
        s._bg = self._bg
        s._attrs = list(self._attrs)
        s._attrs.append(attr)
        return s

    def bold(self):
        return self._add_attr(BOLD)

    def dim(self):
        return self._add_attr(DIM)

    def italic(self):
        return self._add_attr(ITALIC)

    def underline(self):
        return self._add_attr(UNDERLINE)

    def blink(self):
        return self._add_attr(BLINK)

    def reverse(self):
        return self._add_attr(REVERSE)

    def hidden(self):
        return self._add_attr(HIDDEN)

    def strike(self):
        return self._add_attr(STRIKE)

    def double_underline(self):
        return self._add_attr(DOUBLE_UNDERLINE)

    def overline(self):
        return self._add_attr(OVERLINE)

    def render(self, text):
        parts = []
        for attr in self._attrs:
            parts.append(attr)
        if self._fg:
            parts.append(self._fg.fg())
        if self._bg:
            parts.append(self._bg.bg())
        parts.append(text)
        parts.append(RESET)
        return "".join(parts)

    def __call__(self, text):
        return self.render(text)

    def __repr__(self):
        info = []
        if self._fg:
            info.append("fg={}".format(self._fg.hex))
        if self._bg:
            info.append("bg={}".format(self._bg.hex))
        if self._attrs:
            info.append("attrs={}".format(len(self._attrs)))
        return "Style({})".format(", ".join(info))
