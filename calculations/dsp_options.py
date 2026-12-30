"""Three questions about a DSP amplifier: its own delay, the left tweeter, and its lowest allowed load.

Used by docs/04-options-compared.md. Requires numpy.
Run: python dsp_options.py > dsp_options_results.txt
"""
import numpy as np
from compare_options import MID, TWEETER, HEADLINER, nominal, speaker, vary

MIN_DC = 3.0            # UP 10DSP MK2 manual (2026-03-23): "DC resistance min. 3.0 Ohms", channels A to H
WOOFER_RE = (3.0, 3.8)  # assumed DC range of a 4 ohm woofer
OUTPUT_R = 0.05         # assumed output resistance of a bridged amplifier channel


def partial_dsp_dip(freq, delay_ms):
    """Level change where a delayed dash speaker and an undelayed door woofer play the same note equally loud."""
    return 20 * np.log10(np.maximum(np.abs(1 + np.exp(-2j * np.pi * freq * delay_ms / 1000)) / 2, 1e-3))


def chime_load(freq, kind):
    """Impedance that the left body controller would see at the left tweeter while it plays a warning sound."""
    w = 2 * np.pi * freq
    t = speaker(nominal(TWEETER), w)
    if kind == "factory":
        return t
    if kind == "amplifier":                           # DSP or activation kit: a second output on the same wires
        return 1 / (1 / t + 1 / OUTPUT_R)
    if kind == "crossover":                           # 8.2 uF + 1.5 ohm between the tweeter and the dash channel
        return 1 / (1 / t + 1 / (OUTPUT_R + 1.5 + 1 / (1j * w * 8.2e-6)))
    raise ValueError(kind)


def main():
    print("VERSION A (DSP on dash and tweeters, door woofers stay on the car): level at the overlap, dB")
    print("DSP delay (ms)  " + "".join(f"{d:7.1f}" for d in (0, .5, 1, 1.5, 2, 3, 4)))
    for fr in (150, 200, 300, 400):
        print(f"{fr:5d} Hz        " + "".join(f"{partial_dsp_dip(fr, d):7.1f}" for d in (0, .5, 1, 1.5, 2, 3, 4)))
    for fr in (200, 400):
        # -1 dB: cos(pi f d) = 10^(-1/20)
        print(f"delay that costs 1 dB at {fr} Hz: {np.arccos(10 ** (-1 / 20)) / (np.pi * fr) * 1000:.2f} ms")
    print("Version B sends all seven speakers through the same DSP, so its delay cancels out.\n")

    print("LEFT TWEETER: load on the body controller's output while a warning sounds, |Z| in ohm")
    freqs = np.array([500., 1000, 2000, 4000])
    print(f"{'':44s}" + "".join(f"{int(x):7d}" for x in freqs) + "  Hz")
    for kind, label in (("factory", "tweeter alone, as today"), ("crossover", "with 8.2 uF + 1.5 ohm to the dash channel"),
                        ("amplifier", "with a second amplifier output directly")):
        print(f"{label:44s}" + "".join(f"{abs(chime_load(x, kind)):7.2f}" for x in freqs))
    print("Assumes the body controller drives the tweeter itself; three owners' reports and the wiring suggest it, no measurement exists.\n")

    rng = np.random.default_rng(1)
    print(f"UP 10DSP MK2 minimum DC resistance on channels A to H: {MIN_DC} ohm")
    for label, re in (("'3 ohm' midrange", vary(MID, 20000)["Re"]), ("4 ohm tweeter", vary(TWEETER, 20000)["Re"]),
                      ("4 ohm headliner", vary(HEADLINER, 20000)["Re"]), ("4 ohm door woofer", rng.uniform(*WOOFER_RE, 20000))):
        print(f"{label:20s} assumed DC {re.min():.1f} to {re.max():.1f} ohm, below the minimum: {np.mean(re < MIN_DC):6.1%}")


if __name__ == "__main__":
    main()
