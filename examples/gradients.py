from spectrix import Spectrix, Gradient, Color

sx = Spectrix()

print()
print(sx.rainbow()("  GRADIENT PRESETS  "))
print()

presets = [
    ("rainbow", Gradient.rainbow()),
    ("fire", Gradient.fire()),
    ("ocean", Gradient.ocean()),
    ("sunset", Gradient.sunset()),
    ("neon", Gradient.neon()),
    ("forest", Gradient.forest()),
    ("ice", Gradient.ice()),
    ("lava", Gradient.lava()),
    ("aurora", Gradient.aurora()),
]

for name, grad in presets:
    label = "  {:10s} ".format(name)
    bar = ""
    colors = grad.resolve(60)
    for c in colors:
        bar += c.fg() + "\u2588"
    bar += "\033[0m"
    print(label + bar)

print()
print(sx.rainbow()("  CUSTOM GRADIENTS  "))
print()

custom = Gradient(
    Color(255, 0, 0),
    Color(255, 165, 0),
    Color(255, 255, 0),
    Color(0, 255, 0),
    Color(0, 127, 255),
    Color(139, 0, 255),
)
colors = custom.resolve(70)
line = "  "
for c in colors:
    line += c.fg() + "\u2588"
line += "\033[0m"
print(line)

pastel = Gradient(
    Color(255, 179, 186),
    Color(255, 223, 186),
    Color(255, 255, 186),
    Color(186, 255, 201),
    Color(186, 225, 255),
)
colors = pastel.resolve(70)
line = "  "
for c in colors:
    line += c.fg() + "\u2588"
line += "\033[0m"
print(line)

mono = Gradient(Color(30, 30, 30), Color(220, 220, 220))
colors = mono.resolve(70)
line = "  "
for c in colors:
    line += c.fg() + "\u2588"
line += "\033[0m"
print(line)

print()
print(sx.rainbow()("  GRADIENT TEXT  "))
print()

for name, grad in presets:
    print("  " + grad.apply("{:10s} the quick brown fox jumps over the lazy dog".format(name)))

print()
