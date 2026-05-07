from spectrix.rgb import Color


_BUILTIN = {
    "red": (255, 0, 0),
    "green": (0, 255, 0),
    "blue": (0, 0, 255),
    "white": (255, 255, 255),
    "black": (0, 0, 0),
    "yellow": (255, 255, 0),
    "cyan": (0, 255, 255),
    "magenta": (255, 0, 255),
    "orange": (255, 165, 0),
    "pink": (255, 192, 203),
    "purple": (128, 0, 128),
    "lime": (0, 255, 0),
    "teal": (0, 128, 128),
    "navy": (0, 0, 128),
    "maroon": (128, 0, 0),
    "olive": (128, 128, 0),
    "coral": (255, 127, 80),
    "salmon": (250, 128, 114),
    "gold": (255, 215, 0),
    "silver": (192, 192, 192),
    "gray": (128, 128, 128),
    "grey": (128, 128, 128),
    "crimson": (220, 20, 60),
    "turquoise": (64, 224, 208),
    "indigo": (75, 0, 130),
    "violet": (238, 130, 238),
    "khaki": (240, 230, 140),
    "ivory": (255, 255, 240),
    "beige": (245, 245, 220),
    "mint": (152, 255, 152),
    "lavender": (230, 230, 250),
    "peach": (255, 218, 185),
    "rose": (255, 0, 127),
    "ruby": (224, 17, 95),
    "emerald": (80, 200, 120),
    "sapphire": (15, 82, 186),
    "amber": (255, 191, 0),
    "jade": (0, 168, 107),
    "scarlet": (255, 36, 0),
    "azure": (0, 127, 255),
    "bronze": (205, 127, 50),
    "copper": (184, 115, 51),
    "plum": (142, 69, 133),
    "sand": (194, 178, 128),
    "cream": (255, 253, 208),
    "charcoal": (54, 69, 79),
    "midnight": (25, 25, 112),
    "forest": (34, 139, 34),
    "sky": (135, 206, 235),
    "ocean": (0, 105, 148),
    "lemon": (255, 247, 0),
    "tangerine": (255, 159, 0),
    "cherry": (222, 49, 99),
    "chocolate": (123, 63, 0),
    "coffee": (111, 78, 55),
    "wine": (114, 47, 55),
    "steel": (113, 121, 126),
    "slate": (112, 128, 144),
    "ash": (178, 190, 181),
    "snow": (255, 250, 250),
    "flame": (226, 88, 34),
    "rust": (183, 65, 14),
    "moss": (138, 154, 91),
    "fern": (79, 121, 66),
    "pine": (1, 121, 111),
    "aqua": (0, 255, 255),
    "cobalt": (0, 71, 171),
    "electric_blue": (125, 249, 255),
    "hot_pink": (255, 105, 180),
    "neon_green": (57, 255, 20),
    "neon_pink": (255, 16, 240),
    "neon_orange": (255, 95, 31),
    "neon_yellow": (207, 255, 4),
    "neon_blue": (77, 77, 255),
    "neon_purple": (187, 0, 255),
    "neon_red": (255, 49, 49),
    "neon_cyan": (0, 255, 239),
    "pastel_pink": (255, 209, 220),
    "pastel_blue": (174, 198, 207),
    "pastel_green": (119, 221, 119),
    "pastel_yellow": (253, 253, 150),
    "pastel_purple": (179, 158, 181),
    "pastel_orange": (255, 179, 71),
    "blood": (102, 0, 0),
    "ice_blue": (153, 204, 255),
    "toxic_green": (97, 222, 42),
    "sunset_orange": (253, 94, 83),
    "deep_purple": (54, 1, 63),
    "royal_blue": (65, 105, 225),
    "bright_red": (255, 0, 0),
    "bright_green": (0, 255, 0),
    "bright_blue": (0, 0, 255),
    "bright_yellow": (255, 255, 0),
    "bright_magenta": (255, 0, 255),
    "bright_cyan": (0, 255, 255),
    "bright_white": (255, 255, 255),
    "dark_red": (139, 0, 0),
    "dark_green": (0, 100, 0),
    "dark_blue": (0, 0, 139),
    "dark_yellow": (204, 204, 0),
    "dark_magenta": (139, 0, 139),
    "dark_cyan": (0, 139, 139),
    "dark_gray": (64, 64, 64),
    "dark_grey": (64, 64, 64),
    "light_red": (255, 102, 102),
    "light_green": (144, 238, 144),
    "light_blue": (173, 216, 230),
    "light_yellow": (255, 255, 224),
    "light_magenta": (255, 119, 255),
    "light_cyan": (224, 255, 255),
    "light_gray": (211, 211, 211),
    "light_grey": (211, 211, 211),
}


class Palette:

    __slots__ = ("_custom",)

    def __init__(self):
        self._custom = {}

    def define(self, name, r_or_color, g=None, b=None):
        if isinstance(r_or_color, Color):
            self._custom[name.lower()] = r_or_color
        elif isinstance(r_or_color, str):
            self._custom[name.lower()] = Color.from_hex(r_or_color)
        elif isinstance(r_or_color, (tuple, list)):
            self._custom[name.lower()] = Color(r_or_color[0], r_or_color[1], r_or_color[2])
        elif g is not None and b is not None:
            self._custom[name.lower()] = Color(r_or_color, g, b)
        else:
            self._custom[name.lower()] = Color(r_or_color, r_or_color, r_or_color)

    def get(self, name):
        key = name.lower()
        if key in self._custom:
            return self._custom[key]
        if key in _BUILTIN:
            r, g, b = _BUILTIN[key]
            return Color(r, g, b)
        return None

    def remove(self, name):
        key = name.lower()
        if key in self._custom:
            del self._custom[key]
            return True
        return False

    def exists(self, name):
        key = name.lower()
        return key in self._custom or key in _BUILTIN

    def list_builtin(self):
        return sorted(_BUILTIN.keys())

    def list_custom(self):
        return sorted(self._custom.keys())

    def list_all(self):
        merged = dict(_BUILTIN)
        for k, v in self._custom.items():
            merged[k] = (v.r, v.g, v.b)
        return sorted(merged.keys())

    def clear_custom(self):
        self._custom.clear()

    def export_custom(self):
        out = {}
        for k, v in self._custom.items():
            out[k] = v.rgb
        return out

    def import_colors(self, mapping):
        for k, v in mapping.items():
            if isinstance(v, (tuple, list)) and len(v) == 3:
                self._custom[k.lower()] = Color(v[0], v[1], v[2])
            elif isinstance(v, str):
                self._custom[k.lower()] = Color.from_hex(v)

    def __contains__(self, name):
        return self.exists(name)

    def __getitem__(self, name):
        c = self.get(name)
        if c is None:
            raise KeyError(name)
        return c

    def __repr__(self):
        return "Palette(builtin={}, custom={})".format(len(_BUILTIN), len(self._custom))
