# Tesla Model 3 (2017 to 2023, pre-Highland): Amplifier / Audio Electronics Architecture: SR+ (Standard/"Partial Premium") vs. LR/Performance Premium

> **Status:** written 2026-12-09, before the Tesla schematics were available, and largely from web-search extracts. Superseded: every statement that the Tesla wiring diagrams could not be opened (Q7), the open questions on the car computer's channel count, connector IDs and pins (Q0, Q3), on the A2B leg to the trunk (Q4, Q5) and on the pre-Highland rear-amp part number (Q2). The main conclusion (no spare amplifier channels, rear amp premium-only) was confirmed. Speaker impedances and amp ICs are treated in more depth in [04-electrical.md](04-electrical.md). Markers in the text (**[Superseded: …]**, **[Confirmed: …]**) were added later; the original claims were left unchanged. Unmarked claims were not re-checked. PAUDIO is Tesla's option code for premium audio. Authority where notes differ: [01-sop7-schematics.md](01-sop7-schematics.md) (Tesla Electrical Reference SOP7, read directly), [02-tesla-service-docs.md](02-tesla-service-docs.md) (service manual, connector locations, part numbers) and [03-products.md](03-products.md) (retrofit products).

> Research note scope: the objective is a late-2021 Shanghai-built SR+ (VIN LRW…, AMD Ryzen MCU3, with USS) compared with the LR/P premium audio of the same era. Can the SR+ amplifier hardware drive the premium-only speakers (A-pillar/"surround" mids, door/mirror tweeters, rear deck, subwoofer)?
>
> Method note (read first): teslamotorsclub.com and teslaownersonline.com could **not** be fetched directly, because this session's network allowlist blocked them. Content from those forums comes from search-engine extracts (titles and snippets) of the cited thread URLs and has **not** been checked against the full thread. The strongest primary evidence I could read in full is two public GitHub reverse-engineering repos by "doitaljosh" (cloned and read locally): the A2B bus config and the premium rear-amp pinout, block diagram and chip list. service.tesla.com PDFs were found by search but not opened.

## Q0: Bottom line: can the SR+ amp drive the unwired premium speakers?

### Takeaway
Probably not as a simple "plug in the speaker" job. In every Model 3 the front amplifier is built into the car computer (ICE). Premium cars add a **second, separate rear amplifier** in the trunk, fed by a digital A2B link. That rear amp, not the ICE, powers the subwoofer, rear deck (parcel shelf) speakers, rear doors and front door woofers. **[Confirmed: X560/X561 outputs, all option code PAUDIO, see 01-sop7-schematics.md]** The SR+ has only the ICE amp, and on SR+ its ~7 to 8 channels are already used by the 7 to 8 active speakers. **[Confirmed: exactly 8 output channels, AMP2_1 to 2_4 and AMP3_1 to 3_4, all in use in both variants, see 01-sop7-schematics.md]** No source shows spare, live ICE channels for the silent tweeters or A-pillar speakers. Aftermarket "activation" kits make them play with passive crossovers in parallel with existing channels (or with an extra amp/DSP), not by using dormant amp channels.

### Cited Findings
- Premium = two amplifiers: "The Model 3 factory premium sound system has fifteen speakers powered by two amplifiers"; the standard system is described as 8 speakers on one amp. Source: [Travis Llado, Part 9 (2019)](https://www.travisllado.com/2019/05/tesla-model-3-stereo-part-9-summary-and.html)
- "The front amplifier is built directly into the car's main computer. The rear amplifier connects to that same computer using a single pair of wires that carry a protocol called A2B." Source: [Travis Llado, Part 9](https://www.travisllado.com/2019/05/tesla-model-3-stereo-part-9-summary-and.html)
- Crutchfield: the tuner sits in the computer module under the passenger side of the dash, and on premium-audio cars that module also contains the front amplifier. Crutchfield advises against modifying it. Source: [Crutchfield](https://www.crutchfield.com/learn/2017-up-tesla-model-3.html)
- TeslaTap table: "Total Amp Channels | 7 | 7 | 14" (Standard | SR+/Partial Premium | AWD/LR/Performance Premium). **[Superseded: the SOP7 car computer has 8 channels in every variant, 7 for cabin speakers plus AMP3_4 for the pedestrian warning speaker; the premium rear amp adds 8 outputs, two of them for the subwoofer coils, see 01-sop7-schematics.md]** TeslaTap flags its SR/SR+ data as "believed to be accurate, info from other owners". Source: [TeslaTap, Audio Systems for the Model 3 and Model Y](https://teslatap.com/articles/audio-systems-for-the-model-3/)
- The SR+ has no rear amp, so the front-amp harness is wired differently (front amp drives the front door speakers and rear doors). Forum claim that "the front amp is the same in both setups, just wired to different speakers", with 8 channels. **[Confirmed: 4 of the 8 channels change speaker by variant: AMP2_2/AMP2_1 door woofers (base) or door tweeters (premium), AMP3_2/AMP2_3 rear doors (base) or headliner speakers (premium), see 01-sop7-schematics.md]**. Source: [TMC "Hansshow Audio Upgrade? (SR+)" p.83](https://teslamotorsclub.com/tmc/threads/hansshow-audio-upgrade-sr.209023/page-83); [TMC "upgraded audio vs. premium audio"](https://teslamotorsclub.com/tmc/threads/upgraded-audio-vs-premium-audio.147755/)
- Owner who upgraded an SR: "The interior of all Tesla Model 3 cars are identical, even going so far as to include unused speakers. Strangely, however, the wiring harness is different, meaning these extra speakers could never be activated through software. To solve this problem, I had to add new wires, and an amplifier to power them." **[Confirmed: the segments from the car computer towards the tweeters and headliner speakers are PAUDIO only, see 01-sop7-schematics.md]**. Source: [TMC "Upgraded SR Partial Audio to Full Premium"](https://teslamotorsclub.com/tmc/threads/upgraded-sr-partial-audio-to-full-premium.165352/)
- "If you have a RWD, there is no signal to the tweeters (even though the factory tweeters are installed) A speaker activation harness will do this." **[Confirmed: no car-computer channel feeds the tweeters in the base variant, see 01-sop7-schematics.md]**. Source: [TMC "Model 3 tweeters"](https://teslamotorsclub.com/tmc/threads/model-3-tweeters.309494/) (search extract)
- The current Hansshow DIY kit for 2022 to 2023.08 AMD-Ryzen cars: "Activate the original 4 speakers, Front tweeter*2, Front surround speaker*2", with a "frequency divider integrated with the harness (No Controller)", i.e. a passive crossover and no extra amplifier. Source: [Hansshow product page](https://www.hansshow.com/products/model-3-sr-premium-audio-upgrade)
- Chinese owner (Shanghai cars): "整体提升不大，关键问题没解决，功放太弱了，标准版的" ("little overall improvement, the key problem isn't solved, the standard amp is too weak"). Another post: the domestic SR+ "只有一个功放，没有低音炮" (only one amplifier, no subwoofer). Source: [Zhihu Q481662408](https://www.zhihu.com/question/481662408); [Autohome club thread](https://club.autohome.com.cn/bbs/thread-c-5346-86943447-1.html)

### Inferences
- Connecting the unwired premium speakers on the SR+ will not make them play on their own. (a) The subwoofer, rear deck and premium-routed door channels live in the rear amp, which the SR+ does not have. (b) The ICE channels on the SR+ are already assigned to the active speakers. **[Confirmed: all 8 channels are occupied, see 01-sop7-schematics.md]** (c) The ICE's speaker routing and tuning are selected by vehicle configuration ("audioType"), not by sensing which speakers are connected.
- To make the dormant tweeters and A-pillar speakers sound, you can either (1) put them in parallel with existing ICE channels through passive crossovers (Hansshow/evaca approach, impedance load caveats), or (2) add an aftermarket amp/DSP fed from ICE speaker-level outputs. To get the full premium architecture you would need (3) a genuine Tesla rear amp plus A2B wiring, a premium harness and a Tesla-side configuration change (see Q4/Q5).

### Gaps
- I found no Tesla primary document stating the ICE amplifier channel count for SR+ versus premium. **[Superseded: Tesla's SOP7 schematic shows 8 channels in both variants, see 01-sop7-schematics.md]** All channel counts (7 vs. 8 per ICE) come from TeslaTap, forum posts or owner teardowns.
- I found no direct oscilloscope or multimeter measurement showing whether the ICE outputs anything on premium-only cavities while configured as "base". **[Superseded: at SOP7 there are no premium-only speaker channels on X171/X175; the four variant-dependent channels use the same pins in both variants. A measurement is still missing, see 01-sop7-schematics.md]**

## Q1: Where is the amplifier? (car computer/ICE vs. standalone; Intel vs. Ryzen)

### Takeaway
All pre-Highland Model 3s have an amplifier **integrated in the car computer (ICE section)** behind the glovebox/passenger dash. Premium cars additionally have a **standalone rear amplifier in the trunk, right-hand side, next to the subwoofer**. **[Confirmed: the amplifier is screwed to the back of the subwoofer enclosure in the right trunk pocket, see 02-tesla-service-docs.md]** I found no source showing that the Ryzen (MCU3) change moved the amplifier elsewhere. Its internal amp ICs are not documented in any teardown I could find.

### Cited Findings
- Front amp inside the car computer ("ICE"). Rear amp is connected over A2B only: "the OEM rear amp doesn't have a CAN connection, only A2B." **[Confirmed: X560, X561 and X563 carry only speaker outputs, supply, ground and A2B, see 01-sop7-schematics.md]**. Source: [Travis Llado, Part 9](https://www.travisllado.com/2019/05/tesla-model-3-stereo-part-9-summary-and.html)
- Rear amp location: trunk, right side behind the trim. It drives the subwoofer and rear speakers and is a common failure point (loss of subwoofer, rear speakers and microphone function). Source: [go-parts guide (2017 to 2025)](https://www.go-parts.com/garage/audio-system-tesla-model-3-tesla-model-y-2017-2025); [Crutchfield](https://www.crutchfield.com/learn/2017-up-tesla-model-3.html)
- The official Tesla Service Manual has a procedure "Amplifier - Audio - External (Remove and Replace)". It says to disconnect 12 V, remove the subwoofer assembly, then "Disconnect the connectors (x3) from the RH rear audio amplifier." **[Confirmed: procedure read directly; 3 screws, 4.3 Nm, Torx T30, see 02-tesla-service-docs.md]**. Source: [Tesla Service Manual (Model 3, 2024 edition)](https://service.tesla.com/docs/Model3/ServiceManual/2024/en-us/GUID-08328B86-91E0-4ED2-B180-1A398B9C2CF3.html); [earlier en-us version](https://service.tesla.com/docs/Model3/ServiceManual/en-us/GUID-30D088CC-253F-43C5-838F-F84A277E6BCF.html)
- TeslaTap: the premium amplifier sits beside the subwoofer in the rear. Source: [TeslaTap](https://teslatap.com/articles/audio-systems-for-the-model-3/)
- TMC: "the front amplifier is part of the ICE unit and shares a part number across trims"; the premium system's extra amp sits in the trunk. Source: [TMC "Model 3 SR+ Premium Sound System Upgrade Video"](https://teslamotorsclub.com/tmc/threads/model-3-sr-premium-sound-system-upgrade-video.203688/) (search extract)
- Intel vs. Ryzen: go-parts says the car computer PN 1566786-xx-x is the Intel Atom (MCU2) unit and "is NOT compatible with vehicles originally equipped with the AMD Ryzen (MCU3) processor". Source: [go-parts](https://www.go-parts.com/garage/audio-system-tesla-model-3-tesla-model-y-2017-2025)
- Hansshow sells separate harnesses for "2019 to 2021 SR+ with Intel Atom" and "2022 to 2024 RWD with AMD Ryzen chip and 12V lithium battery". A TMC poster says "there is a difference in the harness between the newer AMD chip and the older"; another says the Hansshow site warned the kit "might not work with cars with Ryzen chips". Source: [TMC "Hansshow premium audio upgrade for 2023 M3SR"](https://teslamotorsclub.com/tmc/threads/hansshow-premium-audio-upgrade-for-2023-m3sr.289482/page-4); [TMC Hansshow thread p.83](https://teslamotorsclub.com/tmc/threads/hansshow-audio-upgrade-sr.209023/page-83); [Hansshow](https://www.hansshow.com/products/model-3-sr-premium-audio-upgrade)

### Inferences
- The two-amp topology (ICE amp plus optional A2B rear amp) almost certainly continued in Ryzen cars. LR/P Ryzen cars still have the RH trunk amp in the service manual, and Ryzen-specific SR+/RWD activation kits target the same 4 dormant front speakers. The harness and connector between ICE and body evidently changed with Ryzen (separate kits), so Intel-era pinouts should **not** be assumed valid for a late-2021 Ryzen car.
- Caution on the Hansshow split: one vendor describes the 2021 SR+ as "Intel" by default. A late-2021 Shanghai car with Ryzen therefore needs the AMD-variant kit and AMD-variant pin information.

### Gaps
- I found no teardown photos or IC list of the **Ryzen** ICE audio amplifier section (no greentheonly/ingineerix primary post found).
- I found no Shanghai-vs-Fremont difference in amp location; no source distinguishes them.

## Q2: Is the external amp premium-only? Part numbers, channel counts, manufacturer, chips

### Takeaway
Yes. The trunk amp is only fitted on premium cars. **[Confirmed: every wire at X560, X561 and X563 has option code PAUDIO, see 01-sop7-schematics.md]** It is a Tesla-specific 8-channel A2B slave: 4 class-D channels for front door woofers L/R and subwoofer voice coils 1/2, plus 4 class-AB channels for rear doors L/R and rear deck L/R. **[Confirmed: the 8 outputs and their speakers; the amplifier classes are not in the schematic, see 01-sop7-schematics.md]** It uses ST power ICs and an Analog Devices A2B transceiver. The ICE amp is reported (owner teardown) as two quad amplifier ICs, so 8 channels. Tesla's own premium wattage is not published. The "560 W / 14 channels" figure is a TeslaTap estimate.

### Cited Findings
- **Rear amp external connectors (premium), as reverse-engineered:**
  - Low-end/power (Sumitomo 6098-1714): FrtRtWf ±, FrtLftWf ±, SubVc1 ±, SubVc2 ±, Vbat 14 V ×2, GND ×2. **[Superseded: at SOP7 this connector is X561, Yazaki 7283-6467-40, with one supply pin X561-6 and one ground pin X561-5, see 01-sop7-schematics.md]**
  - Mid range (Sumitomo 6098-5713): RrLft ±, RrRt ±, RtPrcl ±, LftPrcl ±. **[Confirmed: X560, see 01-sop7-schematics.md]**
  - A2B (TE AMP Mini50 2177586-1): A2B_AP / A2B_AN only. **[Confirmed: X563, pins 7/8, see 01-sop7-schematics.md]**
  - Source: [doitaljosh/tesla-model3-premium-amp-re, notes/external-connectors.txt and README](https://github.com/doitaljosh/tesla-model3-premium-amp-re)
- Travis Llado's pinout diagram of the trunk amp agrees: White = "rear midrange" (dash R/L = rear deck, door R/L = rear doors), Black = A2B (2 pins), Grey = "low end" (wfr R±/L± = front door woofers, sub 1±, sub 2±, GND, 15 VDC). Source: [Travis Llado, Part 9](https://www.travisllado.com/2019/05/tesla-model-3-stereo-part-9-summary-and.html) (diagram reproduced in [doitaljosh repo, images/amp-pinout.png](https://github.com/doitaljosh/tesla-model3-premium-amp-re))
- **Chips in the rear amp** (repo README, i2c.txt, gpio-pins.txt):
  - AD2410/AD2428-family A2B transceiver.
  - ST TDA7802 quad amp at I2C 0x6C for "Class AB amp data (ch4-7)".
  - ST FDA2100LV/"FDA801" quad class-D at 0x6E for "Class D amp data (ch0-3)".
  - PCA9538 GPIO expander, 24C04 EEPROM, LM2901 comparator, and a boost converter ("BoostTempInt").
  - Internal inconsistency: the block diagram says "FDA801", the notes and datasheet folder say "FDA2100".
  - Source: [doitaljosh/tesla-model3-premium-amp-re](https://github.com/doitaljosh/tesla-model3-premium-amp-re)
- Block-diagram channel mapping (repo images/block-diagram.png):
  - FDA ch0 to 3 = subwoofer VC2, subwoofer VC1, front right, front left.
  - TDA7802 ch4 to 7 = rear right, "tweeter right", rear left, "tweeter left".
  - The connector notes label those last channels as parcel-shelf (rear deck) outputs. **[Confirmed: X560-6/5 and X560-12/11 go to the parcel-shelf speakers X593 and X588, see 01-sop7-schematics.md]** The "tweeter" label in the diagram is probably the author's DSP routing, not the OEM speaker position.
  - Source: [doitaljosh repo](https://github.com/doitaljosh/tesla-model3-premium-amp-re)
- **ICE amp (SR+ MCU, Intel era)**, from an owner teardown thread "SR+ MCU amplifier specs (STMicro Class SB-I)":
  - Two four-channel amplifier ICs on the board, giving 8 channels to the MCU audio-out connector.
  - The chips are ST-marked custom parts. The package matches a TI 36-pin PSOP3. The closest automotive match is TAS5414B-Q1 (4-ch class-D), or a TDA7802-like pinout per another summary.
  - The author notes that "the 8 channel out pins do not match the expected pin layout at the MCU audio connector".
  - Source: [TOO thread 18885](https://www.teslaownersonline.com/threads/sr-mcu-amplifier-specs-stmicro-class-sb-i.18885/) (search extracts only; two extracts disagree on the IC family)
- A System Plus Consulting teardown, as summarized by Tesmanian, lists STMicroelectronics as audio amplifier supplier in the Model 3 HW3 computer module. Source: [Tesmanian](https://www.tesmanian.com/blogs/tesmanian-blog/tesla-model-3-autopilot-hw3-teardown)
- A parts vendor sells a TI **TAS6424E** (4-ch digital-input class-D) as the "audio amplifier IC used in the Tesla Model 3 (refreshed version)" computer board. This is unverified vendor marketing, and "refreshed" may mean Highland. Source: [ecufixtool](https://www.ecufixtool.com/products/tas6424e-tesla-model-3-computer-board-audio-ic-chip)
- Power figures: TeslaTap's peak-power numbers are "Not stated by Tesla, our WAG of peak power". Secondary sites repeat ~200 W / 7 ch (standard) vs ~560 W / 14 ch (premium). Source: [TeslaTap](https://teslatap.com/articles/audio-systems-for-the-model-3/); [tesladiyrepair](https://tesladiyrepair.com/posts/tesla-speaker-audio-upgrade/)
- Part numbers: the only premium-amp PN I found is for **Highland** (2024+): 1782702-00-F. **[Superseded: the pre-Highland amplifier is 1079748-00-F, "AUDIO,AMPLIFIER,EXTERNAL", see 02-tesla-service-docs.md]** go-parts warns that similar-looking Tesla amps have model-specific hardware and software, and that a replacement must be paired via Toolbox. Source: [go-parts (2024 to 2025 amp)](https://www.go-parts.com/garage/audio-amplifier-tesla-3-2024-2025); [eBay listing 178270200F](https://www.ebay.com/itm/137782314701)

### Inferences
- The external amp is premium-only hardware, and the SR+ never had it. Because premium routes the **front door woofers** to the rear amp, the ICE's channels in a premium car are free for the dash/door tweeters, A-pillar mids and center. **[Confirmed: in premium the car computer drives center, dash L/R, door tweeters, headliner speakers and the pedestrian warning speaker, see 01-sop7-schematics.md]** In SR+ the same (or similar) ICE channels drive the door woofers and rear doors instead. **[Confirmed: AMP2_2, AMP2_1, AMP3_2 and AMP2_3, on identical pins, see 01-sop7-schematics.md]** Same box, different harness and config.
- 7 used channels (TeslaTap) and 8 physical channels (teardown/TMC) can both be true. A TMC post maps ch8 to the pedestrian warning speaker, which would leave **no** spare ICE channel in SR+ (see Q3). **[Confirmed: AMP3_4, X175-4/3, feeds the pedestrian warning speaker X602 in all cars, see 01-sop7-schematics.md]**

### Gaps
- Pre-Highland Tesla EPC part numbers for (a) the premium rear amp and (b) the Ryzen car computer: not found (EPC not reachable; searches returned nothing reliable). **[Superseded: (a) is 1079748-00-F according to the service manual parts list; (b) is still open, see 02-tesla-service-docs.md]**
- Manufacturer (ODM) of the rear amp is not identified. Board photos exist in the doitaljosh repo (images/top.jpg) but show no brand name in the notes.
- I found no Munro, greentheonly or ingineerix primary teardown of the audio sections.

## Q3: Does the SR+ (base) ICE amp have unpopulated/disabled channels on the connector? Do they output signal?

### Takeaway
Evidence points to **no usable spare channels** on a base/SR+ configuration. **[Confirmed: all 8 channels are in use, see 01-sop7-schematics.md]** Owners report that the premium-only speakers (front tweeters, A-pillar mids, rear deck) are physically installed (rear deck removed from ~2020) but their wires "did not connect to anything", and that tweeters get "no signal". The best community channel map assigns all 8 ICE channels in SR+ to existing loads. **[Confirmed: same loads in Tesla's schematic, see 01-sop7-schematics.md]** I found no measurement proving live signal on empty ICE cavities in base mode.

### Cited Findings
- SR+ ICE channel map (forum, TMC p.83):
  - ch1 to 2 front dash speakers
  - ch3 to 4 front door woofers
  - ch5 to 6 rear door midrange
  - ch7 center dash
  - ch8 pedestrian (warning) speaker **[Confirmed: all eight loads; Tesla numbers the channels AMP2_1 to 2_4 and AMP3_1 to 3_4, not ch1 to 8, see 01-sop7-schematics.md]**
  - Source: [TMC Hansshow thread p.83](https://teslamotorsclub.com/tmc/threads/hansshow-audio-upgrade-sr.209023/page-83) (search extract)
- A conflicting map on p.9 of the same thread comes from a kit with an "LS 9090A" DSP: ch1 to 2 door tweeters, 3 to 4 dash woofers, 5 to 6 front door woofers, 7 center, 8 sub. The DSP had routing levers, so this map may describe DSP outputs rather than ICE outputs. **[Confirmed: it does not match the car computer's outputs; base has neither tweeter nor subwoofer channels, see 01-sop7-schematics.md]**. Source: [TMC Hansshow thread p.9](https://teslamotorsclub.com/tmc/threads/hansshow-audio-upgrade-sr.209023/page-9) (search extract)
- TOO SR+ guide: the speaker wiring was present but did not connect to anything. **[Confirmed: for SOP7, the segment in harness B on the car-computer side is PAUDIO only, while the speaker-side wiring appears to be physically present, see 01-sop7-schematics.md]** The author said future software updates can't activate the side-mirror tweeters and rear-shelf speakers, and the top A-pillar speakers didn't work in his install. Source: [TOO "Guide: Model 3 SR+ aftermarket to enable speakers and subwoofer"](https://www.teslaownersonline.com/threads/guide-model-3-sr-aftermarket-to-enable-speakers-and-subwoofer-upgrade-install.13059/) (search extract)
- 2021 SR+ wiring changes: front tweeters "preinstalled but not hooked up", rear speakers missing. "The 2021 has some wiring changes so there is no plug for the tweeter on the right side of the car." **[Confirmed: at SOP7 the right tweeter runs through Body Controller Right, X051-19/35 to X053A-31/32, and EVOffer Variant C taps its red and white wires there, see 01-sop7-schematics.md]** For 2021 cars "you now have to insert those 2 pairs of wires with male prongs into some empty slots of already connected larger molex connectors". These are empty **inline** harness cavities used to pass the kit's own wires, not proven live amp outputs. Source: [TMC Hansshow thread p.59](https://teslamotorsclub.com/tmc/threads/hansshow-audio-upgrade-sr.209023/page-59); [TMC "Model 3 tweeters"](https://teslamotorsclub.com/tmc/threads/model-3-tweeters.309494/)
- A Hansshow installer tapped the kit signals from the front woofer channels: "I tapped my signals from L&R front woofers in the Hansshow harness". Others say "the DIY cables double up speakers on the main outputs". Reported results:
  - "the front door tweeters are working now but the A-Pillar midrange do not worked at all"
  - door woofers "very quiet" after some kit versions
  - Sources: [TMC Hansshow thread p.59](https://teslamotorsclub.com/tmc/threads/hansshow-audio-upgrade-sr.209023/page-59); [p.56](https://teslamotorsclub.com/tmc/threads/hansshow-audio-upgrade-sr.209023/page-56); [p.70](https://teslamotorsclub.com/tmc/threads/hansshow-audio-upgrade-sr.209023/page-70)
- Dormant-speaker count by build date: "six dormant speakers in the SR+ (4 speakers if your car was built after March 2020)". Another vendor says rear speakers were removed from SR+ built after July 2020 (cutoff date conflicts). Source: [Drive Tesla Canada](https://driveteslacanada.ca/deals/hansshow-audio-upgrade-tesla-model-3/); [evaca](https://evaca.ca/products/model-3-audio-upgrade-cables-frequency-divider-for-sr)
- Shanghai/China specifics (Zhihu): NCM (三元锂) SR+ "买一根线束接上即可把8个喇叭变为14个" (one harness turns 8 into 14 speakers). For LFP (铁锂) "出厂已经阉割了2个喇叭，只能做到8变12" (2 speakers deleted at the factory, only 8→12 possible). Harness ~199 CNY plus ~150 CNY installation. Single-source forum claim; the "14" for NCM is doubtful given that no sub/rear amp exists. Source: [Zhihu Q481662408](https://www.zhihu.com/question/481662408)
- Autohome: a 2021 SR+ owner manually activated 12 speakers, mostly by 对插 (pass-through plugging) at the computer board. Another says an OTA upgrade is impossible because "硬件线都没接上" (the hardware wires are not even connected). **[Confirmed: the car-computer-side segments are missing in base cars, see 01-sop7-schematics.md]**. Source: [Autohome "21款model 3标续手动升级12喇叭"](https://club.autohome.com.cn/bbs/thread/15726cbb5c14c16f/97591139-1.html); [Autohome "标续model3 音响升级指南"](https://club.autohome.com.cn/bbs/thread-c-5346-88319520-1.html)
- Builder caution: one installer kept the factory tweeters connected because "it's not good for digital amps to be run on partial/no load". A TMC post advises using an amp rather than a passive harness so the OEM amp (integrated in the ECU) is not overloaded, and warns of warranty risk. Source: [TMC "Want to add Speakers, amp and subwoofer…"](https://teslamotorsclub.com/tmc/threads/want-to-add-speakers-amp-and-subwoofer-but-since-tweeters-are-deactivated-with-partial-premium.150756/); [TMC "Model 3 SR+ 2022 sound system upgrade, possible?"](https://teslamotorsclub.com/tmc/threads/tesla-model-3-sr-2022-sound-system-upgrade-possible.256152/)

### Inferences
- The Ryzen-era Hansshow kit is "no controller, frequency divider in harness". That design only makes sense if no dedicated ICE output exists for those speakers. **[Confirmed: there is no such output in the base variant, see 01-sop7-schematics.md]** The tweeters and A-pillar mids are hung in parallel on existing channels (likely the front door woofer and/or dash channels). **[Superseded: the EVOffer kit for this build puts tweeters and A-pillar speakers in parallel with the dash speakers, i.e. on AMP3_1/AMP3_3; the Hansshow kit could not be checked, see 03-products.md]** This lowers the load impedance on those channels: e.g. a 4 Ω woofer ∥ crossover-coupled 4 Ω tweeter means a lower combined impedance at high frequency. That fits the "door woofers very quiet" and "amp too weak" reports.
- "12 instead of 14" on Shanghai LFP cars (Chinese forum) is consistent with the build-date reduction in physically fitted speakers. A late-2021 Shanghai SR+ (likely LFP in EU spec) should be expected to have 4 dormant front speakers (2 tweeters + 2 A-pillar/"surround") and **no** rear deck speakers or sub. **[Confirmed: no subwoofer or parcel-shelf speaker wiring in base cars. The harness and connector X970 to the shelf still exist in every car, because they carry the third brake light, see 02-tesla-service-docs.md]** Verify physically.

### Gaps
- I found no multimeter or oscilloscope measurement on unused ICE connector cavities of an SR+ in "base" config, Intel or Ryzen.
- I found no confirmed ICE connector ID or pin numbering for the Ryzen SR+ **[Superseded: X171, Sumitomo 6098-6203, and X175, Hirose GT25-16DS-HU; full pin table available, see 01-sop7-schematics.md]** (the Hansshow AMD manual labels connectors only as "small 16pin, label 4" etc.). Source: [manuals.plus reproduction of Hansshow 2022 AMD manual](https://manuals.plus/tesla/model-3-2022-amd-sr-diy-premium-audio-upgrade-manual)

## Q4: Ryzen era (late 2021): did SR+ get the LR premium amp with features gated in software?

### Takeaway
I found **no evidence** that 2021 to 2023 Ryzen SR+/RWD cars shipped with the premium rear amp. **[Confirmed: the amplifier and all its wiring are PAUDIO, see 01-sop7-schematics.md]** Owners and Chinese sources consistently report one amplifier (the ICE) and no subwoofer. Speaker presence and harness are the differentiators. Software (gateway config "audioType") selects tuning and routing and must match the hardware. Changing it requires Tesla service tooling, and the public Toolbox cannot edit it.

### Cited Findings
- A 2021 SR+ owner states: "There is no factory sub or sub amp, the factory tweeters aren't active, and there are no rear deck speakers". Source: [DIYMobileAudio "2021 Tesla Model 3 SR+ Installation and Upgrade"](https://www.diymobileaudio.com/threads/2021-tesla-model-3-sr-installation-and-upgrade.457027/) (search extract)
- TMC (SR+ 2022): the Tesla sub amp uses a digital signal the SR+ lacks **[Confirmed: the A2B leg from the overhead console to the trunk is PAUDIO; A2B up to the console is present in all cars, see 01-sop7-schematics.md]**, so a traditional amp fed from analog speaker signals is the workaround. Source: [TMC 256152](https://teslamotorsclub.com/tmc/threads/tesla-model-3-sr-2022-sound-system-upgrade-possible.256152/)
- Chinese: "国产标续版只有一个功放，没有低音炮" (China-built SR+ has only one amplifier, no subwoofer). Source: [Autohome "聊聊国产Model3的音响"](https://club.autohome.com.cn/bbs/thread-c-5346-86943447-1.html)
- Gateway config key "audioType" (id=31) appears in community config lists. One poster describes a premium-audio enum value with a subset option "with no external amp".
  - One 2019 SR+ owner (Intel): "on my 2019 SR plus I changed a bunch of gateway values in the past when service shell worked… one of the things I was able to change was the audio option to premium", then fitted a premium amp and harness.
  - Another poster claims the setting is hard-coded on 2020 and older cars.
  - "the toolbox we have access to cannot modify the configuration"; "there is nothing in toolbox you can turn on to get better sound out of a standard car."
  - Source: [TMC "Toolbox 3 Gateway Configuration Edit on Model 3 / Y?"](https://teslamotorsclub.com/tmc/threads/toolbox-3-gateway-configuration-edit-on-model-3-y.286664/) (and pages [2](https://teslamotorsclub.com/tmc/threads/toolbox-3-gateway-configuration-edit-on-model-3-y.286664/page-2), [4](https://teslamotorsclub.com/tmc/threads/toolbox-3-gateway-configuration-edit-on-model-3-y.286664/page-4), [7](https://teslamotorsclub.com/tmc/threads/toolbox-3-gateway-configuration-edit-on-model-3-y.286664/page-7), [15](https://teslamotorsclub.com/tmc/threads/toolbox-3-gateway-configuration-edit-on-model-3-y.286664/page-15)) (search extracts; conflicting claims)
- On adding the rear amp to an SR, one member says the amp is part of the ICE and the premium system adds a second amplifier: "You can't add this amplifier without modifying the software as well." One user only got sound "after changing the amp setting to 4 channel instead of 2". Some service centers sold the parts (one quote: $295 CAD), others refused. "In some 2020 models they started phasing out the rear speakers and the wiring harness for them in the C-pillar area." Source: [TMC "Upgraded SR Partial Audio to Full Premium"](https://teslamotorsclub.com/tmc/threads/upgraded-sr-partial-audio-to-full-premium.165352/) ([p.4](https://teslamotorsclub.com/tmc/threads/upgraded-sr-partial-audio-to-full-premium.165352/page-4), [p.7](https://teslamotorsclub.com/tmc/threads/upgraded-sr-partial-audio-to-full-premium.165352/page-7), [p.10](https://teslamotorsclub.com/tmc/threads/upgraded-sr-partial-audio-to-full-premium.165352/page-10))
- A related (out-of-era) thread exists on enabling premium audio on 2024+ (Highland) RWD via Toolbox. It is not applicable to pre-Highland but shows that the gating mechanism is configuration-based. Source: [TMC 353111](https://teslamotorsclub.com/tmc/threads/enabling-premium-audio-in-2024-rwd-using-toolbox.353111/)
- An Autohome article claims the Ryzen chip "算力充足，可以适配第三方功放和扬声器" (enough compute to work with third-party amps/speakers). This is marketing-style and unverified. Source: [Autohome ask 22123779](https://www.autohome.com.cn/ask/22123779.html)

### Inferences
- "SR+ 2021 has premium amp but disabled speakers" is **not supported** by any source found. What SR+ cars do have is dormant **speakers** (and, on early cars, some harness stubs), not a dormant amp.
- Even with a used Tesla rear amp, a late-2021 SR+ would need A2B wiring from the ICE via the overhead mic-array chain to the trunk, plus speaker harnesses and a Tesla-side "audioType" change. Whether the SR+ harness contains the A2B leg to the trunk is unknown (see Q5). **[Superseded: it does not; all segments from X299-17/19 to X563-7/8 are PAUDIO, see 01-sop7-schematics.md]**

### Gaps
- I found no Ryzen-specific report (Shanghai or Fremont) of a successful genuine-Tesla-rear-amp retrofit with config change on a 2021 to 2023 SR+/RWD.
- The exact enum values of "audioType" for Model 3 pre-Highland are not verified from a primary DBC or config source.

## Q5: Audio bus: analog speaker-level vs. A2B digital; impact on adding sub/extra speakers

### Takeaway
ICE-to-speaker outputs are **analog speaker-level** from the integrated amp. ICE-to-rear-amp is **digital A2B** (Analog Devices Automotive Audio Bus) over one twisted pair, daisy-chained **car computer → overhead console mic array (FOHC) → rear amp**. **[Confirmed: X175-16/15 to X299-20/18, then X299-17/19 to X563-7/8, see 01-sop7-schematics.md]** It carries an already-processed 8-channel speaker stream (48 kHz, 32-bit) downstream and 3 microphone channels upstream. There is no clean line-level stereo output. Aftermarket amps must use speaker-level inputs, or a DIY A2B master or DSP.

### Cited Findings
- A2B topology: "Car computer -> FOHC mic array -> Rear amplifier". Stream config: Stream 0 "Speakers", 48 kHz, 32-bit, **8 channels**, source = A2B master (car computer), destination = "Tesla Amp Slave Node1". Stream 1 "Microphones", 48 kHz, 32-bit, **3 channels**, source = "Tesla Overhead Console Slave Node0". Source: [doitaljosh/sigmastudio-a2b-tesla-model3 (README, adi_a2b_stream_config.xml)](https://github.com/doitaljosh/sigmastudio-a2b-tesla-model3)
- The rear amp's AD2410 GPIO drives the class-D and class-AB amp data lines. Amp enable and mute are controlled over I2C (PCA9538) by the A2B master, so the ICE configures the rear amp remotely over A2B. Source: [doitaljosh/tesla-model3-premium-amp-re notes/gpio-pins.txt](https://github.com/doitaljosh/tesla-model3-premium-amp-re)
- The rear amp can be driven standalone by a DIY A2B master (EVAL-AD2410WDZ + ADAU1452 DSP or Jetson Nano), with "All channels now work". This proves the amp itself has no Tesla-ICE authentication at the audio level. Source: [doitaljosh/tesla-model3-premium-amp-re README](https://github.com/doitaljosh/tesla-model3-premium-amp-re)
- "there is no way to pull an unadulterated stereo source signal out of the Model 3 (as far as I know)". Source: [Travis Llado, Part 9](https://www.travisllado.com/2019/05/tesla-model-3-stereo-part-9-summary-and.html)
- A Politecnico di Torino thesis tested A2B on a Model 3 with ADI evaluation boards. It reports that audio is "expanded from two channels to four channels to utilize the Tesla Model 3's speaker setup". Source: [PoliTo thesis PDF](https://webthesis.biblio.polito.it/33962/1/tesi.pdf)
- Aftermarket on premium cars: front-channel signals must come from the computer and rear-channel signals from the Tesla rear amp. Source: [Crutchfield](https://www.crutchfield.com/learn/2017-up-tesla-model-3.html)
- TeslaTap's amplifier-installation guide uses a connector (pins 15/16) that "For newer cars with basic audio, this connector is missing", so alternatives are needed on basic-audio cars. Source: [TeslaTap Part 3: Amplifier Installation](https://teslatap.com/modifications/part-3-amplifier-installation/)
- Vendor subwoofer kits often require factory premium (e.g. Alpine PSS-TSUB-T3A "not compatible with Tesla Base Audio system"). Base-audio kits instead bring their own amp/DSP with speaker-level input. Source: [Alpine PSS-TSUB-T3A tech sheet](https://cdn.shopify.com/s/files/1/0625/4677/2191/files/PSS-TSUB-T3A_Tech_Sheet.pdf); [Alpine product page](https://www.alpine-usa.com/product/tesla-model-3-subwoofer-upgrade-pss-tsub-t3a); [Tesland SR kit](https://www.tesland.com/en/tesla-model3-audio-upgrade-e-premium/)

### Inferences
- On SR+, a subwoofer or rear-deck addition needs either (a) an aftermarket amp/DSP with high-level inputs tapped from ICE speaker outputs, typically front/rear door woofers summed, or (b) a genuine rear amp, which only receives a speaker stream if the ICE is configured as premium and the A2B chain extends to the trunk. Option (b) is not a passive "plug in" path.
- The ICE sends per-speaker processed (crossovered/tuned) channels over A2B. So the sub and rear-deck signals only exist when the ICE runs a premium tuning; in base mode there is nothing to forward.

### Gaps
- I could not confirm whether the A2B leg to the trunk is physically present in the SR+ harness. It is needed at least to the overhead console for microphones, but the onward segment to the trunk is unconfirmed. **[Superseded: the leg to the overhead console is in all cars, the onward leg to the trunk only in premium cars, see 01-sop7-schematics.md]**
- I found no Ryzen-specific A2B stream capture (the repos date from 2021 to 2023 and do not state the car's MCU generation).

## Q6: OEM speaker impedance/specs; does swapping in premium speakers need DSP tuning?

### Takeaway
Reported OEM specs:
- 4" mid/full-range drivers (dash, rear doors, rear deck): ~3 Ω, the same part in premium and non-premium.
- 8" door woofers: ~4 Ω.
- 1" tweeters: ~4 Ω.
- Subwoofer: dual voice coil.

Speaker tuning (crossovers, EQ, Immersive) is done in the ICE DSP and is selected by configuration. Physically identical speakers will play the wrong band if hung on a channel tuned for a different driver, unless filtered (passive crossover) or re-tuned (external DSP).

### Cited Findings
- "All Model 3 and Y midrange speakers (front dash, rear door, rear dash) are 3 ohm for both premium and non premium audio systems." Source: [TMC "Speaker Confusion"](https://teslamotorsclub.com/tmc/threads/speaker-confusion.337770/) (search extract)
- Spec breakdown (third-party): 8" front-door woofers 4 Ω / 80 W; 1" tweeters 4 Ω / 25 W; 4" mid/full-range 3 Ω / 33 W; 8" DVC subwoofer, rated (as rendered in search extract) "2×40 ohm, 160 W", likely meaning 2×4 Ω (unverified). Source: [TeslaTap](https://teslatap.com/articles/audio-systems-for-the-model-3/); [bimmer-tech](https://www.bimmer-tech.net/blog/item/221-tesla-model-3-speakers-sound-system); [go-parts speaker guide](https://www.go-parts.com/garage/speaker-tesla-model-3-tesla-model-y-tesla-model-x-2016-2025)
- TeslaTap: the front-center tweeter (where fitted) is passive, on a crossover to the center mid-range. Llado: a capacitor filters lows out of the center tweeter. Source: [TeslaTap](https://teslatap.com/articles/audio-systems-for-the-model-3/); [Travis Llado, Part 9](https://www.travisllado.com/2019/05/tesla-model-3-stereo-part-9-summary-and.html)
- Factory amp designed for low-impedance (3 to 4 Ω) speakers. Source: [tesladiyrepair](https://tesladiyrepair.com/posts/tesla-speaker-audio-upgrade/)
- Some owners reported that Immersive Sound did not work as on premium in Partial Premium cars. A UK review describes Partial Premium as 7 speakers and Premium as 14 with full Immersive. Source: [Tesla Forums "Standard Range Partial Premium Owners question"](https://forums.tesla.com/discussion/162108/standard-range-partial-premium-owners-question); [TotallyEV](https://totallyev.net/tesla-model-3-audio-review-standard-vs-premium-audio-comparison/)
- A DIY guide warns to use a high-pass filter or bass blocker when powering tweeters from an amp. Source: [TMC "Want to add Speakers…"](https://teslamotorsclub.com/tmc/threads/want-to-add-speakers-amp-and-subwoofer-but-since-tweeters-are-deactivated-with-partial-premium.150756/) (search extract)

### Inferences
- Because 4" mids are 3 Ω and paralleling a crossover-coupled 4 Ω tweeter drops the high-frequency load, passive "activation" harnesses load the ICE amp channels below their design impedance at treble frequencies. That is a plausible reason for the reported level and balance problems.
- Premium-equivalent sound needs the premium tuning in the ICE, which presumes the premium hardware topology (rear amp + A2B). Otherwise an external DSP must provide the crossovers and EQ.

### Gaps
- I found no official Tesla speaker specs (impedance/power) for pre-Highland Model 3. All numbers are third-party, and the subwoofer coil impedance is unclear.
- I found no evidence on whether a Ryzen SR+ ICE contains premium tuning files that could be selected without hardware changes.

## Q7: Official Tesla wiring diagrams (service.tesla.com): connectors, pinouts, premium-only channels

### Takeaway
Tesla's public Electrical Reference contains separate "Audio Base" and "Audio Premium" circuit pages and connector pages, including the premium amplifier and tuner connectors (X560 to X563 range per search extracts). These are the authoritative source for channel assignments by build ("prog"/SOP). I could not open the PDFs in this session; only titles and snippets were seen. **[Superseded: read directly afterwards; for this car the sheets are "Audio" and "Audio, Premium Amp" in prog-187, and the amplifier connectors are X560, X561 and X563, see 01-sop7-schematics.md]**

### Cited Findings
- Premium audio schematic PDF (prog-20), with twisted pairs "TWIST_AMP01-A … TWIST_AMP05-A". The PAUDIO amp connectors list rear, parcel-shelf and front-door outputs and both subwoofer voice coils. Source: [service.tesla.com audio_premium_2_2_print.pdf](https://service.tesla.com/docs/Model3/ElectricalReference/prog-20/interactive/pdf/audio_premium_2_2_print.pdf?v=44b6a894b3)
- LHD audio schematic PDF (prog-233): twisted pairs "TWIST_AUD65_A-A, TWIST_AUD31-A, …". Source: [service.tesla.com audio_lhd_print.pdf](https://service.tesla.com/docs/Model3/ElectricalReference/prog-233/interactive/pdf/audio_lhd_print.pdf)
- Interactive schematics index with "Audio Base" entries (e.g. speaker connectors X568, X578, X595). Source: [service.tesla.com Schematics prog-20](https://service.tesla.com/docs/Model3/ElectricalReference/prog-20/interactive/html/index.html?searchElem=380251&page=38)
- Connector reference pages (various SOPs) cover audio-related connectors, e.g. X563 (SOP9), X567 (SOP5), X051 (SOP8). Search extracts place the premium amp and radio tuner connectors in X560 to X563. Source: [X563 SOP9](https://service.tesla.com/docs/Model3/ElectricalReference/prog-333/connector/x563/); [X567 SOP5](https://service.tesla.com/docs/Model3/ElectricalReference/prog-56/connector/x567/); [X051 SOP8](https://service.tesla.com/docs/Model3/ElectricalReference/prog-233/connector/x051/)
- A TMC owner, citing the Tesla circuit reference: the separate PAUDIO amp drives the front door woofers, rear doors, parcel shelf and subwoofer, while the main unit (ICE) drives the door tweeters (and front dash/A-pillar per another post). **[Confirmed: exactly this split, see 01-sop7-schematics.md]**. Source: [TMC "Model 3 Performance sound system upgrade"](https://teslamotorsclub.com/tmc/threads/model-3-performance-sound-system-upgrade.260697/); [TMC Hansshow thread p.59](https://teslamotorsclub.com/tmc/threads/hansshow-audio-upgrade-sr.209023/page-59)

### Inferences
- For a late-2021 Shanghai Ryzen SR+, the user should open the Electrical Reference for the matching prog/SOP (Ryzen-era SOP, not prog-20, which is early). Compare "Audio Base" against "Audio Premium" for the ICE audio connector: which cavities are populated in base, and whether an A2B pair to the trunk exists in base. This is the decisive primary check that this research could not perform. **[Superseded: done; no separate cavities in base, the same pins feed other speakers, and there is no A2B pair to the trunk, see 01-sop7-schematics.md]**

### Gaps
- I could not access PDF contents: connector IDs and pin numbers for the ICE audio connector in base vs. premium, and which pins are premium-only, remain unverified here. **[Superseded: all read from the SOP7 schematic and connector reference, see 01-sop7-schematics.md]**
- The mapping of service.tesla.com "prog-###" numbers to production dates/SOPs (to choose the late-2021 Shanghai Ryzen variant) was not established. **[Superseded: SOP7 = prog-187 = Shanghai 2021-11-12 to 2023-08-31, see 01-sop7-schematics.md]**
