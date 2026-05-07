from spectrix._native import (
    hex_to_rgb, rgb_to_hex, rgb_to_hsl, hsl_to_rgb,
    rgb_to_hsv, hsv_to_rgb, interpolate, luminance,
    blend, shift_hue, ansi_fg, ansi_bg, ansi_reset,
    _clamp
)


class Color:

    __slots__ = ("_r", "_g", "_b")

    def __init__(self, r=0, g=0, b=0):
        self._r = _clamp(int(r))
        self._g = _clamp(int(g))
        self._b = _clamp(int(b))

    @classmethod
    def from_hex(cls, hexval):
        r, g, b = hex_to_rgb(hexval)
        return cls(r, g, b)

    @classmethod
    def from_hsl(cls, h, s, l):
        r, g, b = hsl_to_rgb(h, s, l)
        return cls(r, g, b)

    @classmethod
    def from_hsv(cls, h, s, v):
        r, g, b = hsv_to_rgb(h, s, v)
        return cls(r, g, b)

    @classmethod
    def from_tuple(cls, tup):
        return cls(tup[0], tup[1], tup[2])

    @property
    def r(self):
        return self._r

    @property
    def g(self):
        return self._g

    @property
    def b(self):
        return self._b

    @property
    def hex(self):
        return rgb_to_hex(self._r, self._g, self._b)

    @property
    def hsl(self):
        return rgb_to_hsl(self._r, self._g, self._b)

    @property
    def hsv(self):
        return rgb_to_hsv(self._r, self._g, self._b)

    @property
    def rgb(self):
        return (self._r, self._g, self._b)

    @property
    def lum(self):
        return luminance(self._r, self._g, self._b)

    def blend_with(self, other, ratio=0.5):
        r, g, b = blend(
            self._r, self._g, self._b,
            other._r, other._g, other._b,
            ratio
        )
        return Color(r, g, b)

    def shift(self, degrees):
        r, g, b = shift_hue(self._r, self._g, self._b, degrees)
        return Color(r, g, b)

    def lighten(self, amount=0.1):
        h, s, l = self.hsl
        l = min(1.0, l + amount)
        return Color.from_hsl(h, s, l)

    def darken(self, amount=0.1):
        h, s, l = self.hsl
        l = max(0.0, l - amount)
        return Color.from_hsl(h, s, l)

    def saturate(self, amount=0.1):
        h, s, l = self.hsl
        s = min(1.0, s + amount)
        return Color.from_hsl(h, s, l)

    def desaturate(self, amount=0.1):
        h, s, l = self.hsl
        s = max(0.0, s - amount)
        return Color.from_hsl(h, s, l)

    def invert(self):
        return Color(255 - self._r, 255 - self._g, 255 - self._b)

    def complement(self):
        return self.shift(180.0)

    def triadic(self):
        return (self.shift(120.0), self.shift(240.0))

    def analogous(self, angle=30.0):
        return (self.shift(-angle), self.shift(angle))

    def fg(self):
        return ansi_fg(self._r, self._g, self._b)

    def bg(self):
        return ansi_bg(self._r, self._g, self._b)

    def interpolate_to(self, other, factor):
        r, g, b = interpolate(
            self._r, self._g, self._b,
            other._r, other._g, other._b,
            factor
        )
        return Color(r, g, b)

    def distance(self, other):
        dr = self._r - other._r
        dg = self._g - other._g
        db = self._b - other._b
        return (dr * dr + dg * dg + db * db) ** 0.5

    def __repr__(self):
        return "Color({}, {}, {})".format(self._r, self._g, self._b)

    def __str__(self):
        return self.hex

    def __eq__(self, other):
        if not isinstance(other, Color):
            return False
        return self._r == other._r and self._g == other._g and self._b == other._b

    def __hash__(self):
        return hash((self._r, self._g, self._b))

    def __iter__(self):
        yield self._r
        yield self._g
        yield self._b
