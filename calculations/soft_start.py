"""Power surge when the car wakes up and charges the amplifier's input capacitors, with and without a soft start.

Used by docs/02-build-plan.md. Requires numpy.
Run: python soft_start.py > soft_start_results.txt

The capacitance of the UP 10DSP MK2 is not published, so it is varied. The source is ideal and never sags,
so currents without a resistor are upper limits.
"""
import numpy as np

VOLTS = 15.5        # Li-ion low-voltage system
R_LOOP = 0.020      # cable 5 mohm, fuse and contacts 5 mohm, capacitors 10 mohm (assumed)
L_LOOP = 2e-6       # about 3 m of cable (assumed)
R_RELAY = 0.005     # closed relay (assumed)
IDLE = 0.5          # A, manual
RELAY_AT = 0.5      # s after the supply appears
STEP = 1e-6


def simulate(resistor, farad, load=0.0, relay_at=RELAY_AT, end=None):
    """Return time, supply current, capacitor voltage. resistor=0 means connected directly."""
    end = end or relay_at + .02
    n = int(end / STEP)
    keep = 10
    out = np.empty((n // keep, 3))
    i, v = 0.0, 0.0
    for k in range(n):
        t = k * STEP
        series = resistor if t < relay_at else (1 / (1 / resistor + 1 / R_RELAY) if resistor else 0)
        i = (i + STEP / L_LOOP * (VOLTS - v)) / (1 + STEP / L_LOOP * (R_LOOP + series))
        v += STEP / farad * (i - (load if v > 9 else 0))
        if k % keep == 0 and k // keep < len(out):
            out[k // keep] = t, i, v
    return out.T


def main():
    print(f"{VOLTS} V, {R_LOOP * 1000:.0f} mohm, {L_LOOP * 1e6:.0f} uH. Relay closes after {RELAY_AT} s.")
    print("first peak: supply appears. second peak: relay closes, amplifier asleep / already awake (0.5 A).\n")
    print(f"{'R (ohm)':>8s} {'C (mF)':>7s} {'first (A)':>10s} {'2nd asleep':>11s} {'2nd awake':>10s} {'charged 99 %':>13s} {'fuse I2t':>9s}")
    for r in (0, 1.0, 2.2, 4.7):
        for c in (2.2e-3, 10e-3, 22e-3):
            if r == 0:
                t, i, _ = simulate(0, c, relay_at=.03)
                print(f"{'none':>8s} {c * 1e3:7.1f} {i.max():10.0f} {'':>11s} {'':>10s} {'':>13s} {np.sum(i ** 2) * STEP * 10:9.2f}")
                continue
            t, i, v = simulate(r, c)
            ta, ia, _ = simulate(r, c, load=IDLE)
            before = t < RELAY_AT
            print(f"{r:8.1f} {c * 1e3:7.1f} {i[before].max():10.1f} {i[~before].max():11.1f} {ia[~before].max():10.1f} "
                  f"{t[np.argmax(v > .99 * VOLTS)] * 1000:10.0f} ms {np.sum(i[before] ** 2) * STEP * 10:9.2f}")
    print("\nFAULTS: heat in the resistor (W)")
    print(f"{'R (ohm)':>8s} {'amplifier shorted':>18s} {'worst load, relay stuck open':>29s} {'at 3 A (fuse holds)':>20s}")
    for r in (1.0, 2.2, 4.7):
        print(f"{r:8.1f} {VOLTS ** 2 / r:18.0f} {(VOLTS / 2) ** 2 / r:29.0f} {9 * r:20.0f}")
    print("worst load = half the voltage across the resistor, the most a constant-power amplifier can draw through it")


if __name__ == "__main__":
    main()
