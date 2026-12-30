# Measurements on the car (2026-12-30)

> **Status: first data from the real car.** No trim was removed and nothing was unplugged. Photos and recordings are not in the repository because the photos show the VIN.

## Identity

| Fact | Value | Source |
|---|---|---|
| Date of manufacture | April 2022, Shanghai | EC certificate of conformity, field 0.11 |
| Computer | AMD Ryzen | Service Mode |
| Software | 2026.44.25.1 | owner; Service Mode shows 2026.44.25 |
| Modifications | none | owner |

The project first assumed 11/2021, which is only the start of build phase SOP7. April 2022 is inside SOP7, inside Audiotec Fischer's range for the Ryzen harness (3/2022 to 9/2023) and inside EVOffer's row "2021/11 - 2022/05, Shanghai".

## Service Mode, Infotainment > Speakers

- Config: **BaseWithPremium200**, not plain Base. No source found explains the difference.
- Speakers shown: three in the dash, two front doors, two rear doors, one external. That is 7 + 1 = 8, the same as the eight channels in Tesla's schematic. Tweeters and headliner speakers are not shown.
- Left dash speaker: "LFM", "Left Instrument Panel", "100mm fullrange", AMP-2, channel 0.
- Check Speaker Health: **OK** before any modification. The check can report open load, short to power, short to ground, short load, no power and unreachable amplifier. Repeat it after every change.
- Audio A2B: only the computer and the microphone, no rear amplifier.
- Status line: "GTW LOCKED".

## Treble at the dash speakers

Method: left-only and right-only tracks (20 s of pink noise, then tones from 1 to 14 kHz) played by the car, recorded with an iPhone (mono, lossless) about 1 cm from the grille. The assignment of recordings to speakers follows their order; the track in each one was confirmed by correlation.

| Dash speaker minus centre speaker | 8 to 10 kHz | 10 to 12.5 kHz | 12.5 to 16 kHz |
|---|---|---|---|
| Left | +2.9 dB | -5.6 dB | -6.9 dB |
| Right | +0.2 dB | -9.7 dB | -5.1 dB |

- All tones up to 14 kHz are 48 dB or more above the background at both dash speakers; the noise is measurable up to about 19 kHz.
- The treble arrives 0.4 ms before the midrange. Leakage from the centre speaker would arrive later. The treble therefore comes from the dash speakers.
- **Result:** the dash channels carry treble, so a tweeter behind a crossover receives a signal.
- **Limits:** a phone is not a calibrated microphone and its position changes the level by several dB. The coherence values in the result file are low at high frequencies because the clocks of phone and car differ by about 18 ppm.

Output: [`calculations/analyse_recordings_results.txt`](../calculations/analyse_recordings_results.txt).

## Still open

- Whether the tweeter wires are present in the doors (needs a resistance measurement with the power off).
- Whether the mirror triangles were silent during the test.
- Whether the empty cavities below are really empty.

## Option without piercing factory wires (not confirmed)

In the premium car the tweeter signal enters at cavities that the schematic leaves unused in the base car:

| Tweeter | Connector | Cavities +/- | Contact |
|---|---|---|---|
| Right | X051, grey, right body controller | 19 / 35 | Tesla 2187340-00-A (Sumitomo 8240-0215) |
| Left | X936M, blue, car computer side | 4 / 18 | Tesla 1099529-00-A (Sumitomo 8100-3623) |

Removable contacts there would use Tesla's own path through the body controllers. The signal would come from a plug-in adapter at X175. EVOffer's variant C kit contains Y adapters for both car computer connectors ([guide](https://evoffer.gitbook.io/evoffer-installation-guide/model-3/speaker-activation-wire-variant-c)); the crossover would go into the wires of the kit, not of the car.

**Do not use a Y adapter at the blue connector X936 without further checks.** It would put the accelerator pedal sensor and brake switch wires through aftermarket contacts.

Open: a source for the contacts, whether the body controllers of a base car connect these cavities through, and the exact build of the adapter.
