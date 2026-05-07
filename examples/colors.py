from spectrix import Spectrix, Color, ansi_fg, ansi_reset

sx = Spectrix()

print()
print(sx.rainbow()("  ALL BUILTIN COLORS  "))
print()

names = sx.palette.list_builtin()

per_row = 4
rows = [names[i:i + per_row] for i in range(0, len(names), per_row)]

for row in rows:
    line = ""
    for name in row:
        c = sx.palette.get(name)
        colored_block = "\033[38;2;{};{};{}m\u2588\u2588\033[0m".format(c.r, c.g, c.b)
        entry = " {} {:20s}".format(colored_block, name)
        line += entry
    print(line)

print()
print(sx.rgb(80, 80, 80)("  total: {} builtin colors".format(len(names))))
print()

print(sx.rainbow()("  RGB COLOR CUBE  "))
print()

block = "\u2588"
for r_step in range(0, 256, 51):
    for g_step in range(0, 256, 51):
        line = "  "
        for b_step in range(0, 256, 51):
            line += ansi_fg(r_step, g_step, b_step) + block * 2
        line += ansi_reset()
        print(line)
    if r_step < 255:
        print()

print()
