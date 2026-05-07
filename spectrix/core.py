import sys
import time
import os

from spectrix.rgb import Color
from spectrix.gradient import Gradient
from spectrix.styles import Style, RESET
from spectrix.palette import Palette
from spectrix._native import ansi_fg, ansi_bg, ansi_reset
from spectrix.platform import (
    PLATFORM, TRUECOLOR, COLOR256, ANSI,
    get_terminal_width, enable_windows_ansi
)


class Spectrix:

    __slots__ = ("_palette", "_auto_reset", "_force_color")

    def __init__(self, force_color=False):
        self._palette = Palette()
        self._auto_reset = True
        self._force_color = force_color

        if PLATFORM == "windows":
            enable_windows_ansi()

    @property
    def palette(self):
        return self._palette

    def rgb(self, r, g, b):
        return _Builder(self, fg=Color(r, g, b))

    def hex(self, hexval):
        return _Builder(self, fg=Color.from_hex(hexval))

    def hsl(self, h, s, l):
        return _Builder(self, fg=Color.from_hsl(h, s, l))

    def hsv(self, h, s, v):
        return _Builder(self, fg=Color.from_hsv(h, s, v))

    def color(self, name):
        c = self._palette.get(name)
        if c is None:
            raise ValueError("unknown color: {}".format(name))
        return _Builder(self, fg=c)

    def define(self, name, r_or_val, g=None, b=None):
        self._palette.define(name, r_or_val, g, b)

    def style(self):
        return Style()

    def gradient(self, *colors, steps=None):
        return _GradientBuilder(self, Gradient(*colors, steps=steps))

    def rainbow(self, steps=None):
        return _GradientBuilder(self, Gradient.rainbow(steps=steps))

    def fire(self, steps=None):
        return _GradientBuilder(self, Gradient.fire(steps=steps))

    def ocean(self, steps=None):
        return _GradientBuilder(self, Gradient.ocean(steps=steps))

    def sunset(self, steps=None):
        return _GradientBuilder(self, Gradient.sunset(steps=steps))

    def neon(self, steps=None):
        return _GradientBuilder(self, Gradient.neon(steps=steps))

    def forest(self, steps=None):
        return _GradientBuilder(self, Gradient.forest(steps=steps))

    def ice(self, steps=None):
        return _GradientBuilder(self, Gradient.ice(steps=steps))

    def lava(self, steps=None):
        return _GradientBuilder(self, Gradient.lava(steps=steps))

    def aurora(self, steps=None):
        return _GradientBuilder(self, Gradient.aurora(steps=steps))

    def panel(self, text, fg=None, bg=None, border_fg=None, padding=1, width=None):
        if width is None:
            width = get_terminal_width() - 2

        lines = text.split("\n")
        max_len = max(len(l) for l in lines) if lines else 0
        inner_w = max(max_len + padding * 2, width - 2)

        top = _box_char("tl") + _box_char("h") * inner_w + _box_char("tr")
        bot = _box_char("bl") + _box_char("h") * inner_w + _box_char("br")

        result = []

        bfg = ""
        breset = ""
        if border_fg:
            if isinstance(border_fg, Color):
                bfg = border_fg.fg()
            elif isinstance(border_fg, (tuple, list)):
                bfg = ansi_fg(border_fg[0], border_fg[1], border_fg[2])
            elif isinstance(border_fg, str):
                c = Color.from_hex(border_fg)
                bfg = c.fg()
            breset = ansi_reset()

        bg_seq = ""
        if bg:
            if isinstance(bg, Color):
                bg_seq = bg.bg()
            elif isinstance(bg, (tuple, list)):
                bg_seq = ansi_bg(bg[0], bg[1], bg[2])
            elif isinstance(bg, str):
                c = Color.from_hex(bg)
                bg_seq = c.bg()

        fg_seq = ""
        if fg:
            if isinstance(fg, Color):
                fg_seq = fg.fg()
            elif isinstance(fg, (tuple, list)):
                fg_seq = ansi_fg(fg[0], fg[1], fg[2])
            elif isinstance(fg, str):
                c = Color.from_hex(fg)
                fg_seq = c.fg()

        result.append(bfg + top + breset)

        for _ in range(padding):
            result.append(
                bfg + _box_char("v") + breset +
                bg_seq + " " * inner_w + ansi_reset() +
                bfg + _box_char("v") + breset
            )

        for line in lines:
            pad_left = " " * padding
            pad_right = " " * (inner_w - len(line) - padding)
            result.append(
                bfg + _box_char("v") + breset +
                bg_seq + fg_seq + pad_left + line + pad_right + ansi_reset() +
                bfg + _box_char("v") + breset
            )

        for _ in range(padding):
            result.append(
                bfg + _box_char("v") + breset +
                bg_seq + " " * inner_w + ansi_reset() +
                bfg + _box_char("v") + breset
            )

        result.append(bfg + bot + breset)

        return "\n".join(result)

    def banner(self, text, fg=None, bg=None, width=None, align="center"):
        if width is None:
            width = get_terminal_width()

        fg_seq = ""
        bg_seq = ""
        if fg:
            if isinstance(fg, Color):
                fg_seq = fg.fg()
            elif isinstance(fg, (tuple, list)):
                fg_seq = ansi_fg(fg[0], fg[1], fg[2])
            elif isinstance(fg, str):
                c = Color.from_hex(fg)
                fg_seq = c.fg()
        if bg:
            if isinstance(bg, Color):
                bg_seq = bg.bg()
            elif isinstance(bg, (tuple, list)):
                bg_seq = ansi_bg(bg[0], bg[1], bg[2])
            elif isinstance(bg, str):
                c = Color.from_hex(bg)
                bg_seq = c.bg()

        if align == "center":
            padded = text.center(width)
        elif align == "right":
            padded = text.rjust(width)
        else:
            padded = text.ljust(width)

        return fg_seq + bg_seq + padded + ansi_reset()

    def print(self, *args, **kwargs):
        sep = kwargs.pop("sep", " ")
        end = kwargs.pop("end", "\n")
        file = kwargs.pop("file", sys.stdout)
        flush = kwargs.pop("flush", False)

        parts = []
        for arg in args:
            parts.append(str(arg))

        output = sep.join(parts) + end
        file.write(output)
        if flush:
            file.flush()

    def animate(self, text, colors=None, speed=0.05, cycles=3, stream=None):
        if stream is None:
            stream = sys.stdout

        if colors is None:
            colors = [
                Color(255, 0, 0), Color(255, 127, 0), Color(255, 255, 0),
                Color(0, 255, 0), Color(0, 0, 255), Color(75, 0, 130),
                Color(148, 0, 211)
            ]
        elif not isinstance(colors[0], Color):
            colors = [
                Color(c[0], c[1], c[2]) if isinstance(c, (tuple, list))
                else Color.from_hex(c) if isinstance(c, str)
                else c
                for c in colors
            ]

        chars = list(text)
        total_frames = len(colors) * cycles

        for frame in range(total_frames):
            line_parts = []
            for i, ch in enumerate(chars):
                if ch in ("\n", "\r", "\t", " "):
                    line_parts.append(ch)
                    continue
                idx = (i + frame) % len(colors)
                c = colors[idx]
                line_parts.append(c.fg() + ch)
            line_parts.append(ansi_reset())

            stream.write("\r" + "".join(line_parts))
            stream.flush()
            time.sleep(speed)

        stream.write("\n")
        stream.flush()

    def typewriter(self, text, fg=None, speed=0.03, stream=None):
        if stream is None:
            stream = sys.stdout

        fg_seq = ""
        if fg:
            if isinstance(fg, Color):
                fg_seq = fg.fg()
            elif isinstance(fg, (tuple, list)):
                fg_seq = ansi_fg(fg[0], fg[1], fg[2])
            elif isinstance(fg, str):
                c = Color.from_hex(fg)
                fg_seq = c.fg()

        for ch in text:
            stream.write(fg_seq + ch)
            stream.flush()
            time.sleep(speed)

        stream.write(ansi_reset() + "\n")
        stream.flush()

    def progress(self, current, total, width=40, fill_fg=None, empty_fg=None, label=""):
        ratio = current / total if total > 0 else 0.0
        filled = int(width * ratio)
        empty = width - filled

        fill_seq = ""
        empty_seq = ""
        if fill_fg:
            if isinstance(fill_fg, Color):
                fill_seq = fill_fg.fg()
            elif isinstance(fill_fg, (tuple, list)):
                fill_seq = ansi_fg(fill_fg[0], fill_fg[1], fill_fg[2])
        if empty_fg:
            if isinstance(empty_fg, Color):
                empty_seq = empty_fg.fg()
            elif isinstance(empty_fg, (tuple, list)):
                empty_seq = ansi_fg(empty_fg[0], empty_fg[1], empty_fg[2])

        bar = fill_seq + "\u2588" * filled + empty_seq + "\u2591" * empty + ansi_reset()
        pct = "{:.0f}%".format(ratio * 100)

        if label:
            return "{} [{}] {}".format(label, bar, pct)
        return "[{}] {}".format(bar, pct)

    def table(self, headers, rows, fg=None, header_fg=None, border_fg=None):
        widths = [len(str(h)) for h in headers]
        for row in rows:
            for i, cell in enumerate(row):
                if i < len(widths):
                    widths[i] = max(widths[i], len(str(cell)))

        bfg = ""
        if border_fg:
            if isinstance(border_fg, Color):
                bfg = border_fg.fg()
            elif isinstance(border_fg, (tuple, list)):
                bfg = ansi_fg(border_fg[0], border_fg[1], border_fg[2])

        hfg = ""
        if header_fg:
            if isinstance(header_fg, Color):
                hfg = header_fg.fg()
            elif isinstance(header_fg, (tuple, list)):
                hfg = ansi_fg(header_fg[0], header_fg[1], header_fg[2])

        tfg = ""
        if fg:
            if isinstance(fg, Color):
                tfg = fg.fg()
            elif isinstance(fg, (tuple, list)):
                tfg = ansi_fg(fg[0], fg[1], fg[2])

        sep = bfg + "+" + "+".join("-" * (w + 2) for w in widths) + "+" + ansi_reset()
        lines = [sep]

        hdr = bfg + "|" + ansi_reset()
        for i, h in enumerate(headers):
            hdr += " " + hfg + str(h).ljust(widths[i]) + ansi_reset() + " " + bfg + "|" + ansi_reset()
        lines.append(hdr)
        lines.append(sep)

        for row in rows:
            line = bfg + "|" + ansi_reset()
            for i, cell in enumerate(row):
                w = widths[i] if i < len(widths) else len(str(cell))
                line += " " + tfg + str(cell).ljust(w) + ansi_reset() + " " + bfg + "|" + ansi_reset()
            lines.append(line)
        lines.append(sep)

        return "\n".join(lines)

    def __repr__(self):
        return "Spectrix(platform={}, truecolor={})".format(PLATFORM, TRUECOLOR)


class _Builder:

    __slots__ = ("_sx", "_fg", "_bg", "_attrs")

    def __init__(self, sx, fg=None, bg=None, attrs=None):
        self._sx = sx
        self._fg = fg
        self._bg = bg
        self._attrs = attrs or []

    def bg(self, r_or_val, g=None, b=None):
        if isinstance(r_or_val, Color):
            bgc = r_or_val
        elif isinstance(r_or_val, str):
            bgc = Color.from_hex(r_or_val)
        elif isinstance(r_or_val, (tuple, list)):
            bgc = Color(r_or_val[0], r_or_val[1], r_or_val[2])
        elif g is not None and b is not None:
            bgc = Color(r_or_val, g, b)
        else:
            bgc = Color(r_or_val, r_or_val, r_or_val)
        return _Builder(self._sx, fg=self._fg, bg=bgc, attrs=list(self._attrs))

    def bold(self):
        return _Builder(self._sx, fg=self._fg, bg=self._bg, attrs=self._attrs + ["\033[1m"])

    def dim(self):
        return _Builder(self._sx, fg=self._fg, bg=self._bg, attrs=self._attrs + ["\033[2m"])

    def italic(self):
        return _Builder(self._sx, fg=self._fg, bg=self._bg, attrs=self._attrs + ["\033[3m"])

    def underline(self):
        return _Builder(self._sx, fg=self._fg, bg=self._bg, attrs=self._attrs + ["\033[4m"])

    def strike(self):
        return _Builder(self._sx, fg=self._fg, bg=self._bg, attrs=self._attrs + ["\033[9m"])

    def blink(self):
        return _Builder(self._sx, fg=self._fg, bg=self._bg, attrs=self._attrs + ["\033[5m"])

    def reverse(self):
        return _Builder(self._sx, fg=self._fg, bg=self._bg, attrs=self._attrs + ["\033[7m"])

    def overline(self):
        return _Builder(self._sx, fg=self._fg, bg=self._bg, attrs=self._attrs + ["\033[53m"])

    def text(self, content):
        parts = []
        for attr in self._attrs:
            parts.append(attr)
        if self._fg:
            parts.append(self._fg.fg())
        if self._bg:
            parts.append(self._bg.bg())
        parts.append(str(content))
        parts.append(ansi_reset())
        return "".join(parts)

    def __call__(self, content):
        return self.text(content)

    def __repr__(self):
        return "_Builder(fg={}, bg={})".format(self._fg, self._bg)


class _GradientBuilder:

    __slots__ = ("_sx", "_gradient", "_mode")

    def __init__(self, sx, grad, mode="fg"):
        self._sx = sx
        self._gradient = grad
        self._mode = mode

    def bg_mode(self):
        return _GradientBuilder(self._sx, self._gradient, mode="bg")

    def text(self, content):
        return self._gradient.apply(str(content), mode=self._mode)

    def __call__(self, content):
        return self.text(content)

    def __repr__(self):
        return "_GradientBuilder({})".format(self._gradient)


def _box_char(name):
    chars = {
        "tl": "\u250c",
        "tr": "\u2510",
        "bl": "\u2514",
        "br": "\u2518",
        "h": "\u2500",
        "v": "\u2502",
    }
    return chars.get(name, " ")
