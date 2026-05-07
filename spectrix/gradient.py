from spectrix.rgb import Color
from spectrix._native import gradient as _gradient, ansi_fg, ansi_bg, ansi_reset


class Gradient:

    __slots__ = ("_colors", "_steps")

    def __init__(self, *colors, steps=None):
        self._colors = []
        for c in colors:
            if isinstance(c, Color):
                self._colors.append(c)
            elif isinstance(c, (tuple, list)) and len(c) == 3:
                self._colors.append(Color(c[0], c[1], c[2]))
            elif isinstance(c, str):
                self._colors.append(Color.from_hex(c))
            else:
                self._colors.append(Color(0, 0, 0))
        self._steps = steps

    @classmethod
    def linear(cls, start, end, steps=None):
        return cls(start, end, steps=steps)

    @classmethod
    def rainbow(cls, steps=None):
        return cls(
            Color(255, 0, 0),
            Color(255, 127, 0),
            Color(255, 255, 0),
            Color(0, 255, 0),
            Color(0, 0, 255),
            Color(75, 0, 130),
            Color(148, 0, 211),
            steps=steps
        )

    @classmethod
    def fire(cls, steps=None):
        return cls(
            Color(0, 0, 0),
            Color(128, 0, 0),
            Color(255, 69, 0),
            Color(255, 165, 0),
            Color(255, 255, 0),
            Color(255, 255, 255),
            steps=steps
        )

    @classmethod
    def ocean(cls, steps=None):
        return cls(
            Color(0, 0, 30),
            Color(0, 20, 80),
            Color(0, 60, 130),
            Color(0, 120, 180),
            Color(0, 180, 220),
            Color(100, 220, 255),
            steps=steps
        )

    @classmethod
    def sunset(cls, steps=None):
        return cls(
            Color(25, 10, 40),
            Color(80, 20, 80),
            Color(160, 40, 60),
            Color(220, 80, 40),
            Color(255, 150, 50),
            Color(255, 220, 100),
            steps=steps
        )

    @classmethod
    def neon(cls, steps=None):
        return cls(
            Color(255, 0, 255),
            Color(0, 255, 255),
            Color(255, 255, 0),
            Color(0, 255, 0),
            Color(255, 0, 255),
            steps=steps
        )

    @classmethod
    def forest(cls, steps=None):
        return cls(
            Color(10, 30, 10),
            Color(20, 80, 20),
            Color(40, 140, 40),
            Color(80, 180, 50),
            Color(120, 200, 80),
            steps=steps
        )

    @classmethod
    def ice(cls, steps=None):
        return cls(
            Color(200, 230, 255),
            Color(150, 200, 255),
            Color(100, 170, 255),
            Color(60, 140, 230),
            Color(30, 100, 200),
            steps=steps
        )

    @classmethod
    def lava(cls, steps=None):
        return cls(
            Color(40, 0, 0),
            Color(120, 10, 0),
            Color(200, 30, 0),
            Color(255, 80, 0),
            Color(255, 160, 20),
            Color(255, 230, 80),
            steps=steps
        )

    @classmethod
    def aurora(cls, steps=None):
        return cls(
            Color(0, 20, 40),
            Color(0, 80, 100),
            Color(0, 180, 120),
            Color(50, 255, 100),
            Color(100, 255, 180),
            Color(200, 255, 220),
            steps=steps
        )

    @classmethod
    def custom(cls, color_list, steps=None):
        return cls(*color_list, steps=steps)

    def resolve(self, length):
        n = self._steps if self._steps else length
        if n < 1:
            n = 1

        if len(self._colors) < 2:
            return [self._colors[0] if self._colors else Color(255, 255, 255)] * n

        result = []
        segments = len(self._colors) - 1
        per_seg = max(1, n // segments)

        for seg in range(segments):
            c1 = self._colors[seg]
            c2 = self._colors[seg + 1]
            seg_len = per_seg
            if seg == segments - 1:
                seg_len = n - len(result)
            colors = _gradient(c1.r, c1.g, c1.b, c2.r, c2.g, c2.b, max(2, seg_len))
            for i, (r, g, b) in enumerate(colors):
                if seg > 0 and i == 0:
                    continue
                result.append(Color(r, g, b))
                if len(result) >= n:
                    break
            if len(result) >= n:
                break

        while len(result) < n:
            result.append(self._colors[-1])
        while len(result) > n:
            result.pop()

        return result

    def apply(self, text, mode="fg"):
        chars = list(text)
        if not chars:
            return ""

        colors = self.resolve(len(chars))
        parts = []

        for ch, col in zip(chars, colors):
            if ch in ("\n", "\r", "\t"):
                parts.append(ch)
                continue
            if mode == "bg":
                parts.append(col.bg() + ch)
            else:
                parts.append(col.fg() + ch)

        parts.append(ansi_reset())
        return "".join(parts)

    def apply_bg(self, text):
        return self.apply(text, mode="bg")

    def apply_both(self, text, bg_gradient=None):
        chars = list(text)
        if not chars:
            return ""

        fg_colors = self.resolve(len(chars))
        if bg_gradient:
            bg_colors = bg_gradient.resolve(len(chars))
        else:
            bg_colors = [None] * len(chars)

        parts = []
        for ch, fg, bg in zip(chars, fg_colors, bg_colors):
            if ch in ("\n", "\r", "\t"):
                parts.append(ch)
                continue
            seq = fg.fg()
            if bg:
                seq += bg.bg()
            parts.append(seq + ch)

        parts.append(ansi_reset())
        return "".join(parts)

    @property
    def colors(self):
        return list(self._colors)

    def reverse(self):
        return Gradient(*reversed(self._colors), steps=self._steps)

    def __repr__(self):
        return "Gradient({} colors, steps={})".format(len(self._colors), self._steps)
