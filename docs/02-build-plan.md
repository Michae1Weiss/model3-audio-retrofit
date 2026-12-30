# Build plan: better sound for a Model 3 SR+ (Shanghai, Ryzen, built in April 2022)

> **Status: desk research, never carried out on a car.** Nobody has built or tested this plan.
>
> **Parts of it take place next to high-voltage components** (step 2, proving the power is off; step 9, the 12 V stud on the high-voltage battery housing). Have a workshop with high-voltage qualification do these parts unless you are trained for them.

Written 2026-12-09, corrected 2026-12-30 (see [CHANGELOG](../CHANGELOG.md)). This plan builds on the [research report](01-research-report.md). Part numbers, connector pins and torques come from Tesla's service documents and the manufacturers' manuals, linked in place. Estimates are marked "estimated". Prices are as of 2026-12-09.

**Recommended order (changed 2026-12-30):** amplifier with the plug-in harness first, on the seven speakers that play today. Tweeters or subwoofer only later, if something is still missing. Reasons: [options compared](04-options-compared.md).

> **Tweeter steps on hold.** The left tweeter probably already plays warning sounds from the left body controller ([options compared, section 5](04-options-compared.md#5-the-left-tweeter-is-probably-not-silent)). Skip everything marked "stage 2" until this is measured.

---

## 1. Result at a glance

| Question | Decision |
|---|---|
| What goes into the car? | One amplifier with a built-in sound processor (DSP), the **MATCH UP 10DSP MK2** (or a used first version, section 4.1), and the plug-in harness **MATCH PP-TES 1.7B Ryzen**. Optional: a **Steg MT9 subwoofer** |
| Where to buy? | Without subwoofer: amplifier and harness separately (EUR 1,049 + 129). With subwoofer: as the complete set **"Tesla Model 3 SR soundPLUS"** from CarHifi-Store Bünde, option **chipset: AMD**, EUR 1,649. It contains the amplifier with a basic Tesla setup, harness, subwoofer and door damping |
| Amplifier location | passenger footwell, on the side wall of the centre console |
| Subwoofer location | right side of the boot, where the Long Range subwoofer sits, hidden behind the trim |
| Power source | 12 V output of the DC/DC converter under the rear seat, through a 50 A fuse and a 10 mm² cable |
| The 7 speakers that play today | stay in place; each gets its own amplifier channel with roughly three times the power |
| The 2 tweeters in the mirror triangles | **on hold** until the left one is measured; the crossover in section 4.4 is the design from before that finding |
| The 2 round speakers at the top of the A-pillar | **stay off**, see section 4.5 |
| Parcel shelf | **not retrofitted**, see section 4.6 |
| Pedestrian warning speaker | stays untouched on the car computer (legally required) |
| Total cost | without subwoofer about EUR 1,270 including small parts, without tools and soft start (about EUR 500 plus shipping with a used UP 10DSP at EUR 265); with subwoofer set about EUR 1,900 to 2,000 including tools |
| Time (estimated) | stage 1: a full day; stage 2: one to two hours on top; tuning: one hour; door damping later: three to four hours |

**What to expect:** bass down to about 30 Hz, more headroom before distortion, clearer treble from the tweeters, and a sound stage set up for the driver's seat.

**What stays the same:** volume, source, balance, fader and Tesla's tone controls work as before. The car's software is not changed, so there is no subwoofer control in Tesla's menu; the bass level is set once on a laptop.

**Limit of the plug-in set:** for Ryzen SR cars exactly one plug-in set was found, and it has ten channels. The dealer states: "wir können keine inaktiven Lautsprecher damit betreiben oder aktivieren" [we cannot use it to drive or activate inactive speakers] ([Bünde, FAQ of 2025-12-23](https://www.carhifi-store-buende.de/tesla-model-3-sr-soundplus)). This plan therefore connects the tweeters separately.

---

## 2. Terms

**Amplifier.** Turns a weak music signal into one strong enough to move a speaker cone. The car computer contains a small one: 8 channels of about 22 W. The new one has 10 channels of 65 to 125 W.

**Channel.** One amplifier output with two wires (plus and minus). A separate channel means separate volume, tone and delay.

**DSP (digital signal processor).** A small computer for sound, here built into the amplifier. It does four things:
1. It **distributes the notes**: bass to the subwoofer, midrange to the small speakers. A **high-pass** passes only notes above a limit, a **low-pass** only notes below it.
2. It **delays** nearby speakers by fractions of a millisecond so that the sound of all speakers reaches your ear at the same time.
3. It **equalises** individual frequencies.
4. It **limits** the power per channel.

It is set up with a laptop over USB-C and the free DSP PC-Tool software.

**Ohm (Ω).** The electrical resistance of a speaker. The lower it is, the more current flows. Each amplifier channel has a lower limit: for the UP 10DSP MK2 3 Ω on channels A to H and 2 Ω on I and J.

**Watt (W) and decibel (dB).** Watt is power. Decibel is a ratio: +3 dB is twice the power, +10 dB sounds about twice as loud.

**T-harness.** An adapter cable with original connectors at both ends. The signal runs: car computer, T-harness, new amplifier, T-harness, original wiring, speaker. Nothing is cut.

**Y-cable.** Splits one signal to two speakers in parallel on one channel, which can roughly halve the resistance (section 4.4). Cheap activation harnesses work this way.

**Posi-Tap.** A screw-on tap. A needle pierces the insulation of a wire from the side. The wire is not cut; a pinhole remains.

**Capacitor.** Passes high notes and blocks low ones and DC.

**Fuse.** Melts when too much current flows and prevents a cable fire. It belongs as close to the power source as possible.

**Ground.** In a car, the body is the minus pole.

---

## 3. Signal path today and after the conversion

```
TODAY (base audio, according to Tesla's SOP7 schematic)
Car computer (8 channels of about 22 W)
 ├─ centre (midrange + tweeter)  ├─ dash L        ├─ dash R
 ├─ door woofer L                ├─ door woofer R
 ├─ rear door L                  ├─ rear door R
 └─ pedestrian warning speaker
 silent:  tweeters L/R (mirror triangle), headliner L/R (top of the A-pillar)
 missing: parcel shelf, subwoofer

AFTER THE CONVERSION
Car computer ──T-harness──► UP 10DSP MK2 (DSP + 10 channels)
                              ├─ 7 channels ─T-harness─► today's 7 speakers
                              │    └─ one crossover each on dash L and R
                              │       ─► tweeters L and R (newly active)
                              ├─ channels I + J ─5 m cable─► Steg MT9 subwoofer
                              └─ channel H: unused
Car computer ── pedestrian warning speaker (looped through, unchanged)
```

Many subwoofer solutions tap only the rear speakers. According to owner reports, deep bass is missing there and the fader changes the bass. This plan takes **all seven** music channels directly from the car computer. The DSP takes the bass from the front door woofer channels, the only ones that carry real bass in the base car and that the fader does not affect (evidence: [electrical notes](../research/04-electrical.md)).

---

## 4. Decisions and reasons

### 4.1 Amplifier: MATCH UP 10DSP MK2

- It is the only amplifier found with a plug-in harness for Ryzen cars with base audio. Gladen fits only up to 02/2022 without AMD ([Gladen](https://www.gladen.com/de/soundup/soundup-tesla)). No Ryzen evidence was found for Tesland and Hansshow amplifiers.
- Its inputs accept Tesla's speaker signal directly: 4 to 16 V input range; Tesla's channels deliver at most about 9 to 10 V, calculated from the amplifier chip data ([UP 10DSP MK2 manual](https://www.audiotec-fischer.de/media/pdf/27/6f/77/UP-10DSP-MK2_Manual_23-03-2026.pdf), p. 38).
- Its inputs load Tesla's outputs with 9 to 33 Ω, so the car computer should still see a connected speaker ("ADEP.3" circuit). Tesla's amplifier chips treat 1.3 to 30 Ω as a normal load ([TDA7803A datasheet](https://github.com/doitaljosh/tesla-model3-premium-amp-re/blob/experimental/datasheets/tda7803a.pdf), used as a proxy).
- It switches on when music arrives and goes to power save after 60 s of silence. No switch-on wire is needed (manual pp. 27 and 35).
- It has a compatibility mode for this type of output stage ("ADEP.3 SB compatibility mode", on by default; manual p. 35).

**The first version (UP 10DSP, M111003, also called MK1) works too and is much cheaper used.** One was offered for EUR 265 in December 2026.

| | UP 10DSP (MK1) | UP 10DSP MK2 |
|---|---|---|
| Harness PP-TES 1.7B Ryzen | [listed as compatible](https://www.audiotec-fischer.de/en/match/adaptors-harnesses/pp-tes-1-7b-ryzen) | listed as compatible |
| Power, channels A to H | [8 × 65 W at 4 Ω](https://www.audiotec-fischer.de/en/match/amplifiers/up-10dsp) | [8 × 65 W at 4 Ω](https://www.audiotec-fischer.de/en/match/amplifiers/up-10dsp-mk2) |
| Inputs | 9 to 33 Ω, ADEP.3, 4 to 16 V | the same |
| Supply voltage | 10.5 to 18 V | 10.5 to 18 V |
| Lowest speaker impedance, A to H | product page 3 Ω, [printed manual](https://www.audiotec-fischer.de/media/pdf/1c/1e/ef/BA_UP-10DSP_148x210mm_20-07-2021_Web.pdf) 4 Ω | 3 Ω, at least 3.0 Ω DC |
| [DSP PC-Tool 6](https://www.audiotec-fischer.de/en/tools/dsp-pc-tool/download-6) | supported | supported |
| USB | mini-USB | USB-C |

- The contradiction about the speaker impedance is the only disadvantage found. According to the manual, the amplifier's protection switches on below the limit.
- Do not buy the "24V Edition" (M111005) by mistake: it is made for trucks and buses.
- A used amplifier often comes with a harness for another car. The Tesla harness (EUR 129) is still needed.

### 4.2 Harness: MATCH PP-TES 1.7B Ryzen

**The fit for this car is plausible but not confirmed.** Settle it before spending EUR 1,649.

In favour:
- Audiotec Fischer lists it for Ryzen cars with the standard sound system ([AF](https://www.audiotec-fischer.de/en/match/adaptors-harnesses/pp-tes-1-7b-ryzen)), and Bünde sells it as the AMD option.
- Tesla's schematic prog-187 covers Shanghai cars from 2021-11-12 to 2023-08-31 and shows the same two audio connectors on the car computer for the whole period: **X171** (white, Sumitomo 6098-6203, 16-way) and **X175** (black, Hirose GT25-16DS-HU, 16-way) ([connector list](https://service.tesla.com/docs/Model3/ElectricalReference/prog-187/interactive/json/connector_reference_export.json)).
- Audiotec Fischer gives "MY 3/2022 to 9/2023". This car was built in April 2022 and is inside that range.
- An owner reports a finished installation with this harness in an SR+ built in January 2022 ([TFF](https://tff-forum.de/t/soundsystem-sr-upgrade/78194/1905)).

Against, or open:
- The description lists only **one** 16-pin Tesla plug and jack, while the seven music channels are spread over **two** connectors. The [product photo](https://www.audiotec-fischer.de/en/match/adaptors-harnesses/pp-tes-1-7b-ryzen) shows **two pairs with 16 positions each**, of different sizes, which matches the car. The [Intel version](https://www.audiotec-fischer.de/en/match/adaptors-harnesses/pp-tes-1-7b) shows only one pair, so the text was probably copied from there. Remaining doubt: the same photo is used for the Highland harness, and both pairs are white while X175 in the car is black.
- X175 also carries CAN, radio, microphone (A2B) and pedestrian warning wires. The harness must pass all 14 used positions through. The photo does not show this.

Step 0 checks the car's connectors. When the set arrives, compare its plugs with that photo **before** installing or opening anything that would prevent a return.

**Do not buy** the article "PP-TES1.7B T-Kabelsatz Tesla Model 3 SR" from ars24 (EAN 4057204652937). It is labelled "AMD" there, but according to the manufacturer and Bünde it is the Intel version.

### 4.3 Subwoofer: Steg MT9 instead of the Long Range factory subwoofer

| | Steg MT9 | Long Range factory subwoofer |
|---|---|---|
| Location | factory position on the right of the boot, "unsichtbar im rechten Seitenteil" [invisible in the right side panel], on existing mounting points ([Bünde](https://www.carhifi-store-buende.de/steg-mt9-tesla-model-3-subwoofer)) | same position, but needs the Long Range trim with grille (1097005-00-M) |
| Voice coils | 2 × 2 Ω | 2 × 4 Ω |
| Power on channels I + J | 2 × 125 W = **250 W** (its rating) | 2 × 75 W = 150 W |
| Connection | bare cable ends | needs the mating connector X600 (Sumitomo 6098-5680 with special contacts), not found for sale separately |
| Low end | resonance 30 Hz according to the dealer [masori.de](https://masori.de/en/products/steg-mt9-tesla-subwoofer) (search extract only) | measured in a Long Range: "basically nothing at all below 30 Hz", hump at 40 to 60 Hz ([Llado, part 2](https://www.travisllado.com/2019/01/tesla-model-3-stereo-part-2-audio.html)) |
| Effort | included in the set, with a matching basic setup | used part (about EUR 150 to 250) plus trim plus the connector problem |

### 4.4 Tweeters (mirror triangle): through a crossover on the dash channel (on hold)

The set has only one free channel (H), and the harness does not bring it out. Connecting the tweeters directly in parallel does not work:

| Variant | Resistance at the channel | Verdict |
|---|---|---|
| dash 3 Ω alone | about 3 Ω | as today |
| dash 3 Ω + tweeter 4 Ω directly in parallel (Y-cable) | about 1.7 Ω at all notes | below the 3 Ω limit, protection may trip |
| dash + **tweeter through 8.2 µF and 1.5 Ω** | unchanged at about 3.7 Ω for bass and midrange (model); only around 10 kHz and above down to about 2.4 to 2.7 Ω | acceptable, see below |

Why the crossover is acceptable:
- The **DC resistance**, to which Audiotec Fischer refers its 3 Ω limit ("DC resistance min. 3.0 Ohms", manual p. 38), does not change. The capacitor blocks DC.
- Music carries only about one to three percent of its power above 10 kHz (estimated).
- The tweeter receives only notes from about 5 to 6 kHz upwards and plays about 2 dB quieter because of the resistor.
- Worst case: a continuous 10 kHz tone with the channel limited to the 33 W of the dash speaker puts 14 W into the tweeter. It is rated 25 W ([TeslaTap](https://teslatap.com/articles/audio-systems-for-the-model-3/)). With music it stays below 1 to 2 W (estimated).
- Tesla does the same in the centre speaker: midrange and tweeter share a channel, with a capacitor in front of the tweeter.

The calculation uses typical values for 4-inch and 1-inch speakers because Tesla publishes no data. Script: [`calculations/build_plan.py`](../calculations/build_plan.py).

The wires to both tweeters are very likely present: EVOffer connects to them for exactly this build phase ("Model 3 RWD (Shanghai) - 2021-11-12 to 2023-08-31", [EVOffer variant C](https://evoffer.gitbook.io/evoffer-installation-guide/model-3/speaker-activation-wire-variant-c)). The resistance is measured first (step 7).

### 4.5 Round speakers at the top of the A-pillar (Tesla: "headliner"): stay off

- They are listed as "HD effects" speakers rated **2 W** ([TeslaTap](https://teslatap.com/articles/audio-systems-for-the-model-3/)). This may be a typo, but it has not been disproved. On a 33 W channel they could be destroyed at high volume.
- In the Long Range they play only with "Immersive Sound" and receive a separately computed signal ([TeslaTap](https://teslatap.com/articles/audio-systems-for-the-model-3/)). This car computer does not deliver it and the DSP cannot create it.
- A third speaker on the dash channel would push the resistance to about 2 Ω.

### 4.6 Parcel shelf: not retrofitted

- **No free channel.** Two 3 Ω speakers in parallel give 1.5 Ω, below both limits. In series (6 Ω) it would work only in mono and with rewiring.
- **No wiring.** According to Tesla, the parcel shelf wires in connector X970 behind the right C-pillar exist only in the premium car. In the base car X970 carries only the third brake light ([Tesla service notes](../research/02-tesla-service-docs.md)).
- **Mounting uncertain.** EVOffer contradicts itself: its product page says for China-built cars after 06/2021 "The rear-shelf speaker placeholder has been cancelled", while its variant C guide lists Shanghai cars from 2021-11 to 2022-05 as retrofittable. In this car the shelf is empty; whether a mount exists was not checked.
- **Little gain for the driver.** Rear speakers pull the sound stage backwards.
- **A lot of work.** Both C-pillar trims would have to come out, and Tesla then requires new seat belt bolts at 30 Nm.

### 4.7 Power: 12 V output of the DC/DC converter under the rear seat

- Audiotec Fischer names exactly this point: "Power supply: 12V connection available under the rear seat at the DC/DC charger" ([AF](https://www.audiotec-fischer.de/en/match/adaptors-harnesses/pp-tes-1-7b-ryzen)). Bünde also connects there ("Stromversorgung (Sitzbank hinten)" [power supply (rear bench)]).
- A cable from the low-voltage battery at the front would have to pass through the bulkhead, and Tesla names no free grommet.
- The connection is a threaded stud. According to Tesla: always a new nut (Tesla 1523698-00-A), **9 Nm**, 13 mm 12-point deep socket ([Tesla, Ancillary Bay Cover](https://service.tesla.com/docs/Model3/ServiceManual/en-us/GUID-017968F4-03ED-4FA3-A27B-9757E74CD897.html)).
- **Safety limit:** the stud itself carries only low voltage, but it sits directly on the housing of the high-voltage battery. Only the cap over the 12 V connection is removed. Never the high-voltage cap, never anything orange, and no drilling under the rear seat.

**Soft start.** Two owners run this type of amplifier without one and see no errors; the closest build log needed one ([note 10](../research/10-forums-and-build-logs.md)). The bench test decides. Design in section 5.5.

### 4.8 Ground: ground bolt in the passenger footwell

Tesla bolts the ground strap of the right body harness to the body there: "bolt that attaches the electrical harness ground strap to the body in the passenger footwell area", **8 Nm**, bolt replaced ([Tesla, Harness, Body, RH](https://service.tesla.com/docs/Model3/ServiceManual/en-us/GUID-4FAFAB2E-0425-4682-B665-CAA539ADB3FF.html)). It is about 0.5 m from the amplifier. Audiotec Fischer requires a bare body point and the same cross-section as the plus cable (manual pp. 27 to 28).

### 4.9 Pedestrian warning speaker stays on the car computer

It is on channel AMP3_4 (X175, cavities 4/3) and is mandatory. The harness is sold for the "Standard 7-Kanal System" [standard 7-channel system], so it presumably only loops this channel through; this is not documented. Step 13 checks that it still sounds.

---

## 5. Calculations

### 5.1 Channel plan and power

Power today: Tesla's amplifier chip TDA7802 (documented for Intel cars, presumably similar in the Ryzen) delivers about 22 W into 4 Ω at 1 % distortion. The UP 10DSP MK2 delivers 65 W, which is **+4.7 dB** or almost three times the power.

| Speaker | Tesla channel | Car connector, cavities (+/−), colours | Ω | Rating | Today | After | DSP limit |
|---|---|---|---|---|---|---|---|
| Centre (midrange + tweeter) | AMP2_4 | X171-2/1, RD/GN | 3 | 33 W | ~22 W | one of A to G | output at most −4 dB |
| Dash L (+ tweeter L via crossover) | AMP3_1 | X175-9/10, YE/VT | 3 | 33 W | ~22 W | one of A to G | −4 dB |
| Dash R (+ tweeter R via crossover) | AMP3_3 | X175-14/13, TN/BK | 3 | 33 W | ~22 W | one of A to G | −4 dB |
| Door woofer L (8 inch) | AMP2_2 | X171-3/4, WH/RD | 4 | 80 W | ~22 W | one of A to G, 65 W | 0 dB |
| Door woofer R (8 inch) | AMP2_1 | X171-6/5, TN/RD | 4 | 80 W | ~22 W | one of A to G, 65 W | 0 dB |
| Rear door L | AMP3_2 | X175-7/8, RD/GY | 3 | 33 W | ~22 W | one of A to G | −4 dB |
| Rear door R | AMP2_3 | X171-7/8, WH/GN | 3 | 33 W | ~22 W | one of A to G | −4 dB |
| Steg MT9 subwoofer | new | 5 m cable from the set | 2 + 2 | 250 W | none | I + J, 2 × 125 W | 0 dB |
| Pedestrian warning | AMP3_4 | X175-4/3, WH/BU | 4 | 25 W | unchanged | stays on the car computer | none |

Source for cavities and colours: [Tesla connector list prog-187](https://service.tesla.com/docs/Model3/ElectricalReference/prog-187/interactive/json/connector_reference_export.json). Audiotec Fischer does not publish which of the channels A to G drives which speaker; step 12 finds out.

Why −4 dB: a channel delivers 65 W into 4 Ω, i.e. 16.1 V. Into 3 Ω that becomes up to 86 W, while the 4-inch speakers are rated 33 W. 10 × log(33/86) = −4.2 dB. Set the output to −4 dB or lower.

### 5.2 Tweeter crossover

| Component per side | Value | Reason |
|---|---|---|
| Capacitor | 8.2 µF, film (MKP), at least 100 V | high-pass from about 5 to 6 kHz, blocks DC and bass |
| Resistor | 1.5 Ω, 10 W, ceramic or wirewound | tweeter about 2 dB quieter, more margin |
| Cable | 2 × 0.75 mm² speaker cable | left about 1.6 m, right about 0.6 m |

Result (channel limited to 33 W into 3 Ω): the channel does not fall below about 2.4 Ω, and only around 10 kHz and above. In the worst case the tweeter gets 14 W of its 25 W rating.

### 5.3 Current, fuse, cable

| Quantity | Value | Calculation |
|---|---|---|
| Peak current | about 49 A | (2 × 65 W + 5 × 33 W + 250 W) / 0.8 efficiency / 14 V |
| Loud music, average | about 6 to 7 A | about one eighth of peak power plus 0.5 A idle |
| Amplifier limit | 60 A, internally fused 2 × 25 A | manual p. 38 |
| Main fuse | **50 A**, MIDI or Mini-ANL, at most 30 cm from the stud | manual p. 27: "no more than 12 inches (30 cm)" |
| Plus cable | **10 mm²**, about 2.2 m | manual: 6 to 10 mm² above 1 m length |
| Ground cable | **10 mm²**, about 0.6 m | manual: same cross-section as plus |
| Voltage drop | 0.05 V at 10 A, 0.25 V at 50 A | 0.0178 Ω mm²/m × 2.8 m / 10 mm² = 5 mΩ |
| Heat in the cable | 0.5 W at 10 A | uncritical |

The 50 A fuse protects the 10 mm² cable. The calculated full-power peak (49 A) is just below its rating; average current with music is far below it.

### 5.4 Delays for the driver's seat

Formula: delay = (largest distance − distance) / 343 m/s. Measure the distances with a tape from the driver's headrest at ear height to the centre of each speaker. Example with estimated distances:

| Speaker | Distance (estimated) | Delay |
|---|---|---|
| Tweeter L | 0.70 m | (shares the dash L channel) |
| Door woofer L | 0.80 m | 4.66 ms |
| Dash L | 0.85 m | 4.52 ms |
| Centre | 0.95 m | 4.23 ms |
| Rear door L | 1.10 m | 3.79 ms |
| Dash R | 1.30 m | 3.21 ms |
| Door woofer R | 1.40 m | 2.92 ms |
| Rear door R | 1.50 m | 2.62 ms |
| Subwoofer | 2.40 m | 0 ms |

Enter the measured distances in the DSP PC-Tool. If the Bünde setup already contains delays, compare them with your measurements.

### 5.5 Soft start (only if the bench test or the car shows it is needed)

According to the build log, the car switches the 12 V output off when it sleeps. At every wake-up the empty capacitors in the amplifier then draw a surge that the car can take for a fault. A resistor limits the surge; a relay bypasses it once the capacitors are full.

![Power surge with and without a soft start](img/soft_start.png)

```
12 V stud ─ main fuse 50 A ─┬─ fuse 3 A slow ─ thermal cutoff ─ resistor 1 Ω, 100 W ─┬─ amplifier +
                            └─ relay (closes 0.5 s after the 12 V socket turns on) ──┘
```

| Part | Value | Reason |
|---|---|---|
| Resistor | **1 Ω, 100 W**, aluminium housing on a metal plate | surge about 15 A instead of up to about 500 A in the model. The build log uses the same value without errors. Larger values cause a second, bigger surge if the relay closes while the amplifier is already awake: 31 A at 2.2 Ω, 67 A at 4.7 Ω |
| Relay | DC type, at least 80 A, low voltage drop | carries the full amplifier current |
| Delay | 0.5 s after the 12 V socket circuit (X930) turns on | capacitors are 99 % full after 0.05 s (10 mF) to 0.1 s (22 mF) |
| Fuse in the resistor branch | 3 A slow, melting value (I²t) at least 13 A²s | five times the calculated pulse of 2.6 A²s. If the amplifier shorts, the resistor would otherwise heat with 240 W |
| Thermal cutoff | about 100 °C, on the resistor | second protection if the relay does not close |

Not known: the capacitance of the amplifier (assumed 10 mF) and the surge the car accepts. Without a resistor the model gives an upper limit because its supply never sags. Script: [`soft_start.py`](../calculations/soft_start.py), [results](../calculations/soft_start_results.txt); an ngspice circuit agrees within about 1 %.

---

## 6. Shopping list

| # | Part | Source / number | Price |
|---|---|---|---|
| 1 | **Tesla Model 3 SR soundPLUS**, option **chipset: AMD** (UP 10DSP MK2 with vehicle setup, PP-TES 1.7B Ryzen, Steg MT9, door damping) | CarHifi-Store Bünde, CHS15031 | EUR 1,649 |
| 2 | Power cable 10 mm²: red 3 m, black 1 m | car audio trade | about EUR 25 |
| 3 | MIDI (or Mini-ANL) fuse holder + 50 A fuse + 1 spare | car audio trade | about EUR 15 |
| 4 | Ring terminals 10 mm²: 1 × M8 (DC/DC stud), 1 × M6 (ground) | car audio trade | about EUR 8 |
| 5 | Heat-shrink tubing, 10 mm corrugated conduit (2 m), fabric tape, cable ties | hardware store | about EUR 15 |
| 6 | New nut for the DC/DC stud: Tesla 1523698-00-A | Tesla part | about EUR 2 |
| 7 | New bolt for the footwell ground point: same length and thread as the old one, grade 8.8 | bolt supplier | about EUR 1 |
| 8 | Bracket for the right rear seat bolster: Tesla 1111033-00-E "Second Row Bolster Clip" (single use) | Tesla part | about EUR 5 |
| 9 | Interior trim clip set Model 3 (incl. Tesla 1117701-00-A for the lower A-pillar) | Tesla part or clip set | about EUR 15 |
| 10 | **Stage 2:** see section 3 of the [tweeter guide](03-tweeter-guide.md) | SoundImports, car audio trade | about EUR 35 plus Posi-Taps |

**Do not buy:** the Long Range parcel shelf, activation harnesses (EVOffer, Tesland), the Long Range subwoofer, the ars24 article "PP-TES1.7B" (Intel).

Parts total: about EUR 1,770. With the tools from section 7: about EUR 1,900 to 2,000.

---

## 7. Tools

- Plastic trim levers (Bünde CHS13503, EUR 29) and Torx drivers T10 to T30 (CHS13504, EUR 13)
- 1/4-inch torque wrench, about 2 to 25 Nm (for 5.4 / 8 / 9 Nm)
- 13 mm 12-point deep socket (1/4 inch), 10 mm socket, extension
- Crimping tool for 10 mm² ring terminals, small crimping tool for ferrules
- Multimeter with resistance and DC voltage ranges, two back-probe needle tips
- Side cutter, wire stripper, heat gun
- Safety glasses (Tesla requires them for the seat bolster)
- Laptop with **DSP PC-Tool version 6 or later** ([download](https://www.audiotec-fischer.de/en/tools/dsp-pc-tool/download-6)); the USB-C cable comes with the amplifier
- Phone camera: take a photo before releasing anything
- A second person helps with the rear seat and the wiring

---

## 8. What goes where

| Part | Location | How |
|---|---|---|
| UP 10DSP MK2 amplifier | passenger footwell, side wall of the centre console, where the 1.0 m T-harness reaches comfortably | with the supplied mounting plates and short screws (max. 10 mm) into the plastic wall; check behind it for wiring first. Keep the heat sink clear. It must not move under hard braking |
| T-harness | between the car computer and the car connectors X171 (white) and X175 (black), bottom right of the computer behind the footwell cover | click the connectors in, secure with cable ties |
| Main fuse | under the rear seat cushion, at most 30 cm from the 12 V stud | cable ties on an existing harness; no screws, no drilling |
| Plus cable 10 mm² | stud, under the seat cushion to the right, along the factory harness in the right sill to the front, under the lower A-pillar trim, footwell, amplifier | in conduit, protected from metal edges |
| Ground cable 10 mm² | amplifier to the ground strap bolt in the passenger footwell | do not grind the paint; it is a Tesla ground point |
| Subwoofer cable (5 m, in the set) | amplifier, right sill (preferably on the other side of the harness from the plus cable), behind the rear seat bolster, right side of the boot | lay excess length in loops side by side, not coiled |
| Steg MT9 subwoofer | right side of the boot, behind the side trim, on the existing mounting points | Tesla tightens the factory subwoofer there with 5.4 Nm; no more |
| Tweeter cable right | from X175 (car computer) to the door connector X053A at the right body controller, upper right of the footwell | crossover in the plus wire, about 0.6 m |
| Tweeter cable left | from X175 along the right sill to the blue 26-way connector X936, directly in front of the B-pillar base (lower of two stacked connectors) | crossover in the plus wire, about 1.6 m |

Locations from Tesla's location images (prog-187, `locations/X171.jpg`, `X175.jpg`, `X936M.jpg`, `X053A.jpg`), see [Tesla service notes](../research/02-tesla-service-docs.md).

---

## 9. Procedure

Tesla often describes only the left side; on the right, work mirror-inverted.

### Step 0: check before ordering (15 minutes)

1. On the touchscreen: **Controls > Software > Additional Vehicle Information** must show "AMD Ryzen". According to Tesla it also shows the low-voltage battery type ([Tesla](https://service.tesla.com/docs/Model3/ServiceManual/en-us/GUID-A457202A-D5B8-4DAD-A374-C91A41A7B4F5.html)). Expected: lithium-ion.
2. Pull off the clipped passenger footwell cover carefully; unplug footwell light and emergency speaker at the connector, not the wire ([Tesla](https://service.tesla.com/docs/Model3/ServiceManual/en-us/GUID-B1021D27-F10C-490E-B5DE-FC92351E561D.html)).
3. Bottom right of the car computer: is there one **white 16-way** and one **black 16-way** connector? Take a photo; it is needed to compare with the delivered harness (section 4.2). If the connectors look different, do not order.
4. Refit the cover.

### Step 1: order and prepare (at home)

1. Order Bünde soundPLUS with **chipset AMD** and the small parts from section 6.
2. Install the DSP PC-Tool on the laptop **before** connecting the amplifier for the first time (manual p. 28).
3. Check the contents: amplifier, T-harness with Tesla connectors (**there must be two pairs, matching X171 and X175 on your photo; otherwise return the set**) and three Molex plugs, 5 m subwoofer cable, subwoofer, damping material.
4. Plus cable: crimp the M8 ring terminal to one end. Insert the fuse holder after at most 25 cm, **without a fuse**. The other end goes into the amplifier's power plug **without a ferrule**: the manufacturer advises against one there, and 10 mm² with a ferrule did not fit ([TFF](https://tff-forum.de/t/soundsystem-sr-upgrade/78194/1898)).
5. Ground cable: M6 ring terminal on one end, bare wire on the other.
6. Stage 2: build the two crossover cables as in step A of the [tweeter guide](03-tweeter-guide.md).

### Step 2: switch the low-voltage system off, and prove it

Carry out **step B of the [tweeter guide](03-tweeter-guide.md)** completely, including the voltage check. **Continue only when the DC passthrough reads below 1 V.** Part of this step is in the high-voltage area and is for trained persons only. The rear seat cushion is already out afterwards.

### Step 3: remove the trim

1. Steps C1 to C7 of the [tweeter guide](03-tweeter-guide.md), including safety glasses for the seat bolster.
2. Right side of the boot: remove floor trim, boot sill trim and upper garnish, release the clip of the right side trim, fold the trim back, unplug the boot light ([Tesla, Subwoofer](https://service.tesla.com/docs/Model3/ServiceManual/en-us/GUID-82C78C01-5334-4662-83F3-561F5DA4DD7D.html)).
3. Do **not** remove the rear C-pillar trims (they would require new seat belt bolts at 30 Nm).

Collect all clips and note the broken ones.

### Step 4: route the cables

1. **Plus cable** from the rear seat area to the passenger footwell (section 8). The end with ring terminal and fuse holder stays at the back and is **not** connected yet.
2. **Subwoofer cable** from the footwell to the right side of the boot, following the factory harness behind the seat bolster.
3. **Stage 2:** left tweeter cable from the footwell to the blue connector X936.
4. Tape everything to existing harnesses. No cable across a seat rail, belt buckle or sharp edge.

### Step 5: mount the amplifier, connect ground and power at the amplifier

1. Fix the amplifier to the console wall (section 8).
2. Ground cable: remove and discard the old bolt at the footwell ground point. Tesla's ground strap stays directly on the metal. Put the M6 ring terminal on top and tighten the **new bolt to 8 Nm**.
3. Plus and ground cable into the amplifier's power plug ("Power Input plug", A = +12 V, B = ground; manual p. 24), then plug it in. **The fuse is still out.**

### Step 6: connect the T-harness

1. Unplug **X171** (white) and **X175** (black) from the car computer: open the lock, pull on the housing, never on the wires.
2. **Stage 2 first:** while the connectors are in your hand, identify, measure and mark the wires at X175 as described in sections 4 and D of the tweeter guide.
3. Plug the T-harness onto the car computer and the car connectors into the T-harness. Every lock must click.
4. Plug the Molex connectors into the amplifier: 20-way "System Connector", 8-way "Highlevel Input E to H", 12-way "Speaker Output E to J".
5. Secure the cables so that no connector is under tension.

### Step 7: connect the tweeters (stage 2)

Follow sections 4, D, E and F of the [tweeter guide](03-tweeter-guide.md). The taps go onto the car-side wires of X175. With the T-harness fitted, X175 plugs into the T-harness instead of the car computer.

No wire of this circuit may touch ground or another channel. The outputs of Tesla and Audiotec Fischer are bridged: the minus wire carries signal too.

### Step 8: install the subwoofer

1. Steg MT9 into the right boot pocket on the existing mounting points, at most 5.4 Nm.
2. Channel **I** to voice coil 1 (plus to plus, minus to minus), channel **J** to voice coil 2. On the 12-way amplifier plug, cavities 36 (+) / 30 (−) are channel I and 35 (+) / 29 (−) channel J (manual p. 23). Both coils must have the same polarity; step 12.7 checks this.
3. Relieve the cable of strain, reconnect the boot light, leave the side trim open for now.

### Step 9: power at the DC/DC stud

**High-voltage area, trained persons only.** The low-voltage system must still read below 1 V.

1. Remove the cap over the **12 V** connection under the rear seat ("2nd row ancillary bay 12V cap"). The high-voltage cap next to it stays on.
2. Open the cover on the plus cable. Remove and discard the nut (13 mm, 12-point, deep).
3. Tesla's ring terminal stays at the bottom of the stud against its plastic anti-rotation feature. Put your M8 ring terminal on top.
4. New nut, **9 Nm**. It must sit fully on the thread. If the thread is too short, stop: remove your terminal, fit a new nut with 9 Nm (see section 13).
5. Close cover and cap without trapping the cable.
6. Fix the fuse holder to a harness, at most 30 cm from the stud. **Now insert the 50 A fuse.**

### Step 10: restore the power

1. First reconnect boot light, footwell light and emergency speaker. Without the emergency speaker the car reports an eCall error ([TFF](https://tff-forum.de/t/soundsystem-sr-upgrade/78194/764)).
2. Then follow step G1 of the [tweeter guide](03-tweeter-guide.md) in that order (high voltage controller harness, foam cover, seat cushion, first responder loop, battery connector last).
3. Wake the car and check the screen for warnings. If a warning about reduced vehicle power appears, pull the fuse and read section 13.

### Step 11: first sound

1. Tesla's tone controls at 0, balance and fader centred, Immersive Sound **off**.
2. Low volume (3 of 11), play music. The amplifier's status LED is on and all speakers play. If one is silent, turn the volume down at once and check the connectors from step 6.

### Step 12: tuning on the laptop

1. Laptop to the amplifier by USB-C, amplifier on, start the DSP PC-Tool.
2. **Bünde setup:** if a vehicle setup is loaded, change only what is listed here. If it is locked, leave it.
3. **Find the channel assignment:** mute all outputs, play noise, enable one output at a time and note where it plays. H must stay silent.
4. **Input sensitivity** (only if the setup has not set it), manual pp. 28 to 29: outputs muted, Tesla volume about 10 of 11, play the test signal "IGS (Input Gain Setup)", raise the sensitivity until the clipping indicator turns red, then one step back.
5. **Check the protective settings**, whatever the setup contains:
   - Subwoofer (I and J, same signal): low-pass 80 Hz at 24 dB/octave; subsonic high-pass 25 Hz at 24 dB/octave; input = sum of door woofers L and R.
   - Door woofers: high-pass about 60 Hz, 12 dB/octave.
   - Dash L/R, centre, rear doors: high-pass at least 100 Hz; output level at most −4 dB (section 5.1).
6. **Delays:** enter the measured distances (section 5.4).
7. **Subwoofer polarity and phase:** mute channel J briefly. If the bass gets louder instead of quieter, one coil is reversed: power off (step 2) and swap plus and minus on channel J. Then, in the driver's seat, switch the phase between 0° and 180° and keep the setting with more bass between 60 and 90 Hz.
8. **Subwoofer level:** present but not booming. If speech on the radio sounds dull, it is too loud.
9. Save the setup in the amplifier and as a file.
10. Then listen to Tesla's Immersive levels Off/Standard/High and pick the best.

### Step 13: final check

1. **Pedestrian warning:** drive at walking pace on private ground with a second person standing safely to the side, who must hear the sound. If not, check X175 and the T-harness at once.
2. No warning on the screen, also after a test drive and after several sleep and wake cycles. Check that warning sounds and the eCall system work, and make a test call: does the other person hear an echo?
3. Raise the volume slowly: no scratching, the amplifier LED reports no protection.
4. **Standby current:** lock the car and walk away. After about 15 to 30 minutes, when the car sleeps, the amplifier LED must be off. With Sentry Mode on, the car stays awake.
5. Rattles? Tie the cables down again.

### Step 14: refit the trim

As in step H of the [tweeter guide](03-tweeter-guide.md), plus the boot trim.

### Step 15 (later): door damping

Apply the damping set to the front doors; the door panels have to come off for this. Do it only after stages 1 and 2 work.

---

## 10. Torques

| Connection | Torque | Note |
|---|---|---|
| Nut on the DC/DC 12 V stud | 9 Nm | new nut (Tesla 1523698-00-A), 13 mm 12-point |
| Ground bolt in the passenger footwell | 8 Nm | new bolt |
| Subwoofer to the body | 5.4 Nm | Tesla value for the factory subwoofer |
| Amplifier to the plastic wall | hand-tight | do not overtighten |

---

## 11. Removal

1. Power off and proven as in step 2.
2. Pull the fuse, remove the ring terminal from the stud, new nut, 9 Nm (trained persons only).
3. Remove the T-harness, plug the car connectors directly into the computer.
4. Unscrew the Posi-Taps, cover the pinholes with insulating tape.
5. Ground point: remove the ring terminal, new bolt, 8 Nm.
6. Remove subwoofer and cables.

The car is then back to factory function; the taped pinholes remain. Keep the box of the set.

---

## 12. Cost summary

| Item | Amount |
|---|---|
| soundPLUS (AMD) | EUR 1,649 |
| Power and small material | about EUR 65 |
| Tesla small parts (nut, bolt, bracket, clips) | about EUR 25 |
| Stage 2 tweeter parts | about EUR 35 plus Posi-Taps |
| Tools, if not available | about EUR 130 to 230 |
| **Total** | **about EUR 1,900 to 2,000** |

Not included: workshop cost for the high-voltage-area steps, which has not been researched. For comparison, Bünde installs the set for an additional EUR 549, without the tweeter stage. Bought separately (UP 10DSP MK2 at ars24 EUR 1,049, PP-TES 1.7B Ryzen EUR 129, Steg MT9 EUR 480) it costs EUR 1,658, without vehicle setup and damping. Stage 1 without subwoofer: EUR 1,049 + 129 + about 90 for small parts, about EUR 1,270. With a used UP 10DSP at EUR 265: about EUR 500 plus shipping.

---

## 13. Open points

| Point | Why it is open | What to do |
|---|---|---|
| Harness fit | build date and photo fit; not confirmed: housing shapes, and whether all 14 used positions of X175 are passed through (section 4.2) | step 0 before ordering, plug comparison on delivery, return the set if it does not match |
| Lowest allowed resistance | the MK2 manual requires at least 3.0 Ω DC on channels A to H (p. 38), the MK1 manual even 4 Ω; "3 Ω" speakers usually measure 2.3 to 3.0 Ω | ask Audiotec Fischer to confirm the harness with the factory speakers before ordering |
| Echo in phone calls | the DSP adds a delay that is not published; one forum member raised the question | test call in step 13 |
| Harness pinout | not published | step 12.3 finds it out |
| Amplifier chip in the Ryzen computer | no teardown found | ADEP.3 is built for Tesla outputs; step 13 would reveal faults |
| Room on the DC/DC stud for a second ring terminal | Tesla describes only its own cable; AF and Bünde use this point | if the thread is too short, stop (step 9.4). The alternative, a cable from the front battery through the bulkhead, is not planned out |
| Outside diameter of the tapped wires | Tesla does not publish it; PTA2022 needs 1.65 to 1.85 mm | seating test, step E3 of the tweeter guide |
| Exact data of the Tesla speakers | not published | crossover calculated with a margin (section 5.2) |
| Warning after connecting | reports contradict each other, also for this amplifier ([note 10](../research/10-forums-and-build-logs.md)) | pull the fuse, note the message, add the soft start (section 5.5) |
| Locked dealer setup | not documented | leave as is; the tweeters work anyway |
| Tesla warranty | third-party work on the electrical system | remove before workshop visits for electrical faults (section 11) |

---

## Sources

- Tesla Electrical Reference prog-187 (SOP7), connector list: https://service.tesla.com/docs/Model3/ElectricalReference/prog-187/interactive/json/connector_reference_export.json
- Tesla Service Manual Model 3 (2017 to 2023): 12V/LV Power [GUID-E11A35CC](https://service.tesla.com/docs/Model3/ServiceManual/en-us/GUID-E11A35CC-1803-41C5-87F0-D7868FA3E51F.html), Ancillary Bay Cover with 12 V nut [GUID-017968F4](https://service.tesla.com/docs/Model3/ServiceManual/en-us/GUID-017968F4-03ED-4FA3-A27B-9757E74CD897.html), Harness, Body, RH [GUID-4FAFAB2E](https://service.tesla.com/docs/Model3/ServiceManual/en-us/GUID-4FAFAB2E-0425-4682-B665-CAA539ADB3FF.html), Subwoofer [GUID-82C78C01](https://service.tesla.com/docs/Model3/ServiceManual/en-us/GUID-82C78C01-5334-4662-83F3-561F5DA4DD7D.html), Footwell Cover [GUID-B1021D27](https://service.tesla.com/docs/Model3/ServiceManual/en-us/GUID-B1021D27-F10C-490E-B5DE-FC92351E561D.html)
- Audiotec Fischer: [PP-TES 1.7B Ryzen](https://www.audiotec-fischer.de/en/match/adaptors-harnesses/pp-tes-1-7b-ryzen), [UP 10DSP MK2](https://www.audiotec-fischer.de/en/match/amplifiers/up-10dsp-mk2), [manual UP 10DSP MK2 (2026-03-23)](https://www.audiotec-fischer.de/media/pdf/27/6f/77/UP-10DSP-MK2_Manual_23-03-2026.pdf), [DSP PC-Tool 6](https://www.audiotec-fischer.de/en/tools/dsp-pc-tool/download-6)
- CarHifi-Store Bünde: [soundPLUS](https://www.carhifi-store-buende.de/tesla-model-3-sr-soundplus), [Steg MT9](https://www.carhifi-store-buende.de/steg-mt9-tesla-model-3-subwoofer), [PP-TES 1.7B Ryzen](https://www.carhifi-store-buende.de/match-pp-tes-1.7b-ryzen)
- EVOffer variant C: https://evoffer.gitbook.io/evoffer-installation-guide/model-3/speaker-activation-wire-variant-c and https://evoffer.com/product/model-3-sr-speaker-activation/
- TeslaTap, speaker data: https://teslatap.com/articles/audio-systems-for-the-model-3/
- Travis Llado, measurements in a Long Range: [part 2](https://www.travisllado.com/2019/01/tesla-model-3-stereo-part-2-audio.html), [part 5](https://www.travisllado.com/2019/03/tesla-model-3-stereo-part-5-power.html), [part 9](https://www.travisllado.com/2019/05/tesla-model-3-stereo-part-9-summary-and.html)
- doitaljosh, Tesla amplifier analysis and TDA7803A datasheet: https://github.com/doitaljosh/tesla-model3-premium-amp-re
- Gladen SoundUp Tesla (excludes AMD): https://www.gladen.com/de/soundup/soundup-tesla
- Own calculation: [`calculations/build_plan.py`](../calculations/build_plan.py), results in [`calculations/build_plan_results.txt`](../calculations/build_plan_results.txt)
