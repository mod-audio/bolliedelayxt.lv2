"""Animations for the Bollie Delay XT manual. Drawn, not recorded; WebP only.

What they show follows Bollie's code (src/bollie-delay-xt.c, run()):
- normal:    each buffer gets its own input + its own repeat * Feedback (+ the other side's * Crossfeed, 0 here)
- ping pong: buffer 1 gets (in1 + in2) * 0.707 + right repeat * Crossfeed; buffer 2 gets left repeat * Crossfeed; no Feedback
- filters:   the input filters act once, before the buffer; the (FB) filters act on every read of the buffer, so repeat n
             has been through them n times. Curves: second-order high cut, Q 0.71.

usage: uv run --with pillow python make_animations.py <pingpong|filters> [still seconds out.png]
"""
import math
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

FPS = 20
W = 1200
BG, PANEL, LINE = (20, 24, 41), (12, 15, 28), (60, 67, 94)
TEXT, MUTED, DIM = (230, 233, 247), (154, 163, 199), (96, 104, 138)
ORANGE, BLUE = (224, 138, 60), (96, 160, 235)
FONT = "/System/Library/Fonts/Avenir Next.ttc"
CACHE = {}


def font(size, bold=False):
    if (size, bold) not in CACHE:
        CACHE[size, bold] = ImageFont.truetype(FONT, size, index=2 if bold else 0)
    return CACHE[size, bold]


def ease(x):
    x = min(max(x, 0.), 1.)
    return x * x * (3 - 2 * x)


def mix(a, b, k):
    return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))


def sheet(h, title, sub):
    im = Image.new("RGB", (W, h), BG)
    d = ImageDraw.Draw(im)
    d.text((40, 38), title, font=font(30, True), fill=TEXT, anchor="lm")
    d.text((40, 82), sub, font=font(22), fill=MUTED, anchor="lm")
    d.text((W - 20, h - 14), "illustration", font=font(14), fill=DIM, anchor="rm")
    return im, d


# ---- ping pong -------------------------------------------------------------------------------------------------------

BEAT, BEATS, LEAD = .75, 7, .5
SCENE = LEAD + BEAT * BEATS + 1.2
IN, FB, CF = .6, .5, .6
OFF = [(k, side, IN * FB ** (k - 1)) for k in range(1, BEATS + 1) for side in (0, 1)]
ON = [(k, 1 - k % 2, 2 * IN * .707 * CF ** (k - 1)) for k in range(1, BEATS + 1)]
YS = (190, 390)       # the two delays, and their lanes


def arrow(d, points, color, width=3):
    d.line(points, fill=color, width=width, joint="curve")
    (ax, ay), (bx, by) = points[-2:]
    dx, dy = (bx > ax) - (bx < ax), (by > ay) - (by < ay)
    d.polygon([(bx, by), (bx - 11 * dx + 7 * dy, by - 11 * dy + 7 * dx), (bx - 11 * dx - 7 * dy, by - 11 * dy - 7 * dx)], fill=color)


def along(points, k):
    lengths = [math.dist(a, b) for a, b in zip(points, points[1:])]
    left = k * sum(lengths)
    for (a, b), n in zip(zip(points, points[1:]), lengths):
        if left <= n:
            return a[0] + (b[0] - a[0]) * left / n, a[1] + (b[1] - a[1]) * left / n
        left -= n
    return points[-1]


def pingpong(t):
    on = t >= SCENE
    t = t - SCENE if on else t
    im, d = sheet(560, "Ping Pong on" if on else "Ping Pong off",
                  "One line of repeats, crossing from side to side. Crossfeed sets how long it goes on." if on else
                  "Two separate delays, one per side. Feedback sets how long each goes on.")
    beat = (t - LEAD) / BEAT
    events = ON if on else OFF
    bx0, bx1, half = 190, 370, 38
    d.text((40, 290), "INPUTS", font=font(18, True), fill=TEXT, anchor="lm")
    d.text((40, 314), "1 and 2", font=font(17), fill=MUTED, anchor="lm")
    wires_in = [[(118, 280), (150, 280), (150, YS[0]), (bx0 - 4, YS[0])]] if on else [
        [(118, 280), (150, 280), (150, YS[0]), (bx0 - 4, YS[0])], [(118, 310), (150, 310), (150, YS[1]), (bx0 - 4, YS[1])]]
    for w in wires_in:
        arrow(d, w, MUTED)
    colors = (ORANGE, BLUE)
    if on:
        loops = [[(330, YS[0] + half), (330, YS[1] - half - 4)], [(230, YS[1] - half), (230, YS[0] + half + 4)]]
        d.text((280, 280), "CROSSFEED", font=font(16, True), fill=TEXT, anchor="mm")
        d.text((280, 302), "60 %", font=font(16), fill=MUTED, anchor="mm")
        d.text((40, YS[1] + 76), "FEEDBACK is not used", font=font(17, True), fill=DIM, anchor="lm")
    else:
        loops = [[(bx1, y), (420, y), (420, y + 66), (280, y + 66), (280, y + half + 4)] for y in YS]
        for y in YS:
            d.text((350, y + 84), "FEEDBACK 50 %", font=font(16, True), fill=TEXT, anchor="mm")
    for side, loop in enumerate(loops):
        arrow(d, loop, colors[side])
    # the delays: filled as the sound waits in them
    for side, (y, label) in enumerate(zip(YS, ("LEFT DELAY", "RIGHT DELAY"))):
        d.rounded_rectangle((bx0, y - half, bx1, y + half), 10, fill=PANEL)
        k = math.floor(beat)
        waiting = 0 <= beat < BEATS and any(e[0] == k + 1 and e[1] == side for e in events)
        if waiting:
            level = next(e[2] for e in events if e[0] == k + 1 and e[1] == side)
            d.rounded_rectangle((bx0, y - half, bx0 + max(20, (bx1 - bx0) * (beat - k)), y + half), 10, fill=mix(PANEL, colors[side], .2 + .5 * level))
        d.rounded_rectangle((bx0, y - half, bx1, y + half), 10, outline=colors[side], width=3)
        d.text(((bx0 + bx1) / 2, y), label, font=font(18, True), fill=TEXT, anchor="mm")
    # dots: the input note, then every repeat on its way to the next delay
    if -.35 <= beat < 0:
        for w in wires_in:
            x, y = along(w, (beat + .35) / .35)
            d.ellipse((x - 9, y - 9, x + 9, y + 9), fill=TEXT)
    for k, side, level in events:
        if k < BEATS and 0 <= beat - k < .3:
            x, y = along(loops[side], (beat - k) / .3)
            r = 4 + 7 * level
            d.ellipse((x - r, y - r, x + r, y + r), fill=TEXT)
    # what you hear
    x0, cw = 500, 92
    for side, (y, label) in enumerate(zip(YS, ("LEFT", "RIGHT"))):
        d.rounded_rectangle((x0 - 16, y - 66, 1172, y + 90), 12, fill=PANEL)
        d.text((x0, y - 46), label, font=font(17, True), fill=colors[side], anchor="lm")
        d.line((x0, y + 70, 1160, y + 70), fill=LINE, width=2)
        for i in range(1, BEATS + 1):
            d.line((x0 + (i - .5) * cw, y + 66, x0 + (i - .5) * cw, y + 74), fill=LINE, width=2)
    for k, side, level in events:
        if beat >= k:
            h = level * 120
            x = x0 + (k - .5) * cw
            fresh = 1 - min((beat - k) / .5, 1)
            d.rounded_rectangle((x - 22, YS[side] + 70 - h, x + 22, YS[side] + 70), 4, fill=mix(colors[side], TEXT, fresh * .7))
    if beat >= 0:
        x = x0 + (min(beat, BEATS + .4) - .5) * cw
        if x > x0:
            d.line((x, YS[0] - 60, x, YS[1] + 84), fill=mix(BG, TEXT, .7), width=2)
    d.text((x0, 510), "The repeats, one per note value (the same on both sides)." if on else "The repeats, one per note value (the same on both sides). Crossfeed is at 0 here.", font=font(16), fill=DIM, anchor="lm")
    return im


# ---- filters ---------------------------------------------------------------------------------------------------------

STEP, REPEATS = 1., 5
F_TOTAL = .8 + STEP * REPEATS + 2.6
FC, F0, F1, FLOOR = 2000, 100, 16000, -48


def filters(t):
    im, d = sheet(590, "The same high cut, in two places", "Both at 2000 Hz. Each picture is one repeat: lows at the left, highs at the right.")
    n = min(int((t - .8) / STEP) + 1, REPEATS) if t >= .8 else 0
    rows = [("HIGH CUT ON", "before the delay", "Every repeat is equally dark.", ORANGE, lambda i: 1),
            ("HCF ON (FB)", "inside the feedback loop", "Each repeat is darker than the last.", BLUE, lambda i: i)]
    x0, cw, w = 300, 176, 164
    for r, (name, where, says, color, passes) in enumerate(rows):
        y0, h = 152 + r * 206, 158
        d.text((40, y0 + 40), name, font=font(21, True), fill=color, anchor="lm")
        d.text((40, y0 + 68), where, font=font(17), fill=TEXT, anchor="lm")
        words, line, y = says.split(), "", y0 + 100
        for word in words + [None]:
            if word is None or d.textlength(line + word, font=font(16)) > 225:
                d.text((40, y), line.strip(), font=font(16), fill=MUTED, anchor="lm")
                line, y = "", y + 22
            line += (word or "") + " "
        for i in range(1, REPEATS + 1):
            x = x0 + (i - 1) * cw
            d.rounded_rectangle((x, y0, x + w, y0 + h), 10, fill=PANEL)
            if r == 0:
                d.text((x + w / 2, y0 - 16), f"repeat {i}", font=font(17, True), fill=TEXT if i <= n else DIM, anchor="mm")
            top, base = y0 + 18, y0 + h - 8
            for a in range(x + 10, x + w - 10, 10):
                d.line((a, top, a + 5, top), fill=LINE, width=2)
            if i > n:
                continue
            show = ease((t - .8 - (i - 1) * STEP) / .35)
            pts = []
            for a in range(w - 19):
                f = F0 * (F1 / F0) ** (a / (w - 20))
                db = -10 * math.log10(1 + (f / FC) ** 4) * passes(i)
                pts.append((x + 10 + a, base - (base - top) * max(0, 1 - db / FLOOR) * show))
            d.polygon(pts + [(x + w - 10, base), (x + 10, base)], fill=mix(PANEL, color, .55))
            d.line([p for p in pts if p[1] < base - 1], fill=color, width=3)
    d.text((300, 548), "The dashed line is the unfiltered sound. The repeats also get quieter with Feedback; that is left out here.", font=font(16), fill=DIM, anchor="lm")
    return im


SCENES = {"pingpong": (pingpong, SCENE * 2), "filters": (filters, F_TOTAL)}


def main():
    which = sys.argv[1]
    draw, total = SCENES[which]
    if "still" in sys.argv:
        draw(float(sys.argv[3])).save(sys.argv[4])
        return
    out = Path(__file__).resolve().parent / "images" / f"bollie-delay-xt-{which}.webp"
    frames = []
    for i in range(round(total * FPS)):
        im = draw(i / FPS)
        frames.append(im.resize((960, im.height * 960 // W), Image.LANCZOS))
    frames[0].save(out, save_all=True, append_images=frames[1:], duration=1000 // FPS, loop=0, quality=72, method=4)
    print(f"{out.name}: {total:.1f} s, {out.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
