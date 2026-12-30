# The silent speakers: what they are for, and every way to drive them

> **Status: calculation, not a test on the car.** Written 2026-12-30. Speaker values are assumptions because Tesla publishes only nominal impedance. The chip in the Ryzen computer is not documented, so the limits of two related chips are used.

## 1. What the speakers do in the Long Range

The project [MaizeShark/mcu2-desktop](https://github.com/MaizeShark/mcu2-desktop/blob/HEAD/notes/session20-2026-11-30.md) read the sound layout (`model3.aws`) out of Model 3 firmware 2019.20.4.2. It has 14 speaker feeds, each with its own filter, level and delay. Newer firmware may differ.

| Speaker | Feed | Delay | Driven in the Long Range by | In this car |
|---|---|---|---|---|
| Tweeters | LFT, RFT | 1.44 ms | computer, AMP2_2 / AMP2_1 | fitted, no music; the left one probably plays warning sounds ([section 5](#5-the-left-tweeter-is-probably-not-silent)) |
| Headliner | LFH, RFH ("heights") | 3.14 ms | computer, AMP3_2 / AMP2_3 | fitted, silent |
| Parcel shelf | LRS, RRS ("rear surround") | 4.40 ms | rear amplifier | missing |
| Dash | LFM, RFM | 0.74 ms | computer | plays |
| Rear doors | LRD, RRD | 4.10 ms | rear amplifier | plays, from the computer |

- The base routing sends feeds to eight outputs: centre, dash L/R, door woofers L/R, rear doors L/R and the pedestrian speaker. This matches Tesla's schematic and the Service Mode screen of this car. The other feeds have no output.
- Heights and rear surround are separate feeds behind Tesla's upmixer. A harness cannot recover them. It can only copy the dash or rear door signal.
- Why the parts are fitted anyway is not documented. Shared production between the variants is the likely reason.

## 2. Limits of the amplifier

| Chip | Where | Lowest load |
|---|---|---|
| ST TDA7803A | documented relative, used for the model | power specified for 4 Ω and 2 Ω, not below ([datasheet](https://github.com/doitaljosh/tesla-model3-premium-amp-re/blob/experimental/datasheets/tda7803a.pdf)) |
| ST TDA7802 | Intel cars; board photos show two chips in the matching package ([djcurr](https://github.com/djcurr/Tesla-MCU-Reverse-Engineering)) | 1 Ω, but only in the PowerSO36 package ([data brief](https://www.st.com/resource/en/data_brief/tda7802.pdf)) |
| TI TAS6424E | offered by a parts dealer for a "Tesla Model 3 computer board" ([ecufixtool](https://www.ecufixtool.com/products/tas6424e-tesla-model-3-computer-board-audio-ic-chip)); not confirmed for this car | 2 Ω per channel ([datasheet](https://www.ti.com/lit/gpn/tas6424e-q1)) |

TDA7803A, DS12195 Rev 5:
- Turn-on diagnostics: 1.3 to 30 Ω is guaranteed "normal", below 0.7 Ω is guaranteed "short". Between 0.7 and 1.3 Ω the result is undefined.
- Above about 155 °C the chip turns the volume down by itself.
- It can also run an AC test for a capacitor-coupled tweeter. Whether Tesla uses it is unknown.

## 3. Electrical comparison

![Load on one Tesla channel](img/load.png)

![Heat and peak current per channel](img/heat.png)

Script: [`compare_options.py`](../calculations/compare_options.py), [results](../calculations/compare_options_results.txt). 20,000 random speaker sets; heat with pink noise at 12 dB crest factor. Cable resistance is left out, which makes the direct options look slightly worse than they are.

| Option | DC load | Lowest load, typical | Below 2 Ω | Chip heat per channel |
|---|---|---|---|---|
| Dash, factory | 2.65 Ω | 2.68 Ω | 0 % | 1.0x |
| **DSP amplifier input instead of the speaker** | 21 Ω | 21 Ω (9 Ω worst case) | 0 % | **0.3x** |
| Dash + tweeter, 8.2 µF + 1.5 Ω | 2.65 Ω | 2.46 Ω | 1 % | 1.07x |
| The same + headliner, 22 µF + 5.6 Ω | 2.65 Ω | 2.08 Ω | 36 % | 1.3x |
| Kit, if tweeter and headliner both contain 4.7 µF | 2.65 Ω | 1.69 Ω | 87 % | 1.3x |
| Kit, if only the tweeter contains 4.7 µF | 1.47 Ω | 1.49 Ω | 100 % | 1.8x |
| Kit, without any capacitor | **1.02 Ω** | **1.14 Ω** | 100 % | **2.3x** |
| Rear door + shelf, direct | **1.32 Ω** | **1.34 Ω** | 100 % | **2.0x** |
| Rear door + shelf, 100 µF + 4.7 Ω | 2.65 Ω | 1.99 Ω | 52 % | 1.35x |

- **What is in the kit?** An engineer who took EVOffer's Ryzen kit apart describes three speakers in parallel per side and mentions no crossover. A dealer writes that the tweeters contain a capacitor. Both are reports, not measurements ([note 10](../research/10-forums-and-build-logs.md)). 4.7 µF is an example value.
- Direct connection gives the headliner speaker 2.3 W with loud music and 8 W when clipping. TeslaTap lists it at 2 W, possibly a typo.
- With 4.7 Ω the shelf speaker is about 8 dB quieter than the rear door.
- Seven [ngspice circuits](../calculations/spice/) agree with the script within 0.1 % for load, supply power and peak current at 500 Hz.

![What reaches the tweeter](img/tweeter_filter.png)

## 4. Timing comparison

A speaker that shares a channel also shares its delay.

![Timing error of each option](img/timing.png)

| Speaker on this channel | Plays too early by | Consequence |
|---|---|---|
| Tweeter on dash | 0.70 ms | moderate |
| Headliner on dash | **2.40 ms** | large; notches down to -30 dB in the model |
| Shelf on rear door | 0.30 ms | small |

The free-field model gives +5 dB between 8 and 16 kHz for the tweeter with crossover. Distances and directivity are estimates, so only the ranking is meaningful. The build log measured about 15 dB of treble boost in Tesla's dash signal already, so a passive tweeter would add to a signal that is bright by design.

### Only some speakers through a DSP (version A)

![Level hole caused by the DSP's own delay](img/dsp_delay.png)

A DSP needs time to compute. If the dash runs through it and the door woofers stay on the car, the two no longer fit together where both play. A DSP delay of 0.37 ms costs 1 dB at 400 Hz, 0.75 ms costs 1 dB at 200 Hz ([script](../calculations/dsp_options.py)). The manufacturer does not publish the delay. If all seven speakers run through the DSP (version B), the delay is the same for all and cancels out.

## 5. The left tweeter is probably not silent

Three owners report that the left mirror tweeter plays warning sounds in base cars, and Tesla's schematic runs its wire through the left body controller in all cars ([note 10](../research/10-forums-and-build-logs.md)). If the body controller drives it, a second output on the same wires short-circuits it in the model:

| Connected to the left tweeter | Load on the body controller while a warning sounds |
|---|---|
| nothing, as today | 3.5 to 7 Ω |
| dash channel through 8.2 µF + 1.5 Ω | 2.5 to 8 Ω |
| activation kit or DSP output directly | **0.05 Ω** |

The Long Range also has both on this wire, so the body controller may disconnect itself. That is not documented. **Until it is measured, nothing may be connected to the left tweeter.**

## 6. Verdict

| Option | Verdict |
|---|---|
| **DSP amplifier for all seven playing speakers (version B, stage 1)** | **Recommended.** Relieves the car computer, no timing problem, no work on the tweeters |
| Tweeters on their own DSP channels (stage 2) | Best sound for the tweeters, after the left one is measured |
| DSP for dash and tweeters only (version A) | No, unless the DSP delay is measured below 0.4 ms |
| EVOffer kit as sold | Not recommended. How far it overloads the car computer depends on parts nobody has measured: from acceptable (Intel cars with the 1 Ω chip, or capacitors in both speakers) to clearly outside the limits. Wrong timing and the left tweeter speak against it in every case. Owners report that it works; that does not show a margin |
| Self-made, tweeters only, with crossover | Electrically sound on the right side. Left side on hold (section 5). Adds treble to an already bright signal |
| Self-made, headliner | No: wrong signal, wrong delay |
| Self-made, shelf through 4.7 Ω | Timing fits, but quiet and at the 2 Ω limit |
| Long Range amplifier and wiring | Blocked: the configuration is locked |

**Open for the DSP amplifier:** the MK2 manual requires at least 3.0 Ω DC per channel ([p. 38](https://www.audiotec-fischer.de/media/pdf/27/6f/77/UP-10DSP-MK2_Manual_23-03-2026.pdf)). A "3 Ω" speaker usually measures 2.3 to 3.0 Ω DC. The manufacturer sells the harness for exactly these speakers, and one owner reports no problems, but the maker should confirm it.

## 7. Parcel shelf in this car

- The shelf harness is present because of the high brake light, but the speaker wires are missing ([note 02](../research/02-tesla-service-docs.md)).
- EVOffer's guide lists shelf speakers as possible for Shanghai cars from 2021/11 to 2022/05. Its product page says that the placeholder was cancelled after 2021/06 and that two holes must be drilled.
- Tesla's [procedure](https://service.tesla.com/docs/Model3/ServiceManual/en-us/GUID-E5795EEA-33F3-4FE4-B99B-EBD01BFE46E5.html) needs brackets below the shelf and the removal of seat cushion, bolsters, side rail trims, C-pillar trims and shelf.
- **Check first:** look up at the metal shelf from inside the boot. Are there two round openings of about 10 cm with screw holes?
