# Electrical notes for the build plan: Model 3 (2017 to 2023, pre-Highland): factory speakers, amp ICs, measured signals

Basis for the channel plan of an aftermarket DSP amplifier in an SR+ with base audio (+ LR parcel-shelf speakers, possibly the LR subwoofer).
Research date: 2026-12-09. Downloaded copies (datasheets, repo clone, Alpine PDF, Tesla connector JSON) are not included in the repository (copyright).

Legend: **[read directly]** = page/file read in full by me. **[search extract]** = only a search-engine extract of the URL (thread not readable; wording may be paraphrased). **[inference]** = my conclusion, not stated by a source.
Blocked / not circumvented: teslaownersonline.com (proof-of-work bot wall, then redirect to "tollbit" paywall), diymobileaudio.com (same bot wall), go-parts.com (HTTP 403), blogger.googleusercontent.com (Llado's images: proxy 403), stock-tesla.com, octopart, ti.com, vigue.me, hansshow.com (403). Llado's charts (speaker spec table, per-channel frequency response, volts-vs-volume) are images on the blocked host, so only his text is used.

---

## 0. Short version for the channel plan

| Item | Value | Confidence |
|---|---|---|
| Base-audio amp | inside the car computer (ICE/MCU), **8 BTL channels**, 2 × ST **TDA7802** (digital-input quad bridge, class AB / SB-I) | high for Intel-era cars; **unverified for Ryzen MCU3** |
| Base channel power | TDA7802: 4 × 28 W / 4 Ω @ 14.4 V, 10 % THD; max 4 × 72 W / 2 Ω ("max power" = square-wave/saturated per TDA7803A footnote [inference]). Sibling TDA7803A: 22 W/4 Ω @ 1 % THD, 37 W/2 Ω @ 1 % | datasheet |
| Max clean output voltage per Base channel | ≈ 9 to 10 V RMS differential (≈ 13 V peak, ≈ 26 V pp) at 14.4 V; both legs sit at ≈ Vs/2 DC | [inference] from 22 W/4 Ω |
| Factory speaker loads | 4" mids (dash L/R/center, rear doors, parcel shelf) **3 Ω**; 8" door woofer **4 Ω**; 1" tweeters **4 Ω**; 60 mm headliner "HD effects" **4 Ω**; sub **DVC 2 × 4 Ω**; pedestrian speaker 4 Ω | 3rd-party specs, consistent across sources |
| Rated speaker power | woofer 80 W, 4" mid 33 W, tweeter 25 W, headliner 2 W (sic), sub 2 × 80 W (160 W) | 3rd-party table |
| LR sub enclosure | ported, ≈ 21.5 L (0.76 ft³), port Ø 60 mm × ≈ 183 mm, Fb ≈ 42 Hz | forum measurement [search extract] |
| LR rear amp | A2B slave; ST TDA7802 (rear doors + parcel shelf) + ST FDA-series class D with **boost converter** (front door woofers + sub VC1 + sub VC2, each on its own channel) | high (board photo, I²C log); exact FDA part uncertain |
| Bass in Base car | only the **front door woofer channels** carry low bass (owners tap them for subs); rear doors reportedly get no low frequencies; dash speakers reportedly high-passed | owner reports [search extract], **no measured curves found** |
| T/S parameters (sub, woofer) | **not published anywhere I could find** | gap |

---

## 1. Speaker table per position

Tesla names and connectors from the Tesla connector reference JSON (SOP7, prog-187) **[read directly]**: https://service.tesla.com/docs/Model3/ElectricalReference/prog-187/interactive/json/connector_reference_export.json, `deviceName` values: "Speaker IP Center" (X595), "Speaker IP Left" (X566), "Speaker IP Right" (X576), "Speaker Front Left/Right Door Prem" (X567/X577, Yazaki 7283-6444-60, wire 1.5x0.8), "Speaker Front Left/Right Door Tweeter" (X565/X575), "Speaker Headliner Left/Right" (X569/X579), "Speaker Rear Left/Right Door" (X586/X591), "Speaker Parcel Shelf Left/Right" (X588/X593, AMP 1-1534113-1), "Speaker Subwoofer" (X600, Sumitomo 6098-5680, cavities "Speaker VoiceCoil1 P/N", "VoiceCoil2 P/N" → X561 "AudioSubVc1P/N" … of "Premium Amp Audio"), "Speaker Pedestrian Warning" (X602).
Channel assignment Base/Premium: see [01-sop7-schematics.md](01-sop7-schematics.md) (MCU channels AMP2_1…AMP3_4).

Main spec source, TeslaTap table **[read directly, via WebFetch; curl failed on TLS chain]** https://teslatap.com/articles/audio-systems-for-the-model-3/ :
> "| Sub-Woofer | 1109561-00-A | 8” (200 mm) | 2×40 ohm | 160 W |"
> "| Woofer | 1079744-00-E | 8” (200mm) | 4 ohm | 80 W |"
> "| Full-range | 1079742-00-A | 4” (100 mm) | 3 ohm | 33 W |"
> "| HD effects | 1088459-00-B | 2.5” (60 mm) | 4 ohm | 2 W |"
> "| Tweeter, Active | 1079741-00-A | 1” (25 mm) | 4 ohm | 25 W |"
> "| Tweeter, Passive | 1098737-00-B | 1” (25 mm) | 4 ohm | 25 W |"
TeslaTap caveat: "SR and SR+ believed to be accurate, info from other owners". "2×40 ohm" is almost certainly a typo for 2 × 4 Ω (see sub row).

| Position (Tesla name) | Size | Nominal Z | Rated P | Tesla PN (3rd-party) | Base = Premium part? | Driven by (Base / Premium) | T/S, notes |
|---|---|---|---|---|---|---|---|
| Center dash (Speaker IP Center, X595) | 4" (100 mm) full-range + 1" passive tweeter on the same 2-pin feed | mid 3 Ω, tweeter 4 Ω behind a capacitor | 33 W / 25 W | 1079742-00-A (mid), 1098737-00-B (passive tweeter) | yes (same mids, see below) | ICE AMP2_4 in both | Llado: "The center mid and tweeter are both powered by the same connection, with a capacitor filtering lower frequencies out of the tweeter." [read directly, Part 9]. TeslaTap: "In the front center, the tweeter is a passive design connected via a crossover to the center mid-range." Alpine: "Connect the Y-Harness between the center mid and tweeter" [read directly, Alpine PDF p.7]. Capacitor value unknown. |
| Dash L/R (Speaker IP Left/Right, X566/X576) | 4" (100 mm); Llado calls the mids 3.5" | 3 Ω | 33 W | 1079742-00-A | yes | ICE AMP3_1 / AMP3_3 in both | Alpine replacement is 4" (EV-40MR-T) [read directly]. |
| Front door woofer (Speaker Front L/R Door Prem, X567/X577), all cars | 8" class (200 mm); Llado says 7" | 4 Ω | 80 W | 1079744-00-C/-D/-E, current 1079744-01-F "Audio, Speaker, Woofer, Premium, 200mm 80W" | **probably same part** [inference: one PN family, Tesla names it "…Door Prem" without option code] | Base: ICE AMP2_2 (L) / AMP2_1 (R), 1.0 mm² wire. Premium: rear amp class-D (FDA), 2.0 mm² | eBay listing: "Impedance: 4 Ω … RMS Power: 80 W" [search extract]; supersession -00-D → -01-F (drive-parts.com.ua) [search extract]. No T/S data found. |
| Front door tweeter, mirror triangle (Speaker Front L/R Door Tweeter, X565/X575) | 1" (25 mm) | 4 Ω | 25 W | 1079741-00-A ("active 25 mm tweeter", stock-tesla [search extract]) | fitted but unwired in SR+ → same part | Base: none. Premium: ICE AMP2_2 / AMP2_1 | No capacitor in the OEM part is documented (TeslaTap calls it "Tweeter, Active"); in Premium the ICE DSP band-limits it [inference]. Llado: "The OEM tweeters are about one inch in diameter" [read directly, Part 6]. |
| Round speakers at top of A-pillar (Speaker Headliner L/R, X569/X579) | 60 mm ("2.5"") per TeslaTap; Llado calls them 1" "overhead imaging tweeters" | 4 Ω | **2 W** (TeslaTap; possibly a typo, unverified) | 1088459-00-B "M3 SPEAKER HI DEF AUDIO" (stock-tesla [search extract]) | fitted but unwired in SR+ → same part | Base: none. Premium: ICE AMP3_2 / AMP2_3 | TeslaTap: "The two small speakers above the A-pillar are only active when immersive sound is active." Llado: "The overhead imaging tweeters are glued directly into the roof liner" [read directly]. Size/type conflict (60 mm full-range vs. 1" tweeter) **unresolved**. |
| Rear doors (Speaker Rear L/R Door, X586/X591) | 4" (100 mm) | 3 Ω | 33 W | 1079742-00-A (same mid family) | yes | Base: ICE AMP3_2 (L) / AMP2_3 (R). Premium: rear amp TDA7802 | Llado: "The mids in the rear doors are the same part as all the other mids, but in the rear doors they're sonic-welded in place" [read directly]. Alpine rear door = 4" EV-40M-T, factory rivets drilled out [read directly]. |
| Parcel shelf L/R (Speaker Parcel Shelf, X588/X593), LR only | 4" (100 mm) | 3 Ω | 33 W | 1079742-00-A family [inference] |, (missing/placeholder in many SR+) | Premium: rear amp TDA7802 | Alpine: "Install the new 4” Midrange speaker into the factory location" and "(Some Model 3 Base RWD made 2021+ do not have rear deck speakers)" [read directly]. Llado measured (Premium) ~200 Hz…18 kHz on these, see §4. |
| Subwoofer (Speaker Subwoofer, X600), LR only, right trunk side | 8" (200 mm); Llado Part 2 said "~6"", Part 9 "8"" | **DVC 2 × 4 Ω** | 2 × 80 W (160 W) | assembly "AUDIO, SPEAKER, SUBWOOFER, ASY" 1079747-99-B / 1079747-00-D; TeslaTap lists 1109561-00-A | n/a | Premium: rear amp class-D, **VC1 and VC2 on two separate channels** | TMC "Details / Specs on PUP audio system": "2x4Ω, 2x80W" [search extract] https://teslamotorsclub.com/tmc/threads/details-specs-on-pup-audio-system.125872/ . Enclosure see §1a. No T/S data published. |
| Pedestrian warning speaker (X602) | small horn-type | 4 Ω | 25 W | 1299965-00-A (≈2017 to 2021), 1671113-00-B (later) | yes | ICE AMP3_4 in **all** cars | 4 Ω/25 W only from an aftermarket listing and a TOO thread [search extract]. Legally required AVAS → leave on the ICE, never route through the DSP [inference]. |

Mids are 3 Ω in Base and Premium: "All Model 3 and Y midrange speakers (front dash, rear door, rear dash) are 3 ohm for both premium and non premium audio systems." Source: https://teslamotorsclub.com/tmc/threads/speaker-confusion.337770/ [search extract].
Llado's premium inventory **[read directly]** https://www.travisllado.com/2019/05/tesla-model-3-stereo-part-9-summary-and.html : "fifteen speakers powered by two amplifiers. (The standard sound system has eight speakers powered by one amp.) That includes five 1" tweeters, seven 3.5" mid-range speakers, two 7" woofers, and one 8" dual-coil subwoofer. They're all fairly standard paper-cone OEM speakers."

### 1a. LR subwoofer enclosure
- Forum measurement on assembly 1079747-99-B: inner volume 0.76 ft³ (21.5 L), port Ø 2.36" (60 mm), ≈ 183 mm long → ≈ 42 Hz tuning. With the port plugged it works as a 0.75 ft³ sealed box. Max aftermarket woofer depth ≈ 4.5" (114 mm) with a ≥ 10 mm adapter. Alpine S-W8D4 named as close match. Source: https://teslamotorsclub.com/tmc/threads/model-3-factory-subwoofer-enclosure-volume-port-tuning-adapters-etc.297240/ [search extract]
- Another thread: stock tuning "around 40-45Hz", "aggressive signal rolloff slope from around 42Hz and down" [search extract, TMC "Model 3 subwoofer install" thread https://teslamotorsclub.com/tmc/threads/model-3-subwoofer-install.142368/].
- Llado (Premium, acoustic): "a large peak from 40-60Hz, but we also have a sharp drop off below 40Hz. There's basically nothing at all below 30Hz" and per channel "The subwoofer actually does actuate all the way down to 20Hz, we just can't hear it because its displacement is far too low … has a travel of a few mm at best." [read directly, Part 2 https://www.travisllado.com/2019/01/tesla-model-3-stereo-part-2-audio.html]
- Llado: "The OEM subwoofer box is contorted to fit around the right rear wheel" [read directly, Part 7]. Alpine: sub enclosure "located behind the rear passenger tire well", held by "2 factory bolts, if equipped with Premium audio" [read directly, Alpine PDF p.4/12].
- [inference] Ported 21.5 L at ≈ 42 Hz: in the DSP use a subsonic HPF ≈ 30 to 35 Hz (≥ 24 dB/oct) to protect the small-Xmax driver below Fb.

---

## 2. Base-audio amplifier ICs in the car computer (ICE/MCU)

### 2a. Chip identity
- **ICE I²C capture (doitaljosh)** [read directly] https://github.com/doitaljosh/tesla-model3-premium-amp-re , file `i2c-logs/i2c-log.pdf` (committed 2021-08-15; README: "Annotated I2C transactions between BMP and base amp/A2B transceiver"). The init sequence writes IB0…IB5 to two devices at I²C 0x6e and 0x6f, annotated "TDA7802-0" and "TDA7802-1", with "Set TDM config" and "Set amp enable bit to 1", on the same bus as the A2B master (0x68). → The ICE "base amp" = **2 × ST TDA7802** (8 channels). [inference: the A2B master sits in the ICE, so this bus is the ICE board.]
- TOO thread title "SR+ MCU amplifier specs (STMicro Class SB-I)" https://www.teslaownersonline.com/threads/sr-mcu-amplifier-specs-stmicro-class-sb-i.18885/ [search extract]: two 4-channel amplifiers on the MCU audio board; the pinout "matches the TDA7802 data brief"; the parts are a Tesla-custom ST package; an early guess TI TAS5414B-Q1 was dropped; "the 8 channel out pins do not match the expected pin layout at the MCU audio connector". Package seen as 36-pin PSOP → matches TDA7802 **PowerSO36** [inference].
- System Plus (via Tesmanian): STMicroelectronics is the audio amplifier supplier in the Model 3 computer [search extract] https://www.tesmanian.com/blogs/tesmanian-blog/tesla-model-3-autopilot-hw3-teardown
- **Ryzen (MCU3, late 2021+)**: no teardown found. A parts vendor sells a TI TAS6424E(-Q1, 4-ch 2 MHz class D, digital input, I²C load diagnostics) as audio IC for the "refreshed" Model 3 (ecufixtool, [search extract]; may mean Highland). → **For a Ryzen car, chip type and therefore power/diagnostic behaviour are unverified.**

### 2b. TDA7802 data (ST data brief, DocID025017 Rev 4) [read directly] https://www.st.com/resource/en/data_brief/tda7802.pdf
- "High efficiency digital input quad power amplifier with built-in diagnostics features, ’start stop’ compatible"; "single chip quad bridge amplifier … integrating: a full D/A converter, digital input for direct connection to I2S (or TDM)".
- "SB-I (SB - improved) high efficiency operation"; "1 Ohm driving capability (only in PowerSO36 package)"; "4 x 28 W 4Ω@ 14.4 V, 1 kHz, THD = 10 %"; "Max output power: 4 x 72 W 2 Ω".
- "Digital diagnostic with DC and AC load detections"; "Offset detector (play or mute mode)"; "Independent front/rear clipping detector"; "Thermal protection"; operation down to 6 V.
- PowerSO36 pins include "LOAD1A Load Selection (channels 1 and 2)", "LOAD1B Load Selection (channels 3 and 4)", "ADD1/ADD2 I2C Address"; CDdiag pin reports "Overcurrent protection intervention, Thermal warning, POR, Output DC offset, Output short to VCC/GND".
- Full TDA7802 datasheet is not public (st.com datasheet URL redirects to home page; Octopart copy blocked).

### 2c. Sibling TDA7803A full datasheet (DS12195 Rev 5, in the repo; the repo says it "Describes registers compatible with TDA7802") [read directly] https://github.com/doitaljosh/tesla-model3-premium-amp-re/blob/experimental/datasheets/tda7803a.pdf
Use as proxy for TDA7802 limits (same family, power 27 vs 28 W/4 Ω). [inference: thresholds may differ slightly on TDA7802.]
- Output power @ 14.4 V: 4 Ω "THD = 10 % 25/27 W", "THD = 1 % 20/22 W", "max power 40/43 W"; 2 Ω "THD 10% 44/47 W", "THD 1% 34/37 W", "max power 69/72 W" (min/typ).
- Supply range: "RL = 4 Ω 6 … 18.5 V"; "RL = 2 Ω … 6 … 16 V".
- **Turn-on diagnostic, speaker mode**: "Lsc Shorted load det. … max 0.7 Ω"; "Lop Normal load det. 1.3 … 30 Ω"; "Lnop Open load det. min 70 Ω". Parallel mode: 0.35 / 0.65 to 15 / 35 Ω. Line-driver mode: short ≤ 20 Ω, normal 60 to 1400 Ω, open ≥ 2600 Ω.
- Permanent diagnostics during play: short to GND < 1 V, short to Vs > Vs − 1 V, "Shorted load det. Speaker mode 0.7 Ω".
- "AC diagnostic current threshold" 375 mA typ (high) / 187 mA (low), used to detect capacitor-coupled tweeters.
- Thermal: "Thermal protection junction temperature: Attenuation ≥60 dB 165 °C; Attenuation <0.5 dB 155 °C", warnings Tw1…Tw3 at Tpl−5/−10/−20 °C.
- "Class SBI": "All channels are connected to a common bar by means of four power switches. When an input signal goes under a threshold … the switch will short the corresponding output to the common bar". "High power … (i.e. 2ohm load), it is recommended to enable the current capability enhancer".
- Gains: GV1 2.5 V peak at −18 dBFS (highest), GV2 1.35, GV3 1.0, GV4 0.55; digital gain 0/+6/+12 dB. IB3 D0 = "Digital High pass filter" (input offset removal, not an audio crossover).

### 2d. What Tesla wrote to the two ICE TDA7802 (from the I²C log, decoded with the TDA7803A register map: **map compatibility not proven**, e.g. TDA7802 "amp enable" is IB5 D0 in the log but IB7 D0 in TDA7803A)
- IB0 = 0x0F → channel mode bits = "Standard Class AB Mode" on all 4 channels (not SB-I) [inference].
- IB1 = 0x00 → GV1 (max gain), no digital gain, "Efficiency optimized for 2 ohm" [inference].
- IB3 = 0x51 / 0x59 → 48 kHz, TDM-8ch device 1 / device 2, digital HPF on [inference].
- IB4 = 0x00 → in the TDA7803A map "Diagnostic Mode Enable/Disable 0: disable", speaker mode [inference]. So in this captured init the ICE did **not** start the turn-on load diagnostic; whether Tesla runs it at another time (service mode, wake-up) is unknown.

### 2e. Consequences for the DSP amp [inference]
- All ICE outputs are **bridged (BTL)**: both wires of each channel carry signal around ≈ Vs/2 DC (≈ 7 to 7.5 V). DSP high-level inputs must be differential/floating; never connect a "−" lead to ground or join "−" leads of different channels (in SB-I mode the negative legs are switched onto a shared bar).
- Level: GV1 means full-scale digital drives the stage into clipping; clean max ≈ 9 to 10 V RMS per channel at 14.4 V (more at Tesla's 14.5 to 15.5 V bus). Inputs rated ≥ 11 V RMS are fine; a 4 to 16 V input (MATCH UP 10DSP ch. A to F) fits; Helix DSP.3 high-level sensitivity "5 - 11 Volts" is at the limit [search extract https://www.audiotec-fischer.de/en/helix/processors/dsp.3].
- **Minimum load / paralleling**: the TDA7802 is specified for 2 Ω (1 Ω only PowerSO36 with load-select pins) and the diag calls ≥ 1.3 Ω "normal". A 4 Ω woofer ∥ 3 Ω mid ≈ 1.7 Ω, 3 Ω dash ∥ 4 Ω tweeter ∥ 4 Ω headliner ≈ 1.2 Ω (resistive approximation; real impedance is higher off resonance). Expected effects: more dissipation in the class-AB stage inside the closed MCU, earlier current limiting/clipping at high volume, thermal attenuation from 155 °C junction; no "short" flag above ≈ 0.7 Ω. This is the mechanism behind the passive "activation harness" complaints (EVOffer: "connecting the front dash speakers parallel with the tweeter and A-pillar speakers").
- **Open load**: if a factory speaker is replaced by a DSP high-level input of several kΩ, the turn-on diagnostic (if run) reads "open load" (> 70 Ω). Tesla's reaction (DTC/alert/mute) is **not documented anywhere I found**. Safe practice: keep a 4 to 8 Ω load (resistor or the speaker) on each tapped channel, or use an input with a load circuit. Audiotec Fischer's Tesla-SR-Ryzen plug-and-play amp has exactly that: MATCH UP 10DSP "Input impedance highlevel 9 - 33 Ohms with ADEP.3" and "ADEP.3 circuit (Advanced Diagnostics Error Protection…) avoids all these problems without loading the speaker outputs of the OE radio during high volumes" [read directly] https://www.audiotec-fischer.de/en/match/amplifiers/up-10dsp ; harness PP-TES 1.7B Ryzen "for Tesla Model 3 (MY 3/2022 to 9/2023) … with Ryzen chipset with standard sound system", taps "1 x 16-pin Tesla system jack/plug" and feeds "highlevel inputs E - H", sub cable for "a separate 2 x 2 Ohms subwoofer" [read directly] https://www.audiotec-fischer.de/en/match/adaptors-harnesses/pp-tes-1-7b-ryzen . (16-pin = MCU connector X175, Hirose GT25-16DS-HU per the schematic note, [01-sop7-schematics.md](01-sop7-schematics.md) **[Correction 2026-12-30: not documented. The car computer has two 16-way audio connectors, X171 and X175; which of them the harness fits is open, see [03-products.md](03-products.md).]**.)
- Auto-turn-on via DC/BTL detection should work (≈ Vs/2 on the legs). Owner warning: "the car can keep a small DC voltage on the factory speaker wires after you exit, which can keep an aftermarket amp on" [search extract, TMC subwoofer install p.15 https://teslamotorsclub.com/tmc/threads/model-3-subwoofer-install.142368/page-15].

---

## 3. Long Range rear amplifier ("Premium Amp Audio", RH trunk)

Source [read directly]: https://github.com/doitaljosh/tesla-model3-premium-amp-re (README, notes/*, images/block-diagram.png, images/top.jpg, i2c log, datasheets/).
- Chips: A2B transceiver AD2410 (AD2428-compatible), **TDA7802** at I²C 0x6C ("Class AB amp data (ch4-7)"), **FDA-series class-D** at 0x6E ("Class D amp data (ch0-3)"), PCA9538 GPIO expander, 24C04 EEPROM, LM2901 comparator.
- Name of the class-D chip is inconsistent in the repo: block diagram "FDA801", notes/i2c.txt "0x6e - FDA802 quad amp", datasheet folder/I²C log "FDA2100". One I²C address with four identical per-channel register writes (0x05 to 0x08 = 0x11) → a **quad** device [inference].
- **Boost stage**: GPIO expander pin 3 "BoostTempInt (active high, boost over-temp interrupt)"; board photo shows a large toroid, two 4R7 power inductors with power MOSFETs and a "2200µF 35V" capacitor besides "3300µF 25V" input caps → a step-up rail above battery voltage [inference from photo].
- Block diagram mapping: FDA ch0 "Subwoofer voice coil 2", ch1 "Subwoofer voice coil 1", ch2 "Front right", ch3 "Front left"; TDA7802 ch4 "Rear right", ch5 "Tweeter right", ch6 "Rear left", ch7 "Tweeter left" (connector notes call ch5/ch7 "RtPrcl/LftPrcl" = parcel shelf). Connector notes: low-end/power "FrtRtWf, FrtLftWf, SubVc1, SubVc2, Vbat14v0 ×2, GND ×2"; mid range "RrLft, RrRt, RtPrcl, LftPrcl"; A2B "A2B_AP/A2B_AN".
- Llado's trunk-amp pinout (reproduced in repo images/amp-pinout.png): Grey "low end": "wfr R±, wfr L±, sub 1±, sub 2±, GND, 15VDC"; White "rear midrange": "dash R/L" (= parcel shelf), "door R/L" (= rear doors); Black "A2B".
- ST data briefs of the candidate class-D parts [read directly]:
  - FDA801 (DocID028631): "4 x 50 W/4 Ω @ 15.2 V", "28 W/4 Ω 10 % THD, Vd = 14.4 V", "2 and 1 Ω load driving capability", "I2C bus diagnostics, including DC and AC load detection". https://www.st.com/resource/en/data_brief/fda801.pdf
  - FDA802 (DocID030734): dual; "2 x 28 W /4 Ω @ 14 V … THD = 10%", "2 x150 W /4 Ω @ 35 V … THD =10%" under step-up voltage, "Possibility to drive 2 Ω loads (until 18 V)". https://www.st.com/resource/en/data_brief/fda802.pdf
  - FDA2100LV (DocID025342): dual, "Step-up driver included", "2 x 80 W/4 Ω @ 25 V, 1 kHz, 10 % THD", "1 x 150 W/2 Ω @ 25 V", "6 V - 35 V operating range (RL = 8 Ω)". https://www.st.com/resource/en/data_brief/fda2100lv.pdf
  - FDA4100LV (DocID025019): quad, "step-up driver", "4 x 85 W/4 Ω @ 25 V, 1 kHz, 10% THD", max "4 x 135 W/4 Ω @ 25 V". https://www.st.com/resource/en/data_brief/fda4100lv.pdf
- **Measured output (Llado, Premium)** [read directly, Part 9]: "Next I checked waveforms for clipping and found none. None at all. Even on the subwoofer, even at max volume. … producing near-perfect sine waves at 45V." and "the OEM system gives a perfectly linear increase on all channels … the Model 3 premium subwoofer goes all the way up."
- Implications [inference]:
  - 45 V is only reachable with a boosted rail (a BTL stage on 14.4 V tops out near 28 V pp). Read as 45 V pp across one 4 Ω coil → 15.9 V RMS → ≈ 63 W per coil, ≈ 125 W for the sub at max volume. This fits a ≈ 25 V rail (FDA2100LV/FDA4100LV class: 80 to 85 W/4 Ω @ 10 % THD) and Tesla's ratings (woofer 80 W, sub 2 × 80 W). Whether "45V" is peak-to-peak is not stated (chart image unreadable).
  - Each sub coil has **its own channel**; Llado: "So there are two signals coming out of the amp, but they're identical." The coils are not paralleled inside the amp (one TMC post claiming "bridged internally … coils … in parallel … 160W @ 2ohm" contradicts the RE data). Each coil sees one 4 Ω channel; total factory drive ≈ 2 × 60 to 80 W.
  - For an aftermarket amp: 2 × 4 Ω DVC → coils parallel = 2 Ω mono, series = 8 Ω, or 2 channels × 4 Ω. Keep ≤ ≈ 160 W RMS total (rated 2 × 80 W).
  - Front door woofers in Premium get the same boosted class-D drive (up to ≈ 80 W/4 Ω); in Base they get only a TDA7802 channel (≈ 22 to 28 W/4 Ω).
- Supply: the SOP7 schematic shows a single feed AMP91 3.0 mm² from Body Controller Right "PREMIUM_AMP_ECU" (see [01-sop7-schematics.md](01-sop7-schematics.md)).
- PN of the pre-Highland rear amp: 1079748-00-C/-D/-E/-F (go-parts, [search extract] https://www.go-parts.com/garage/audio-system-tesla-model-3-tesla-model-y-2017-2025). Service manual: "Disconnect the connectors (x3) from the RH rear audio amplifier" https://service.tesla.com/docs/Model3/ServiceManual/en-us/GUID-30D088CC-253F-43C5-838F-F84A277E6BCF.html (from earlier notes).

---

## 4. Travis Llado series (2018 LR **Premium** car: no Base-car measurements!)

Parts read [read directly]: 1 https://www.travisllado.com/2019/01/tesla-model-3-stereo-part-1-door.html , 2 https://www.travisllado.com/2019/01/tesla-model-3-stereo-part-2-audio.html , 3 …/2019/02/tesla-model-3-stereo-part-3-trunk.html , 5 …/2019/03/tesla-model-3-stereo-part-5-power.html , 6 …/2019/04/tesla-model-3-stereo-part-6-tweeters.html , 7 …/2019/04/tesla-model-3-stereo-part-7-subwoofer.html , 8 …/2019/05/tesla-model-3-stereo-part-8-finishing.html , 9 …/2019/05/tesla-model-3-stereo-part-9-summary-and.html , 10 …/2019/06/tesla-model-3-stereo-part-10-dsp.html . (Part 4 "Hiatus" skipped.)

- Scope warning (Part 9): "this article is written for my 2018 Model 3 Long Range with the Premium sound system. If you have a Model 3 Standard Range … you won't have the rear amplifier or subwoofer and some of your speakers will be disconnected." Front-amp connector diagram: "(Standard Range and SR+ vehicles have different wiring colors and arrangements and unfortunately I don't have a diagram for those)".
- Signal content: no clean source signal; the A2B wires "carry a bunch of chopped up portions of the original signal. That means we have to get the audio signal for our aftermarket system by re-combining the signals from several of the OEM speaker wires. Luckily, the OEM speaker signals are of outstanding quality."
- Per-channel frequency response (Premium, Part 2): "the rear dash mid-range speakers are almost full-range. … the mids there have to go from 200Hz all the way to the top. … They start to attenuate at ~14kHz, but they're still at -4dB at 18kHz … Below 200Hz, the front door woofers take over, and then the subwoofer, and that's the full spectrum." "There doesn't appear to be any frequency shifting going on and there are no significant gaps in the spectrum." Acoustic sweep: "odd gap at 95-100Hz". → In Premium: parcel shelf ≈ 200 Hz to 18 kHz, front door woofers below ≈ 200 Hz, sub lowest; front channels "pretty well chopped up" (tweeters present).
- Tonal: "40-60Hz is boosted way above everything else" (Part 9); "mid-bass is way, way, waaaaaay too high and low bass is nonexistent" (Part 2).
- Levels: "near-perfect sine waves at 45V" at max volume on the sub, "perfectly linear increase on all channels" (chart "Premium Speaker Voltages vs Volume Levels" not readable). Advises "(Use a level shifter if your amp doesn't have that built in)".
- Tap points: ICE: "There are three connectors on the right side of the computer housing and the lower connector contains all of the speaker signals." Door signals also at VC_L/VC_R: "the tweeter has its own connector, and the woofer is the largest wire pair on the larger connector".
- His DSP experience (Part 10): JL Fix82 produced 10 kHz artefacts with redundant woofer+sub inputs ("the subwoofer signal and the woofer signals had too much overlap"); Helix DSP Pro Mk2 worked.
- Power (Parts 5/8/9): amps powered from the HV-battery DC-DC "14-15VDC" under the rear seat; inrush on wake trips the converter ("Cannot Maintain Vehicle Power") → pre-charge resistor 2.4 Ω/100 W + relay.
- Bridged/BTL: not stated by Llado; follows from the chip types (§2, §3) [inference].

---

## 5. What the **Base** channels carry (SR+, 8 ICE channels): owner reports only

No measured per-channel curves for a Base car were found (Helix input-analyser results of the TMC SR+ build log were not in any extract: https://teslamotorsclub.com/tmc/threads/my-model-3-audio-sq-build-log-helix-audiofrog-hat.218999/).
| ICE channel (Base) | Speaker | Reported content | Source |
|---|---|---|---|
| AMP2_2 / AMP2_1 (X171-3/4, -6/5) | front door woofers L/R | the only real bass in the Base car; used by owners/vendors as sub feed; not affected by the fader | vigue.me: SR+ sub feed from X171 "pins 3 & 4 for the left woofer, and 5 & 6 for the right woofer" [search extract] https://vigue.me/posts/tesla-model-3-subwoofer-install-prep ; EVOffer add-on "Subwoofer Output … 4 extra wires with signals that come from the front left and right door woofer" [read directly] https://evoffer.com/product/model-3-sr-speaker-activation/ ; TOO SR+ guide: LC2i "to roll off the frequencies on the front door woofers", "front door woofers get the signal with the fader set to forward or backward" [search extract] https://www.teslaownersonline.com/threads/guide-model-3-sr-aftermarket-to-enable-speakers-and-subwoofer-upgrade-install.13059/page-16 |
| AMP3_2 / AMP2_3 | rear doors L/R (4" 3 Ω) | "rear door speakers don't get sent low frequencies" | same TOO guide [search extract] |
| AMP3_1 / AMP3_3 | dash L/R (4" 3 Ω) | "run virtually full range after a high-pass filter set near 250-300 Hz" (owner statement; car config not stated) | TMC search extract, thread not identified exactly |
| AMP2_4 | center (4" + passive tweeter) | mid/high, mono/center content [inference] | Llado/TeslaTap (capacitor-coupled tweeter) |
| AMP3_4 | pedestrian warning | AVAS sounds | SOP7 schematic ([01-sop7-schematics.md](01-sop7-schematics.md)) |
[inference] for the plan: a sub fed from the dash or rear-door channels would lack bass; feed the sub (and DSP bass summing) from the **door-woofer channels**. Full-range front L/R = door woofer + dash of each side (needs DSP input summing, delay-free since both come from the same ICE). Base door-woofer low-pass frequency is unknown → measure.

---

## 6. Other sources checked

- Alpine PSS-TSLA install manual (20240220v2) [read directly] https://www.retailspecs.com/files/pdf/attachment/131045/IM_PSS-TSLA_1.pdf : no impedance/level data. Facts: dash "Remove (3) T20 Torx bolts securing each factory speaker … Remove (2) T20 bolts securing the factory tweeter"; amp "PXE-X121-12EV" takes "(Plug H & I) High level input and DSP output"; integration harness replaces "the 2 bottom male connectors" at the "signal distribution box" in the passenger footwell; rear deck 4", sub box replacement "behind the rear passenger tire well".
- Audiotec Fischer / MATCH Tesla harnesses [read directly]: PP-TES 1.7B (Intel SR), PP-TES 1.7B Ryzen (3/2022 to 9/2023 standard sound), PP-TES 5.15 Ryzen Premium Main, PP-TES 1.7B Highland. UP 10DSP: "8 x 65 Watts at 4 Ohms" (min 3 Ω), sub outs "2 x 90 / 160 Watts at 4 / 2 Ohms", high-level "Channels A - F: 4 - 16 Volts, Channels G - H: 4 - 16 or 8 - 32 Volts".
- TeslaTap (see §1): "Amplifier channels 7 / 7 / 14", power "200 W / 200 W / 560 W" (page says estimate); "This amplifier powers the dual-coil subwoofer, the two rear trunk speakers, and the four-door speakers."
- EVOffer [read directly]: variants A/B/C; Variant C = "Model 3 RWD (Shanghai) - 2021-11-12 to 2023-08-31" (AMD Ryzen); "connecting the front dash speakers parallel with the tweeter and A-pillar speakers … and connecting the rear door speakers in parallel with the rear shelf speakers"; "For car built after 2021-06 (China): The rear-shelf speaker placeholder has been cancelled".
- DIYMobileAudio thread 457027 and TOO 18885: bot wall, only search extracts.
- go-parts: 403; only search extracts (rear amp PN, sub PN 1109561-00-A "for pre-2021", woofer 1079744-01-F "for Premium Audio vehicles").

---

## 7. Gaps / to measure on the car

1. Ryzen ICE amp chip (TDA7802 vs. something else) → check DSP-input behaviour empirically.
2. Base per-channel band limits (door-woofer LPF, dash/rear HPF, center): measure each ICE output with the DSP's input analyser or REW + level-safe probe, pink noise / sweep, EQ flat, Immersive on and off, fader/balance centred.
3. Whether Tesla runs the TDA7802 turn-on/AC diagnostics and what it does on open load (alert, mute, DTC). Until known, keep a load on every tapped channel.
4. Sub: T/S parameters (Fs, Qts, Vas, Xmax, sensitivity), none published; DCR per coil (expect ≈ 3 to 3.5 Ω for 4 Ω nominal [inference]); confirm 2 × 4 Ω on the label.
5. Door woofer T/S, none published.
6. Headliner speaker: 60 mm full-range vs. 1" tweeter; real power rating (TeslaTap "2 W").
7. Exact FDA part in the rear amp and its rail voltage (only relevant if the factory rear amp were reused).
