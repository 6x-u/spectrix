from spectrix.rgb import Color
from spectrix.gradient import Gradient
from spectrix.styles import Style
from spectrix.palette import Palette
from spectrix.core import Spectrix
from spectrix.platform import (
    PLATFORM, TRUECOLOR, COLOR256, ANSI,
    get_terminal_width, enable_windows_ansi
)
from spectrix._native import (
    hex_to_rgb, rgb_to_hex, rgb_to_hsl, hsl_to_rgb,
    rgb_to_hsv, hsv_to_rgb, ansi_fg, ansi_bg, ansi_reset
)

__version__ = "1.0.0"
__author__ = "MERO"
__license__ = "MIT"

sx = Spectrix()

rgb = sx.rgb
hexc = sx.hex
gradient = sx.gradient
rainbow = sx.rainbow
fire = sx.fire
ocean = sx.ocean
sunset = sx.sunset
neon = sx.neon
forest = sx.forest
ice = sx.ice
lava = sx.lava
aurora = sx.aurora
panel = sx.panel
banner = sx.banner
animate = sx.animate
typewriter = sx.typewriter
progress = sx.progress
table = sx.table
define = sx.define
color = sx.color
style = sx.style

__all__ = [
    "Spectrix",
    "Color",
    "Gradient",
    "Style",
    "Palette",
    "sx",
    "rgb",
    "hexc",
    "gradient",
    "rainbow",
    "fire",
    "ocean",
    "sunset",
    "neon",
    "forest",
    "ice",
    "lava",
    "aurora",
    "panel",
    "banner",
    "animate",
    "typewriter",
    "progress",
    "table",
    "define",
    "color",
    "style",
    "hex_to_rgb",
    "rgb_to_hex",
    "rgb_to_hsl",
    "hsl_to_rgb",
    "rgb_to_hsv",
    "hsv_to_rgb",
    "ansi_fg",
    "ansi_bg",
    "ansi_reset",
    "PLATFORM",
    "TRUECOLOR",
    "COLOR256",
    "ANSI",
    "get_terminal_width",
    "enable_windows_ansi",
    "__version__",
    "__author__",
    "__license__",
]
