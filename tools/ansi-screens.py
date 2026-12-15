#!/usr/bin/env python3
"""Write the CI Arcade UI screens as 80-column CP437 .ans files.

Usage: tools/ansi-screens.py <out-dir>
Render with ansilove (see the justfile `ansi` recipe).
"""
import sys
from pathlib import Path

W = 80
BLK, BLU, GRN, CYN, RED, MAG, BRN, LGRY = range(8)
DGRY, LBLU, LGRN, LCYN, LRED, LMAG, YEL, WHT = range(8, 16)
ANSI = [0, 4, 2, 6, 1, 5, 3, 7]  # CGA color order to SGR order

# 4x5 bitmaps; "#" is a lit pixel.
FONT = {
    "A": [".##.", "#..#", "####", "#..#", "#..#"],
    "B": ["###.", "#..#", "###.", "#..#", "###."],
    "C": [".###", "#...", "#...", "#...", ".###"],
    "D": ["###.", "#..#", "#..#", "#..#", "###."],
    "E": ["####", "#...", "###.", "#...", "####"],
    "I": ["###", ".#.", ".#.", ".#.", "###"],
    "L": ["#...", "#...", "#...", "#...", "####"],
    "O": [".##.", "#..#", "#..#", "#..#", ".##."],
    "Q": [".##.", "#..#", "#..#", "#.#.", ".#.#"],
    "R": ["###.", "#..#", "###.", "#.#.", "#..#"],
    "S": [".###", "#...", ".##.", "...#", "###."],
    "U": ["#..#", "#..#", "#..#", "#..#", ".##."],
    " ": ["..", "..", "..", "..", ".."],
}


class Screen:
    def __init__(self, rows):
        self.rows = rows
        self.cells = [[(" ", LGRY, BLK) for _ in range(W)] for _ in range(rows)]

    def put(self, x, y, text, fg=LGRY, bg=BLK):
        for i, ch in enumerate(text):
            if 0 <= x + i < W and 0 <= y < self.rows:
                self.cells[y][x + i] = (ch, fg, bg)

    def center(self, y, text, fg=LGRY, bg=BLK):
        self.put((W - len(text)) // 2, y, text, fg, bg)

    def fill(self, x, y, w, h, fg=LGRY, bg=BLK, ch=" "):
        for r in range(h):
            self.put(x, y + r, ch * w, fg, bg)

    def box(self, x, y, w, h, fg, title=None, double=True, bg=BLK):
        tl, tr, bl, br, hz, vt = "╔╗╚╝═║" if double else "┌┐└┘─│"
        self.put(x, y, tl + hz * (w - 2) + tr, fg, bg)
        for r in range(1, h - 1):
            self.put(x, y + r, vt, fg, bg)
            self.put(x + 1, y + r, " " * (w - 2), fg, bg)
            self.put(x + w - 1, y + r, vt, fg, bg)
        self.put(x, y + h - 1, bl + hz * (w - 2) + br, fg, bg)
        if title:
            self.put(x + 2, y, f"{'╡' if double else '┤'} {title} {'╞' if double else '├'}", fg, bg)

    def button(self, x, y, label, fg=YEL, bg=RED, hot=WHT):
        # Hotkey letter highlighted, BBS menu style: [N]UDGE
        self.put(x, y, "▐", bg, BLK)
        self.put(x + 1, y, f" {label} ", fg, bg)
        self.put(x + 2, y, label[0], hot, bg)
        self.put(x + len(label) + 3, y, "▌", bg, BLK)
        self.put(x + 1, y + 1, "▀" * (len(label) + 3), DGRY, BLK)
        return len(label) + 4

    def banner(self, y, text, colors, sx=1, sy=1):
        """Big lettering from FONT in half blocks; colors is one fg per text row."""
        px_rows = 5 * sy
        bitmap = [[] for _ in range(px_rows)]
        for g in (FONT[c] for c in text):
            for r in range(px_rows):
                bitmap[r].extend(px == "#" for px in g[r // sy] for _ in range(sx))
                bitmap[r].append(False)
        width = len(bitmap[0]) - 1
        x0 = (W - width) // 2
        text_rows = (px_rows + 1) // 2
        blank = [False] * (width + 1)
        for tr in range(text_rows):
            top = bitmap[tr * 2]
            bot = bitmap[tr * 2 + 1] if tr * 2 + 1 < px_rows else blank
            for i in range(width):
                ch = {(1, 1): "█", (1, 0): "▀", (0, 1): "▄"}.get((top[i], bot[i]), " ")
                self.put(x0 + i, y + tr, ch, colors[min(tr, len(colors) - 1)])
        return text_rows

    def status(self, y, left, right):
        self.fill(0, y, W, 1, YEL, BLU)
        self.put(1, y, left, YEL, BLU)
        self.put(W - len(right) - 1, y, right, LCYN, BLU)

    def ans(self):
        out = ["\x1b[0m\x1b[2J"]
        cur = None
        for row in self.cells:
            for ch, fg, bg in row:
                if (fg, bg) != cur:
                    bold = ";1" if fg > 7 else ""
                    out.append(f"\x1b[0{bold};{30 + ANSI[fg % 8]};{40 + ANSI[bg]}m")
                    cur = (fg, bg)
                out.append(ch)
        out.append("\x1b[0m")
        # CP437 draws arrows at control-code points the codec will not map.
        return "".join(out).replace("↓", "\x19").encode("cp437")


def home():
    s = Screen(25)
    s.status(0, "THE CI ARCADE BBS", "node 1 // 2400 baud")
    s.center(2, "THE", YEL)
    h = s.banner(3, "CI ARCADE", [YEL, YEL, BRN, BRN, BRN], sx=2, sy=2)
    s.center(3 + h + 1, "─── insert token to build ───", DGRY)
    s.box(20, 11, 40, 5, BRN)
    s.center(13, "You have an active token.", YEL)
    s.button(32, 17, "GET TOKEN")
    s.center(20, "[Q]ueue   [L]eaderboards   [G]oodbye", LGRY)
    s.put(2, 22, "Tokens: 1   Builds today: 7   Time left: 42:17", CYN)
    s.put(2, 23, "Command > ", WHT)
    s.put(12, 23, "▄", LGRY)
    return s


def queue():
    s = Screen(25)
    s.status(0, "THE CI ARCADE BBS // QUEUE", "node 1 // 2400 baud")
    h = s.banner(2, "QUEUE", [YEL, YEL, BRN, BRN, BRN], sx=3, sy=2)
    y = 2 + h + 1
    s.center(y, "Your job: build #48219 · status: running", YEL)
    s.center(y + 1, "position: 3/14", YEL)
    bar_w = 42
    done = round(bar_w * 11 / 14)
    x = (W - bar_w) // 2
    s.put(x, y + 2, "█" * done, LGRN)
    s.put(x + done, y + 2, "░" * (bar_w - done), DGRY)
    by = y + 4
    widths = [len(l) + 4 for l in ("NUDGE", "BUMP", "FORCE ISSUE")]
    gap = 4
    x = (W - sum(widths) - gap * 2) // 2
    for label, w in zip(("NUDGE", "BUMP", "FORCE ISSUE"), widths):
        s.button(x, by, label)
        x += w + gap
    dy = by + 3
    s.box(16, dy, 48, 8, YEL, "FORCE ISSUE?")
    s.put(19, dy + 2, "This will terminate your running job.", YEL)
    s.put(19, dy + 3, "Work will be lost.", YEL)
    s.button(21, dy + 5, "NEVER MIND")
    s.button(40, dy + 5, "ACCEPT CHAOS", fg=WHT, bg=RED, hot=YEL)
    s.put(2, dy + 9, "Command > ", WHT)
    s.put(12, dy + 9, "▄", LGRY)
    return s


def leaderboard():
    s = Screen(25)
    s.status(0, "THE CI ARCADE BBS // LEADERBOARDS", "node 1 // 2400 baud")
    h = s.banner(2, "LEADERBOARDS", [LGRN, LGRN, GRN, GRN, GRN], sx=1, sy=2)
    s.center(2 + h + 1, "W E E K L Y   S H A M E   R E P O R T", GRN)
    y = 2 + h + 3
    s.box(2, y, 36, 10, GRN, "Least Tokens Used", double=False)
    for i, (name, n) in enumerate((("Sam", 2), ("Alex", 3), ("Priya", 3), ("Casey", 4), ("Jordan", 5))):
        s.put(5, y + 2 + i, f"{i + 1}. {name}", LGRN if i == 0 else GRN)
        s.put(5, y + 2 + i, f"{i + 1}.", WHT if i == 0 else LGRY)
        s.put(35 - len(f"{n} tokens"), y + 2 + i, f"{n} tokens", LGRN if i == 0 else GRN)
    s.box(41, y, 37, 10, GRN, "FINANCE PANEL", double=False)
    s.put(44, y + 2, "Cost avoided (MTD):", GRN)
    s.put(64, y + 2, "$1,480", LGRN)
    s.put(44, y + 4, "Parallelism debt:", GRN)
    s.put(62, y + 4, "trending ↓", LRED)
    s.put(44, y + 6, "▒" * 31, DGRY)
    s.put(44, y + 7, "budget remaining: 0%", DGRY)
    by = y + 11
    label = " INCREASE ARCADE CAPACITY (FINANCE ONLY) "
    x = (W - len(label) - 2) // 2
    s.fill(x, by, len(label) + 2, 3, YEL, RED)
    s.put(x + 1, by + 1, label, YEL, RED)
    s.put(x + 2, by + 1, "I", WHT, RED)
    s.put(x + 1, by + 3, "▀" * (len(label) + 2), DGRY)
    return s


def main():
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    for name, build in (
        ("ci-arcade-home", home),
        ("ci-arcade-queue-force-issue", queue),
        ("ci-arcade-leaderboard-finance", leaderboard),
    ):
        (out / f"{name}.ans").write_bytes(build().ans())


if __name__ == "__main__":
    main()
