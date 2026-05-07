from spectrix import (
    Spectrix, Color, Gradient, rgb, hexc, gradient,
    rainbow, fire, ocean, sunset, neon, panel, banner,
    define, color, style, progress, table,
    ansi_reset
)

sx = Spectrix()

print()
print(rainbow()("  SPECTRIX v1.0.0  "))
print(rgb(100, 100, 100)("  high performance terminal RGB color engine"))
print(rgb(60, 60, 60)("  developed by MERO | TG@QP4RM"))
print()

print(rgb(255, 0, 0)("  RED"))
print(rgb(0, 255, 0)("  GREEN"))
print(rgb(0, 0, 255)("  BLUE"))
print(rgb(255, 255, 0)("  YELLOW"))
print(rgb(255, 0, 255)("  MAGENTA"))
print(rgb(0, 255, 255)("  CYAN"))
print()

print(hexc("#ff6b35")("  hex #ff6b35"))
print(hexc("#00d4aa")("  hex #00d4aa"))
print(hexc("#7b2ff7")("  hex #7b2ff7"))
print(hexc("#ff1493")("  hex #ff1493"))
print()

print(rgb(255, 255, 255).bold()("  BOLD TEXT"))
print(rgb(200, 200, 200).italic()("  ITALIC TEXT"))
print(rgb(180, 180, 180).underline()("  UNDERLINE TEXT"))
print(rgb(160, 160, 160).strike()("  STRIKETHROUGH"))
print(rgb(255, 200, 0).bold().underline()("  BOLD + UNDERLINE"))
print()

print(rgb(255, 255, 255).bg(50, 0, 80)("  white on purple  "))
print(rgb(0, 0, 0).bg(255, 200, 0)("  black on gold  "))
print(rgb(255, 255, 255).bg(0, 100, 0)("  white on green  "))
print()

print(rainbow()("  the quick brown fox jumps over the lazy dog  "))
print(fire()("  fire gradient across terminal text  "))
print(ocean()("  deep ocean waves of blue and cyan  "))
print(sunset()("  sunset gradient from dark to gold  "))
print(neon()("  neon lights in the terminal  "))
print(sx.forest()("  forest shades of green  "))
print(sx.ice()("  ice cold blue gradient  "))
print(sx.lava()("  volcanic lava flow  "))
print(sx.aurora()("  aurora borealis effect  "))
print()

g = gradient(
    Color(255, 0, 128),
    Color(0, 200, 255),
    Color(128, 255, 0),
)
print(g("  custom multi-color gradient text  "))
print()

define("electric", 0, 200, 255)
define("toxic", 57, 255, 20)
define("plasma", 180, 0, 255)
print(color("electric")("  custom color: electric  "))
print(color("toxic")("  custom color: toxic  "))
print(color("plasma")("  custom color: plasma  "))
print()

print(panel(
    "SPECTRIX ENGINE",
    fg=(255, 200, 0),
    bg=(20, 0, 40),
    border_fg=(100, 0, 200),
    width=50
))
print()

print(banner(
    "  SPECTRIX  ",
    fg=(255, 255, 255),
    bg=(100, 0, 200),
    width=50,
    align="center"
))
print()

for i in range(0, 101, 20):
    bar = progress(i, 100, width=30, fill_fg=(0, 200, 100), empty_fg=(60, 60, 60))
    print("  " + bar)
print()

print(table(
    ["feature", "status", "platform"],
    [
        ["truecolor RGB", "active", "all"],
        ["256 colors", "active", "all"],
        ["gradients", "active", "all"],
        ["animations", "active", "all"],
        ["custom colors", "active", "all"],
        ["C++ engine", "optional", "compiled"],
    ],
    fg=(200, 200, 200),
    header_fg=(0, 200, 255),
    border_fg=(80, 80, 80),
))
print()

s = style().fg(255, 100, 50).bold().italic()
print(s("  styled with chainable API  "))
print()

c1 = Color(255, 0, 0)
c2 = Color(0, 0, 255)
mixed = c1.blend_with(c2, 0.5)
print(rgb(mixed.r, mixed.g, mixed.b)("  blended: red + blue = {}  ".format(mixed.hex)))

shifted = c1.shift(120)
print(rgb(shifted.r, shifted.g, shifted.b)("  hue shifted +120deg from red = {}  ".format(shifted.hex)))
print()

cols = 16
block = "\u2588\u2588"
for row in range(16):
    line = "  "
    for col in range(cols):
        r = int(255 * row / 15)
        g = int(255 * col / (cols - 1))
        b = int(255 * (15 - row) / 15)
        line += "\033[38;2;{};{};{}m{}".format(r, g, b, block)
    line += ansi_reset()
    print(line)
print()
print(rgb(80, 80, 80)("  spectrix v1.0.0 | MERO:TG@QP4RM"))
print()
