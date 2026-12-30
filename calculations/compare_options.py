"""Compare ways to drive the silent speakers: load, amplifier heat, speaker power, arrival time.

Used by docs/04-options-compared.md. Requires numpy.
Run: python compare_options.py > compare_options_results.txt

Limits come from the TDA7803A datasheet (DS12195 Rev 5), the documented sibling of the TDA7802 in
Intel cars. The chip in the Ryzen computer is not documented. Speaker values are assumptions:
Tesla publishes only nominal impedance.
"""
import numpy as np

FS = 48000
SUPPLY = 14.4
CLIP_PEAK = np.sqrt(2 * 22 * 4)    # 22 W into 4 ohm at 1 % THD
DIAG_NORMAL = 1.3                  # DC load that turn-on diagnostics are guaranteed to accept
DIAG_SHORT = 0.7                   # DC load that is guaranteed to be reported as a short
TESTED_LOAD = 2.0                  # lowest resistive load with specified output power
rng = np.random.default_rng(20261230)

# Re, Le, resonance, Qms, Qes: nominal value and relative or absolute range for the variation run
MID = dict(Re=(2.6, 2.3, 3.0), Le=(.10e-3, .03e-3, .20e-3), fs=(110, 80, 160), Qm=(3, 2, 5), Qe=(.7, .4, 1.2))
TWEETER = dict(Re=(3.3, 2.9, 3.8), Le=(.03e-3, .01e-3, .05e-3), fs=(1300, 800, 2500), Qm=(2, 1, 4), Qe=(1, .6, 2))
HEADLINER = dict(Re=(3.4, 2.9, 3.8), Le=(.05e-3, .02e-3, .10e-3), fs=(220, 150, 350), Qm=(3, 2, 5), Qe=(1, .6, 1.5))
# UP 10DSP MK2 manual: input impedance 9 to 33 ohm with ADEP.3. Treated as a plain resistor; nominal = worst case.
DSP_INPUT = dict(Re=(9, 9, 33), Le=(1e-6, 1e-6, 1e-6), fs=(100, 100, 100), Qm=(1, 1, 1), Qe=(1e6, 1e6, 1e6))

# (label, channel, branches): each branch is (speaker name, model, series ohm, series farad or None)
OPTIONS = [
    ("Dash, factory", [("mid", MID, 0, None)]),
    ("Dash + tweeter + headliner, direct (kit)", [("mid", MID, 0, None), ("tweeter", TWEETER, 0, None), ("headliner", HEADLINER, 0, None)]),
    ("Dash + tweeter 8.2uF 1.5R (self-made)", [("mid", MID, 0, None), ("tweeter", TWEETER, 1.5, 8.2e-6)]),
    ("Dash + tweeter 8.2uF 1.5R + headliner 22uF 5.6R", [("mid", MID, 0, None), ("tweeter", TWEETER, 1.5, 8.2e-6), ("headliner", HEADLINER, 5.6, 22e-6)]),
    ("Rear door, factory", [("mid", MID, 0, None)]),
    ("Rear door + shelf, direct (kit)", [("mid", MID, 0, None), ("shelf", MID, 0, None)]),
    ("Rear door + shelf 100uF 2.2R", [("mid", MID, 0, None), ("shelf", MID, 2.2, 100e-6)]),
    ("Rear door + shelf 100uF 4.7R", [("mid", MID, 0, None), ("shelf", MID, 4.7, 100e-6)]),
    ("Kit, if the tweeter has a built-in 4.7uF", [("mid", MID, 0, None), ("tweeter", TWEETER, 0, 4.7e-6), ("headliner", HEADLINER, 0, None)]),
    ("Kit, if tweeter and headliner both have 4.7uF", [("mid", MID, 0, None), ("tweeter", TWEETER, 0, 4.7e-6), ("headliner", HEADLINER, 0, 4.7e-6)]),
    ("DSP amplifier input instead of a speaker", [("input", DSP_INPUT, 0, None)]),
]


def speaker(p, w):
    motional = p["Re"] * p["Qm"] / p["Qe"]
    w0 = 2 * np.pi * p["fs"]
    cap = p["Qm"] / (w0 * motional)
    ind = 1 / (w0 ** 2 * cap)
    return p["Re"] + 1j * w * p["Le"] + 1 / (1 / motional + 1 / (1j * w * ind) + 1j * w * cap)


def nominal(model):
    return {k: v[0] for k, v in model.items()}


def vary(model, n):
    return {k: rng.uniform(v[1], v[2], (n, 1)) for k, v in model.items()}


def branch_z(p, r, c, w):
    return speaker(p, w) + r + (1 / (1j * w * c) if c else 0)


def loads(branches, n=20000):
    """DC resistance and lowest impedance from 200 Hz to 20 kHz for n random speaker sets."""
    w = 2 * np.pi * np.geomspace(200, 20000, 160)[None, :]
    y = 0
    g = 0
    for _, model, r, c in branches:
        p = vary(model, n)
        y = y + 1 / branch_z(p, r, c, w)
        g = g + (0 if c else 1 / (p["Re"] + r))
    return (1 / g).ravel(), np.abs(1 / y).min(axis=1)


def pink(seconds, low, high):
    n = int(FS * seconds)
    f = np.fft.rfftfreq(n, 1 / FS)
    s = np.fft.rfft(np.random.default_rng(5).standard_normal(n))
    shape = np.zeros_like(f)
    band = (f >= low) & (f <= high)
    shape[band] = 1 / np.sqrt(f[band])
    x = np.fft.irfft(s * shape, n)
    return x / np.sqrt(np.mean(x ** 2))


def drive(branches, volts_rms):
    """Bridged class AB output stage: heat = supply power - load power. Clipped pink noise from 200 Hz."""
    v = np.clip(pink(8, 200, 20000) * volts_rms, -CLIP_PEAK, CLIP_PEAK)
    spec = np.fft.rfft(v)
    f = np.fft.rfftfreq(len(v), 1 / FS)
    w = 2 * np.pi * np.maximum(f, 1.0)
    total = np.zeros_like(v)
    power = {}
    for name, model, r, c in branches:
        p = nominal(model)
        i = np.fft.irfft(spec / branch_z(p, r, c, w), len(v))
        total += i
        power[name] = np.mean(i ** 2) * p["Re"]
    heat = SUPPLY * np.mean(np.abs(total)) - np.mean(v * total)
    return heat, np.abs(total).max(), power


def main():
    print(f"clip level {CLIP_PEAK:.1f} V peak; current shown by the datasheet at 2 ohm, 1 % THD: {np.sqrt(2 * 37 / 2):.1f} A peak\n")
    print("LOAD, 20,000 random speaker sets (ohm)")
    print(f"{'option':50s} {'DC typ':>7s} {'DC 1%':>6s} {'P(DC<1.3)':>9s} {'P(DC<0.7)':>9s} {'|Z| typ':>8s} {'|Z| 1%':>7s} {'P(|Z|<2)':>8s}")
    for label, br in OPTIONS:
        dc, z = loads(br)
        print(f"{label:50s} {np.median(dc):7.2f} {np.quantile(dc, .01):6.2f} {np.mean(dc < DIAG_NORMAL):9.1%} {np.mean(dc < DIAG_SHORT):9.1%} "
              f"{np.median(z):8.2f} {np.quantile(z, .01):7.2f} {np.mean(z < TESTED_LOAD):8.1%}")

    for title, rms in (("loud music, 12 dB crest factor", CLIP_PEAK / 10 ** (12 / 20)), ("heavy clipping, 6 dB crest factor", CLIP_PEAK / 10 ** (6 / 20))):
        print(f"\nHEAT AND POWER PER CHANNEL, {title}, {rms:.1f} V rms before clipping")
        base = drive(OPTIONS[0][1], rms)[0]
        for label, br in OPTIONS:
            heat, peak, power = drive(br, rms)
            print(f"{label:50s} chip heat {heat:5.1f} W ({heat / base:4.2f}x)  peak {peak:4.1f} A  " + "  ".join(f"{k} {v:.2f} W" for k, v in power.items()))

    # Delays in Tesla's own DSP layout for the Model 3, firmware 2019.20.4.2, read out by the
    # MaizeShark/mcu2-desktop project (tools/awe-tune.py). Passive speakers inherit the host's delay.
    DELAY = dict(tweeter=1.4417, dash=0.7417, woofer=0.5, centre=0.2417, sub=0.0, shelf=4.4, headliner=3.1417, rear_door=4.1)
    print("\nTIMING: extra delay a speaker needs to match Tesla's tuning when it hangs on another channel")
    for who, host in (("tweeter", "dash"), ("headliner", "dash"), ("shelf", "rear_door")):
        d = DELAY[who] - DELAY[host]
        print(f"{who:10s} on {host:9s}: plays {d:.2f} ms too early = {d * 343 / 10:.0f} cm of path")

    # Free-field sum at the driver's ear, left channel. Distances are estimates (build plan, section 5.4).
    DIST = dict(dash=.85, tweeter=.70, headliner=.60)
    f = np.geomspace(300, 16000, 4000)
    w = 2 * np.pi * f


    def acoustic(name, branch, delay_ms, shift):
        """Voltage transfer times a simple band model; the dash speaker rolls off at 6 dB per octave above 9 kHz."""
        _, model, r, c = branch
        p = nominal(model)
        h = speaker(p, w) / branch_z(p, r, c, w)
        s = 1j * f
        if name == "tweeter":
            h = h * (s / 1300) ** 2 / ((s / 1300) ** 2 + s / 1300 + 1)
        if name == "dash":
            h = h / (1 + s / 9000)
        d = DIST[name] + shift
        return h * np.exp(-1j * w * (delay_ms / 1000 + d / 343)) / d


    def ripple(h, lo, hi):
        db = 20 * np.log10(np.abs(h))
        k = 4000 // 17                                   # one third of an octave on this grid
        smooth = np.convolve(np.pad(db, k // 2, mode="edge"), np.ones(k) / k, "same")[k // 2:k // 2 + len(db)]
        m = (f > lo) & (f < hi)
        return np.std((db - smooth)[m]), np.min((db - smooth)[m])


    print("\nCOMB FILTERING at the driver's ear, left channel, averaged over 25 random head positions (+-8 cm per path)")
    T, H = OPTIONS[3][1][1], OPTIONS[3][1][2]
    Td, Hd = OPTIONS[1][1][1], OPTIONS[1][1][2]
    M = OPTIONS[0][1][0]
    cases = [
        ("dash alone", [("dash", M, .7417)]),
        ("kit: all direct, no delays", [("dash", M, .7417), ("tweeter", Td, .7417), ("headliner", Hd, .7417)]),
        ("self-made: tweeter through crossover", [("dash", M, .7417), ("tweeter", T, .7417)]),
        ("self-made: tweeter + headliner through crossovers", [("dash", M, .7417), ("tweeter", T, .7417), ("headliner", H, .7417)]),
        ("separate DSP channel: tweeter with Tesla's delay", [("dash", M, .7417), ("tweeter", T, 1.4417)]),
    ]
    shifts = np.random.default_rng(3).uniform(-.08, .08, (25, 3))
    for label, parts in cases:
        a, b, top = [], [], []
        for sh in shifts:
            h = sum(acoustic(n, br, d, sh[k]) for k, (n, br, d) in enumerate(parts))
            ref = acoustic("dash", M, .7417, sh[0])
            a.append(ripple(h, 400, 4000)); b.append(ripple(h, 4000, 15000))
            m = (f > 8000) & (f < 16000)
            top.append(10 * np.log10(np.mean(np.abs(h[m]) ** 2) / np.mean(np.abs(ref[m]) ** 2)))
        a, b = np.array(a), np.array(b)
        print(f"{label:52s} 0.4-4 kHz ripple {a[:, 0].mean():4.1f} dB, deepest {a[:, 1].min():6.1f} | 4-15 kHz ripple {b[:, 0].mean():4.1f} dB | 8-16 kHz level {np.mean(top):+5.1f} dB")


if __name__ == "__main__":
    main()
