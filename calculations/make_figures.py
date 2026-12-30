"""Draw the figures in docs/img from the calculations. Everything shown is simulated, nothing is measured.

Requires numpy and matplotlib.
Run: python make_figures.py
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

import compare_options as co
import dsp_options as do
import soft_start as ss

OUT = Path(__file__).resolve().parent.parent / "docs" / "img"
INK, MUTED, GRID = "#191919", "#666666", "#e6e6e6"
FACTORY, KIT, CROSSOVER, DSP = "#8a8a8a", "#f47230", "#00b894", "#257de0"
plt.rcParams.update({
    "font.size": 10, "font.family": "DejaVu Sans", "text.color": INK, "axes.labelcolor": MUTED,
    "xtick.color": MUTED, "ytick.color": MUTED, "axes.edgecolor": GRID, "axes.grid": True, "grid.color": GRID,
    "grid.linewidth": .8, "axes.spines.top": False, "axes.spines.right": False, "axes.axisbelow": True,
    "lines.linewidth": 2, "lines.solid_capstyle": "round", "legend.frameon": False, "axes.titlelocation": "left",
})
OPT = {label: branches for label, branches in co.OPTIONS}
HZ = np.geomspace(100, 20000, 800)
W = 2 * np.pi * HZ


def save(fig, name, title, note):
    fig.suptitle(title, x=.01, ha="left", fontsize=12, fontweight="bold")
    fig.text(.01, .012, "Simulated, not measured. " + note, color=MUTED, fontsize=8)
    fig.tight_layout(rect=(0, .05, 1, .98))
    fig.savefig(OUT / name, dpi=150, facecolor="white")
    plt.close(fig)


def hz_axis(ax, ticks=(100, 200, 500, 1000, 2000, 5000, 10000, 20000)):
    ax.set_xscale("log")
    ax.set_xticks(ticks, [f"{t // 1000}k" if t >= 1000 else str(t) for t in ticks])
    ax.minorticks_off()
    ax.set_xlim(ticks[0], ticks[-1])
    ax.set_xlabel("Frequency (Hz)")


def limit(ax, y, text, x=.99):
    ax.axhline(y, color=MUTED, lw=1.5, ls=(0, (6, 4)), zorder=1)
    ax.annotate(text, (x, y), xycoords=("axes fraction", "data"), xytext=(0, 4), textcoords="offset points",
                ha="right", color=MUTED, fontsize=9)


def channel(branches):
    return np.abs(1 / sum(1 / co.branch_z(co.nominal(m), r, c, W) for _, m, r, c in branches))


def legend_above(ax, columns):
    ax.legend(loc="lower left", bbox_to_anchor=(-.01, 1), ncols=columns, fontsize=9, borderaxespad=.2)


def load():
    fig, ax = plt.subplots(figsize=(8.6, 5.2))
    ax.fill_between(HZ, 9, 33, color=DSP, alpha=.12, lw=0, label="DSP amplifier input (manual: 9 to 33 Ω)")
    ax.plot(HZ, channel(OPT["Dash, factory"]), color=FACTORY, label="Dash speaker alone, as today")
    ax.plot(HZ, channel(OPT["Dash + tweeter 8.2uF 1.5R (self-made)"]), color=CROSSOVER, label="+ tweeter through 8.2 µF + 1.5 Ω")
    ax.plot(HZ, channel(OPT["Kit, if tweeter and headliner both have 4.7uF"]), color=KIT, ls=(0, (2, 2)),
            label="Activation kit, if both speakers contain a 4.7 µF capacitor")
    ax.plot(HZ, channel(OPT["Dash + tweeter + headliner, direct (kit)"]), color=KIT, label="Activation kit, without any capacitor")
    limit(ax, co.TESTED_LOAD, "2 Ω: lowest load with specified power", .60)
    ax.set_yscale("log")
    ax.set_yticks([1, 2, 3, 5, 10, 20, 30], ["1", "2", "3", "5", "10", "20", "30"])
    ax.set_ylim(.9, 40)
    ax.set_ylabel("Load on one Tesla channel (Ω)")
    hz_axis(ax)
    legend_above(ax, 2)
    save(fig, "load.png", "Lower means harder work for the car computer", "Typical speaker values; the 2 Ω limit is from the related TDA7803A chip.")


def heat():
    rows = [("DSP amplifier input", "DSP amplifier input instead of a speaker", DSP), ("Dash speaker alone, as today", "Dash, factory", FACTORY),
            ("+ tweeter, 8.2 µF + 1.5 Ω", "Dash + tweeter 8.2uF 1.5R (self-made)", CROSSOVER),
            ("Kit, both speakers with 4.7 µF", "Kit, if tweeter and headliner both have 4.7uF", KIT),
            ("Kit, only the tweeter with 4.7 µF", "Kit, if the tweeter has a built-in 4.7uF", KIT),
            ("Kit, without any capacitor", "Dash + tweeter + headliner, direct (kit)", KIT)]
    res = [co.drive(OPT[key], co.CLIP_PEAK / 10 ** (12 / 20))[:2] for _, key, _ in rows]
    fig, axes = plt.subplots(1, 2, figsize=(9, 3.9), sharey=True)
    for ax, k, title, unit in ((axes[0], 0, "Heat in the amplifier chip, per channel (W)", "W"), (axes[1], 1, "Peak current, per channel (A)", "A")):
        vals = [r[k] for r in res]
        ax.barh(range(len(rows)), vals, height=.55, color=[c for *_, c in rows])
        for y, v in enumerate(vals):
            ax.annotate(f"{v:.1f} {unit}", (v, y), xytext=(4, 0), textcoords="offset points", va="center")
        ax.set_title(title, fontsize=10, color=INK)
        ax.set_yticks(range(len(rows)), [r[0] for r in rows], color=INK)
        ax.set_xlim(0, max(vals) * 1.18)
        ax.grid(axis="y", visible=False)
        ax.tick_params(length=0)
    axes[0].invert_yaxis()
    save(fig, "heat.png", "Heat and current with loud music", "Pink noise, 12 dB crest factor.")


def tweeter():
    fig, ax = plt.subplots(figsize=(8.6, 4.8))
    p = co.nominal(co.TWEETER)
    z = co.speaker(p, W)

    def level(r, c):
        return 20 * np.log10(np.abs(z / co.branch_z(p, r, c, W)))
    s = 1j * HZ / 3237                                   # Linkwitz-Riley, 24 dB per octave, value from the build log
    ax.plot(HZ, level(0, None), color=KIT, label="Kit without a capacitor: everything, bass included")
    ax.plot(HZ, level(0, 4.7e-6), color=KIT, ls=(0, (2, 2)), label="Kit with a built-in 4.7 µF capacitor")
    ax.plot(HZ, level(1.5, 8.2e-6), color=CROSSOVER, label="Self-made: 8.2 µF + 1.5 Ω")
    ax.plot(HZ, 20 * np.log10(np.abs((s ** 2 / (s ** 2 + np.sqrt(2) * s + 1)) ** 2)), color=DSP, label="DSP: high-pass 3.2 kHz, 24 dB per octave")
    ax.set_ylim(-40, 4)
    ax.set_ylabel("Voltage at the tweeter (dB)")
    hz_axis(ax)
    legend_above(ax, 2)
    save(fig, "tweeter_filter.png", "What reaches the tweeter", "The DSP keeps low notes away from the tweeter far more sharply. 4.7 µF is an example value.")


def timing():
    rows = [("Tweeter on the dash channel", .70, KIT), ("Headliner on the dash channel", 2.40, KIT), ("Shelf speaker on the rear door channel", .30, KIT),
            ("Any speaker on its own DSP channel", 0, DSP)]
    fig, ax = plt.subplots(figsize=(8, 2.9))
    for y, (_, v, c) in enumerate(rows):
        ax.barh(y, v, height=.5, color=c)
        if not v:
            ax.plot(0, y, "o", color=c, ms=9, mec="white", mew=2, clip_on=False, zorder=3)
        ax.annotate(f"{v:.1f} ms", (v, y), xytext=(8, 0), textcoords="offset points", va="center")
    ax.set_yticks(range(len(rows)), [r[0] for r in rows], color=INK)
    ax.invert_yaxis()
    ax.set_xlim(0, 2.8)
    ax.set_xlabel("Plays too early, compared with Tesla's Long Range tuning (ms)")
    ax.grid(axis="y", visible=False)
    ax.tick_params(length=0)
    save(fig, "timing.png", "A harness copies a signal, but not its timing", "Delays from Tesla firmware 2019.20.4.2, read by MaizeShark/mcu2-desktop.")


def soft_start():
    fig, (a, b) = plt.subplots(1, 2, figsize=(9.5, 4.3), gridspec_kw=dict(width_ratios=(1.5, 1)))
    colours = {0: KIT, 1.0: DSP, 2.2: CROSSOVER, 4.7: FACTORY}
    second = []
    for r, c in colours.items():
        t, i, _ = ss.simulate(r, 10e-3, relay_at=.03) if r == 0 else ss.simulate(r, 10e-3, relay_at=.2)
        k = (t < .03) & (i > .5)
        a.plot(t[k] * 1000, i[k], color=c, label="connected directly" if r == 0 else f"through {r:g} Ω")
        if r:
            t, i, _ = ss.simulate(r, 10e-3, load=ss.IDLE)
            second.append((r, i[t >= ss.RELAY_AT].max(), c))
    a.set_yscale("log")
    a.set_yticks([1, 3, 10, 30, 100, 300], ["1", "3", "10", "30", "100", "300"])
    a.minorticks_off()
    a.set_ylim(1, 700)
    a.set_xlim(0, 30)
    a.set_xlabel("Time after the car wakes up (ms)")
    a.set_ylabel("Current from the car (A)")
    a.set_title("1. The car wakes up", fontsize=10, color=INK)
    a.legend(fontsize=9)
    for n, (r, v, c) in enumerate(second):
        b.bar(n, v, width=.45, color=c)
        b.annotate(f"{v:.0f} A", (n, v), xytext=(0, 4), textcoords="offset points", ha="center")
    b.set_xticks(range(3), [f"{r:g} Ω" for r, *_ in second], color=INK)
    b.set_ylim(0, 80)
    b.set_ylabel("Peak current (A)")
    b.set_title("2. The relay closes too late\n(amplifier already awake, 0.5 A)", fontsize=10, color=INK)
    b.grid(axis="x", visible=False)
    b.tick_params(length=0)
    save(fig, "soft_start.png", "Power surge with and without a soft start", "Assumes 10 mF in the amplifier (not published), 15.5 V and a source that never sags.")


def dsp_delay():
    d = np.linspace(0, 3, 600)
    fig, ax = plt.subplots(figsize=(8, 4))
    for fr, c in ((200, FACTORY), (400, KIT)):
        ax.plot(d, do.partial_dsp_dip(fr, d), color=c, label=f"at {fr} Hz")
    limit(ax, -1, "-1 dB", .62)
    ax.set_ylim(-20, 1)
    ax.set_xlim(0, 3)
    ax.set_xlabel("Delay of the DSP itself (ms), not published")
    ax.set_ylabel("Level where dash and door overlap (dB)")
    legend_above(ax, 2)
    save(fig, "dsp_delay.png", "Version A: a hole appears if only the dash runs through the DSP", "Version B sends all seven speakers through the DSP and avoids this.")


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for draw in (load, heat, tweeter, timing, soft_start, dsp_delay):
        draw()
