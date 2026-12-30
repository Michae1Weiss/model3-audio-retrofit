# Tesla Electrical Reference, Model 3 SOP7, read directly (2026-12-09)

> **Status: authoritative note.** Where other notes disagree with this one, this one applies.

Source: https://service.tesla.com/docs/Model3/ElectricalReference/ (index). Build phase **SOP7 = Shanghai 2021-11-12 to 2023-08-31** (Fremont 2022-01-17 to 2023-12-31), programme **prog-187**.

Files read:
- Page list: https://service.tesla.com/docs/Model3/ElectricalReference/prog-187/interactive/csv/index_pages.csv (page 2 "Audio", page 3 "Audio Premium Amp", page 4 "Audio Rhd")
- Schematic "Audio" (sheet 3 of 50): https://service.tesla.com/docs/Model3/ElectricalReference/prog-187/interactive/pdf/audio_print.pdf and .../svg/audio.svg
- Schematic "Audio, Premium Amp" (sheet 4 of 50): https://service.tesla.com/docs/Model3/ElectricalReference/prog-187/interactive/pdf/audio_premium_amp_print.pdf and .../svg/audio_premium_amp.svg
- Connector reference: https://service.tesla.com/docs/Model3/ElectricalReference/prog-187/interactive/json/connector_reference_export.json

The SVG files hold machine-readable attributes per wire (circuit_number, pin_number, pin_number_2, harness_assembly, option_code). Option codes: BAUDIO = base audio, PAUDIO = premium audio, LHD/RHD = left-/right-hand drive, no code = all variants.

## Power amplifier channels in the car computer (MCU LHD, connectors X171 Sumitomo 6098-6203 and X175 Hirose GT25-16DS-HU)

| MCU channel | Pins (+/−) | Base audio (BAUDIO) | Premium audio (PAUDIO) |
|---|---|---|---|
| AMP2_4 | X171-2/1 | centre dash speaker X595 | same |
| AMP3_1 | X175-9/10 | dash left X566 | same |
| AMP3_3 | X175-14/13 | dash right X576 | same |
| AMP3_4 | X175-4/3 | pedestrian warning speaker X602 | same |
| AMP2_2 | X171-3/4 | front left door woofer X567 (AUD19/20_A-C, 1.0 mm², X936-15/1) | front left tweeter X565 (AUD35/36_A-C, 0.5 mm², X936-4/18) |
| AMP2_1 | X171-6/5 | front right door woofer X577 (AUD21/22_A-B, X051-20/36) | front right tweeter X575 (AUD37/38_A-B, X051-19/35) |
| AMP3_2 | X175-7/8 | rear door left X586 (AUD25/26-D, X936-14/26) | "Speaker Headliner Left" X569 (AUD39/40-D, X936-5/19 → X981-3/4) |
| AMP2_3 | X171-7/8 | rear door right X591 (AUD29/30-C, X926-18/19) | "Speaker Headliner Right" X579 (AUD43/44-D, X936-11/23 → X981-5/6) |

Confirmed by the connector reference: X936M-4 AUD35_A-C → "AMP2_2_P", X936M-5 AUD39-D → "AMP3_2_P", X936M-11 AUD43-D → "AMP2_3_P", X051-19 AUD37_A-B → "AMP2_1_P".

Result: the car computer has **exactly 8 power amplifier channels** (AMP2_1 to 2_4, AMP3_1 to 3_4), all used in both variants. Four of them drive a different speaker depending on the variant.

A2B: X175-16/15 "A2B-A-OUT" → CAU01/02 → X935 → X981 → overhead console X299-20/18 "A2B A+/A−"; option LHD or LHD||RHD, i.e. **in all cars** (microphones).

## Premium amplifier (X560 Sumitomo 6098-5713, X561 Yazaki 7283-6467-40, X563 TE 2177586-1), all PAUDIO

| Output | Pins | Destination |
|---|---|---|
| A2B input | X563-7/8 | CAU03/04 → X936-12/24 → X981-7/8 → overhead console X299-17/19 "A2B B+/B−" (all segments PAUDIO) |
| Front left door woofer | X561-8/7 | AMP13/14 (2.0 mm²) → X936-15/1 → X031-34/33 → X567 |
| Front right door woofer | X561-2/1 | AMP18/17 (2.0 mm²) → X051-20/36 → X577 |
| Subwoofer voice coil 1/2 | X561-9/3, 4/10 | AMP05 to 08 (1.5 mm²) → X600 |
| Rear door left | X560-2/1 | AMP09/10 → X936-14/26 → X924 → X586 |
| Rear door right | X560-3/4 | AMP11/12 → X926-18/19 → X591 |
| Parcel shelf right | X560-6/5 | AMP01/02 → X970 → harness Q 1068770 → X593 |
| Parcel shelf left | X560-12/11 | AMP03/04 → X970 → harness Q → X588 |
| Supply | X561-6 | AMP91 (3.0 mm²) from Body Controller Right X050B-11 "PREMIUM_AMP_ECU" (high-side output) |
| Ground | X561-5 | G091 → G042_D |

## Harness segments of the four dormant speakers according to the schematic

| Speaker | MCU → junction (harness B 4067955) | Middle section | End section at the speaker |
|---|---|---|---|
| Front left tweeter X565 | AUD35/36_A-C: LHD && PAUDIO | AUD35/36_A-A (harness A 5067954) X936F-4/18 → Body Controller Left X031-36/35: **no option code, i.e. in all cars**; passed through Body Controller Left to X033A-30/29 | AUD35/36_B-A (harness D 3067957): PAUDIO |
| Front right tweeter X575 | AUD37/38_A-B → X051-19/35: LHD && PAUDIO | passed through Body Controller Right to X053A-31/32 | AUD37/38_B-A (harness P 3067963), colours WH/RD: PAUDIO |
| Headliner left X569 | AUD39/40-D → X936M-5/19: LHD && PAUDIO | AUD39/40-C (A) X936F → X981M-3/4: PAUDIO | AUD39/40-A (headliner harness K 2067970): PAUDIO |
| Headliner right X579 | AUD43/44-D → X936M-11/23: LHD && PAUDIO | AUD43/44-C (A) → X981M-5/6: PAUDIO | AUD43/44-A (K): PAUDIO |

Junction X936: Yazaki 7286-1918-90 / 7287-1918-90, colour **blue** (BU).

## Full cavity list of X936F

The original version of the guides warned about only some of the neighbouring wires. This is the complete list from the connector reference (functions taken from the mating half X936M where X936F has no name).

| Cavity | Colour | mm² | Function |
|---|---|---|---|
| 1 / 15 | RD / WH | 2.00 | front left door woofer − / + |
| 2, 6, 8, 9, 16, 21 | RD, GY, YE, BN, GN, VT | 0.35 | accelerator pedal sensor |
| 3 | TN | 0.35 | brake switch |
| **4 / 18** | **BK / VT** | **0.50** | **front left tweeter + / −** |
| 5 / 19 | GN / GY | 0.50 | headliner speaker left + / − |
| 7 / 20 | WH / BU | 0.35 | CAN high / low |
| 10 / 22 | YE/LTBU / YE | 0.35 | private CAN + / − |
| 11 / 23 | WH / BN | 0.50 | headliner speaker right + / − |
| 12 / 24 | VT / GN | 0.35 | A2B audio data + / − |
| 13 | TN | 0.35 | charge port latch enable |
| 14 / 26 | RD / BK | 0.50 | rear door left + / − |
| 17 | YE | 0.35 | charge port fault |
| 25 | WH | 0.35 | crash notification from the restraint control module |

The connector grid has two rows of 14 positions. Cavities 4 and 18 sit above each other in column 4; cavity 21 is in the same row as 18, column 8.

## Comparison with EVOffer variant C (read directly)

https://evoffer.gitbook.io/evoffer-installation-guide/model-3/speaker-activation-wire-variant-c(.md)
- Table: "2021/11 - 2022/05, Shanghai: Tweeters true, A-pillar Speakers true, Rear-shelf Speakers true; User need to install the rear-shelf speakers; Tap wires below A-pillar". Fremont 2022/06+: "Placeholder for rear-shelf speakers is cancelled".
- Step 1: "Disconnect the two connectors located at the bottom right [of the MCU] and connect our Y connecting pairs" → Y-tap at X171/X175.
- Step 2 (right tweeter): "Find the red and white wires" in the outermost connector below the A-pillar → matches AUD37_B-A WH / AUD38_B-A RD at X053A-31/32.
- Step 3 (A-pillar + left tweeter): "Locate the blue connector … connect our Y connecting pair" → matches the blue junction X936.
- Optional packing list: "Subwoofer Output Wire", "Rear-shelf Speaker * 2".

Conclusion (inference): in real Shanghai SOP7 cars the speaker-side wires (harnesses A, D, P, K) appear to be physically present although the schematic marks some of them PAUDIO. Only the MCU-side section in harness B is missing, and those MCU pins are already used in the base car by the woofers and rear doors. The guides therefore require a resistance measurement before anything is tapped.

## Not reachable

teslamotorsclub.com, tff-forum.de and www.tesla.com/ownersmanual answered 403 (bot protection); forums.tesla.com was unreachable (502). Not circumvented.
