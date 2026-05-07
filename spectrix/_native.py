import math

_USE_NATIVE = False
_native = None

try:
    from spectrix import _spectrix_native as _native
    _USE_NATIVE = True
except ImportError:
    _USE_NATIVE = False


def _clamp(v, lo=0, hi=255):
    if v < lo:
        return lo
    if v > hi:
        return hi
    return int(v)


def hex_to_rgb(hexval):
    if _USE_NATIVE:
        return _native.hex_to_rgb(hexval)

    h = hexval.lstrip("#")
    if len(h) == 3:
        h = h[0] * 2 + h[1] * 2 + h[2] * 2
    if len(h) != 6:
        return (0, 0, 0)
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))


def rgb_to_hex(r, g, b):
    if _USE_NATIVE:
        return _native.rgb_to_hex(r, g, b)
    return "#{:02x}{:02x}{:02x}".format(_clamp(r), _clamp(g), _clamp(b))


def _hue_conv(p, q, t):
    if t < 0.0:
        t += 1.0
    if t > 1.0:
        t -= 1.0
    if t < 1.0 / 6.0:
        return p + (q - p) * 6.0 * t
    if t < 0.5:
        return q
    if t < 2.0 / 3.0:
        return p + (q - p) * (2.0 / 3.0 - t) * 6.0
    return p


def rgb_to_hsl(r, g, b):
    if _USE_NATIVE:
        return _native.rgb_to_hsl(r, g, b)

    rd = r / 255.0
    gd = g / 255.0
    bd = b / 255.0

    mx = max(rd, gd, bd)
    mn = min(rd, gd, bd)
    h = s = 0.0
    l = (mx + mn) / 2.0

    if mx != mn:
        d = mx - mn
        s = d / (2.0 - mx - mn) if l > 0.5 else d / (mx + mn)
        if mx == rd:
            h = (gd - bd) / d + (6.0 if gd < bd else 0.0)
        elif mx == gd:
            h = (bd - rd) / d + 2.0
        else:
            h = (rd - gd) / d + 4.0
        h /= 6.0

    return (h * 360.0, s, l)


def hsl_to_rgb(h, s, l):
    if _USE_NATIVE:
        return _native.hsl_to_rgb(h, s, l)

    h = h / 360.0
    if s == 0.0:
        v = _clamp(int(l * 255.0))
        return (v, v, v)

    q = l * (1.0 + s) if l < 0.5 else l + s - l * s
    p = 2.0 * l - q

    rd = _hue_conv(p, q, h + 1.0 / 3.0)
    gd = _hue_conv(p, q, h)
    bd = _hue_conv(p, q, h - 1.0 / 3.0)

    return (_clamp(int(rd * 255.0)), _clamp(int(gd * 255.0)), _clamp(int(bd * 255.0)))


def rgb_to_hsv(r, g, b):
    if _USE_NATIVE:
        return _native.rgb_to_hsv(r, g, b)

    rd = r / 255.0
    gd = g / 255.0
    bd = b / 255.0

    mx = max(rd, gd, bd)
    mn = min(rd, gd, bd)
    d = mx - mn

    h = s = 0.0
    v = mx

    if mx != 0.0:
        s = d / mx

    if mx != mn:
        if mx == rd:
            h = (gd - bd) / d + (6.0 if gd < bd else 0.0)
        elif mx == gd:
            h = (bd - rd) / d + 2.0
        else:
            h = (rd - gd) / d + 4.0
        h /= 6.0

    return (h * 360.0, s, v)


def hsv_to_rgb(h, s, v):
    if _USE_NATIVE:
        return _native.hsv_to_rgb(h, s, v)

    h = h / 360.0
    i = int(h * 6.0)
    f = h * 6.0 - i
    p = v * (1.0 - s)
    q = v * (1.0 - f * s)
    t = v * (1.0 - (1.0 - f) * s)

    i = i % 6
    if i == 0:
        rd, gd, bd = v, t, p
    elif i == 1:
        rd, gd, bd = q, v, p
    elif i == 2:
        rd, gd, bd = p, v, t
    elif i == 3:
        rd, gd, bd = p, q, v
    elif i == 4:
        rd, gd, bd = t, p, v
    else:
        rd, gd, bd = v, p, q

    return (_clamp(int(rd * 255.0)), _clamp(int(gd * 255.0)), _clamp(int(bd * 255.0)))


def interpolate(r1, g1, b1, r2, g2, b2, factor):
    if _USE_NATIVE:
        return _native.interpolate(r1, g1, b1, r2, g2, b2, factor)

    if factor <= 0.0:
        return (r1, g1, b1)
    if factor >= 1.0:
        return (r2, g2, b2)

    return (
        _clamp(int(r1 + (r2 - r1) * factor)),
        _clamp(int(g1 + (g2 - g1) * factor)),
        _clamp(int(b1 + (b2 - b1) * factor))
    )


def gradient(r1, g1, b1, r2, g2, b2, steps):
    if _USE_NATIVE:
        return _native.gradient(r1, g1, b1, r2, g2, b2, steps)

    result = []
    if steps < 2:
        result.append((r1, g1, b1))
        return result

    for i in range(steps):
        factor = i / (steps - 1)
        result.append(interpolate(r1, g1, b1, r2, g2, b2, factor))

    return result


def ansi_fg(r, g, b):
    if _USE_NATIVE:
        return _native.ansi_fg(r, g, b)
    return "\033[38;2;{};{};{}m".format(r, g, b)


def ansi_bg(r, g, b):
    if _USE_NATIVE:
        return _native.ansi_bg(r, g, b)
    return "\033[48;2;{};{};{}m".format(r, g, b)


def ansi_reset():
    return "\033[0m"


def luminance(r, g, b):
    if _USE_NATIVE:
        return _native.luminance(r, g, b)

    rd = r / 255.0
    gd = g / 255.0
    bd = b / 255.0
    rd = rd / 12.92 if rd <= 0.03928 else ((rd + 0.055) / 1.055) ** 2.4
    gd = gd / 12.92 if gd <= 0.03928 else ((gd + 0.055) / 1.055) ** 2.4
    bd = bd / 12.92 if bd <= 0.03928 else ((bd + 0.055) / 1.055) ** 2.4
    return 0.2126 * rd + 0.7152 * gd + 0.0722 * bd


def blend(r1, g1, b1, r2, g2, b2, ratio):
    if _USE_NATIVE:
        return _native.blend(r1, g1, b1, r2, g2, b2, ratio)
    return interpolate(r1, g1, b1, r2, g2, b2, ratio)


def shift_hue(r, g, b, degrees):
    if _USE_NATIVE:
        return _native.shift_hue(r, g, b, degrees)

    h, s, l = rgb_to_hsl(r, g, b)
    h = (h + degrees) % 360.0
    if h < 0.0:
        h += 360.0
    return hsl_to_rgb(h, s, l)
