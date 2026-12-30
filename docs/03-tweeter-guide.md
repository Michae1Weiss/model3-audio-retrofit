# Tweeter guide: connecting the two dormant tweeters without a new amplifier

> **Status: desk research, never carried out on a car.** Nobody has built or tested this. Pins, colours and wire sizes come from Tesla's documents; loads and power levels come from a simplified model.
>
> **Do not start until the low-voltage system is proven to be off (below 1 V, step B).** That check happens next to high-voltage components. If you are not trained for it, have a workshop with high-voltage qualification do that part.

> **On hold since 2026-12-30: do not connect the left tweeter.** Three owners report that it already plays warning sounds in base cars, probably from the left body controller, on the same wires (X936 cavities 4 and 18). Connecting a second source could disturb a safety warning or damage an output. First measure what the body controller does ([options compared, section 5](04-options-compared.md#5-the-left-tweeter-is-probably-not-silent)). The [build plan](02-build-plan.md) now starts with the amplifier instead.

Car: Model 3 SR+ (Shanghai, AMD Ryzen, built in April 2022, left-hand drive, Li-ion 16 V low-voltage battery, base audio). Written 2026-12-09, corrected 2026-12-30 (see [CHANGELOG](../CHANGELOG.md)).

This was planned as the small first stage of the [build plan](02-build-plan.md); it is now a possible later step. It connects only the two tweeters in the mirror triangles, directly to the car computer. Amplifier and subwoofer come later, if bass is still missing. Everything installed here can stay in place.

Pins, wire colours and cross-sections are from Tesla's connector list for this build phase ([prog-187](https://service.tesla.com/docs/Model3/ElectricalReference/prog-187/interactive/json/connector_reference_export.json)). The load calculation is in [`calculations/tweeter_on_mcu.py`](../calculations/tweeter_on_mcu.py).

---

## 1. What you build

```
Car computer, dash-left channel (X175 cavities 9/10)
   ├── dash speaker left (as today)
   └── NEW: cable with crossover (8.2 µF + 1.5 Ω in the plus wire) ──► tweeter left

Car computer, dash-right channel (X175 cavities 14/13)
   ├── dash speaker right (as today)
   └── NEW: cable with crossover (8.2 µF + 1.5 Ω in the plus wire) ──► tweeter right
```

The **crossover** is one capacitor and one resistor in series. The **capacitor** passes only high notes; it keeps out DC and the bass that would destroy the tweeter. The **resistor** makes the tweeter about 2 dB quieter so it does not sound harsh.

The factory wires are tapped with **Posi-Taps**, screw-on connectors whose needle pierces the insulation from the side. The wire is not cut. After removal, a pinhole remains.

> **Under review:** the owner wants a fully reversible installation. An option without piercing factory wires is described in [note 09](../research/09-car-measurements.md). It is not confirmed yet. Do not order parts before that is settled.
>
> **Measured on 2026-12-30:** the dash channels do carry treble, so the tweeters will receive a signal.

---

## 2. Risk assessment

| Question | Answer | Basis |
|---|---|---|
| Will the car detect a fault? | Probably not. Amplifier chips of this family can check the speaker with DC (1.3 to 30 Ω counts as normal). The capacitor blocks DC, so such a check sees the same speaker as today. The chip in the Ryzen computer is not publicly documented | TDA7803A datasheet, "Lop Normal load det. 1.3 … 30 Ω" ([doitaljosh](https://github.com/doitaljosh/tesla-model3-premium-amp-re)); used as a proxy |
| Will the car computer be overloaded? | In the model the channel stays at about 3.7 Ω for bass and midrange and falls to 2.4 to 2.7 Ω only around 10 kHz and above. Tesla's own centre channel is built the same way (midrange plus tweeter behind a capacitor) and comes out at 2.0 to 2.3 Ω in the same model, for assumed capacitor values of 4.7 to 10 µF. Over 20,000 random speaker variations the lowest load is typically 2.5 Ω and in the worst 1 % about 1.9 Ω or less ([script](../calculations/tweeter_monte_carlo.py)) | own calculation; centre speaker: "with a capacitor filtering lower frequencies out of the tweeter" ([Llado, part 9](https://www.travisllado.com/2019/05/tesla-model-3-stereo-part-9-summary-and.html)) |
| Will the tweeter survive? | Rated 25 W. Worst case, a continuous 10 kHz tone with the channel fully driven and clipping: 12 to 17 W. With music at normal volume below 1 W (estimate) | own calculation; rating from [TeslaTap](https://teslatap.com/articles/audio-systems-for-the-model-3/) |
| Will the resistor survive? | Rated 10 W; 6 to 8 W in the same worst case | own calculation |
| Is it the right channel? | EVOffer connects the tweeters to the dash channels for exactly this build phase, apparently without a crossover. One owner measured much more distortion above 1 kHz with such a harness | [EVOffer variant C](https://evoffer.gitbook.io/evoffer-installation-guide/model-3/speaker-activation-wire-variant-c) ("connecting the front dash speakers parallel with the tweeter"); TMC measurement (search extract only) |
| Software updates | After update 2023.26, owners with a Hansshow kit reported muffled sound; a Tesla service centre fixed one case by removing the kit. Cars without a kit were affected too, so the cause is not proven | [TeslaNorth, 2023-08-28](https://teslanorth.com/2023/08/28/tesla-model-3-rwd-muffled-audio-fix-hansshow/) |
| Warranty | The pinholes are a modification of the factory harness. In the case above Tesla did not cover the repair. Remove the taps before a service visit for audio or electrical faults (section 8) | TeslaNorth, as above |

**The real danger is tapping the wrong wire.** All three connectors contain other wires in the same colours: data buses, window motors and, in the blue connector, the **accelerator pedal sensor**. A wire may be tapped only if cavity number, colour, thickness **and** measured resistance all match section 4.

---

## 3. Shopping list

### Parts

| # | Part | Source | Price | Stock on 2026-12-09 |
|---|---|---|---|---|
| 1 | 2 × film capacitor **8.2 µF, 250 V, polypropylene (MKP)**, axial, 20 × 46 mm | SoundImports: [Dayton Audio DMPC-8.2](https://www.soundimports.eu/de/dayton-audio-dmpc-82.html) | 2 × EUR 3.45 | 10+ |
| 2 | 2 × resistor **1.5 Ω, 10 W** | SoundImports: [Dayton Audio DNR-1.5](https://www.soundimports.eu/de/dayton-audio-dnr-15.html) (alternative: [DPR10-1.5](https://www.soundimports.eu/de/dayton-audio-dpr10-15.html), EUR 2.99) | 2 × EUR 1.99 | 8 |
| 3 | optional: 2 × resistor **2.7 Ω, 10 W**, if the tweeters are too bright (section 6) | SoundImports: [Dayton Audio DNR-2.7](https://www.soundimports.eu/de/dayton-audio-dnr-27.html) | 2 × EUR 1.99 | in stock |
| 4 | 10 × **Posi-Tap PTA2022** (8 needed, 2 spare). Manufacturer: "Taps 20 gauge wire", wire outside diameter 1.65 to 1.85 mm, one 18 gauge (0.75 mm²) accessory lead. **Open question:** the eight wires are 0.5 mm² (about 20 gauge), but Tesla does not publish their outside diameter. If the insulation is thinner than 1.65 mm, this Posi-Tap does not fit. The seating test in step E3 decides | car audio trade; search for "PTA2022" | not checked | n/a |
| 5 | 3 m speaker cable **2 × 0.75 mm²** with one marked wire | car audio or hardware store | EUR 3 to 5 (estimated) | n/a |
| 6 | 10 × heat-shrink butt connector, **red (0.5 to 1.5 mm²)** | hardware store | EUR 5 (estimated) | n/a |
| 7 | adhesive heat-shrink tubing (3:1), fabric harness tape, cable ties | hardware store | EUR 10 (estimated) | n/a |
| 8 | new clips for middle and lower A-pillar trim (lower: Tesla 1117701-00-A), lower B-pillar trim and rear sill trim; new bracket for the right rear seat bolster (Tesla 1111033-00-E, single use) | Tesla Service or a clip set | EUR 20 (estimated) | n/a |

**Do not buy:** electrolytic capacitors (including electrolytic "bass blockers"), activation harnesses (EVOffer, Hansshow, Tesland), Y-cables.

### Tools

| Tool | Purpose | Price |
|---|---|---|
| Multimeter with resistance and DC voltage ranges | verify every wire and prove that the power is off. **Mandatory** | EUR 20 to 30 (estimated) |
| Two back-probe needle tips | measure into connectors from behind | EUR 10 (estimated) |
| Plastic trim levers | e.g. Bünde CHS13503 | EUR 29 |
| Crimping tool for insulated connectors, wire stripper, side cutter | build the crossover | EUR 25 (estimated) |
| Heat gun | heat-shrink tubing, at home on the bench only | EUR 25 (estimated) |
| **Safety glasses** | Tesla requires eye protection for the seat bolster clips | n/a |
| Head torch, tape and pen, phone camera | n/a | n/a |

**Total:** parts about EUR 50 plus Posi-Taps and shipping (neither checked); tools about EUR 110 if you own none.

---

## 4. The right wires, and the dangerous ones next to them

All eight correct wires are **0.5 mm²**. Data and sensor wires next to them are thinner (0.35 mm² or less); the window motor wire is thicker (1.5 mm²). The difference between 0.5 and 0.35 mm² is hard to see, so the measurement decides. Cavity numbers are usually moulded onto the connector in tiny print; take a photo and enlarge it.

### Connector X175: black, 16-way, bottom right of the car computer (behind the passenger footwell cover)

| Cavity | Colour | Function | |
|---|---|---|---|
| **9** | **yellow (YE)** | dash **left, plus** | **tap** |
| **10** | **violet (VT)** | dash **left, minus** | **tap** |
| **14** | **tan (TN)** | dash **right, plus** | **tap** |
| **13** | **black (BK)** | dash **right, minus** | **tap** |
| 6 | yellow, 0.35 mm² | CAN data bus | **never** |
| 12 | yellow, 0.35 mm² | radio data line (Ethernet) | **never** |
| 16 | tan, 0.35 mm² | audio data line (A2B) | **never** |
| 3 / 4 | blue / white, 0.5 mm² | pedestrian warning speaker (legally required) | **never** |

**Measurement with the connector unplugged:** 9 to 10 and 14 to 13, about **2.5 to 3.5 Ω** each.

### Connector X053A: white, front right door harness, plugged into the right body controller at the A-pillar (upper right of the footwell)

| Cavity | Colour | Function | |
|---|---|---|---|
| **31** | **white (WH), 0.5 mm²** | tweeter **right, plus** | **tap** |
| **32** | **red (RD), 0.5 mm²** | tweeter **right, minus** | **tap** |
| 16 | white, 0.13 mm² | mirror adjustment | **never** |
| 2, 13 | red, thin | mirror heating, window switch | **never** |
| 34 | red, 1.5 mm² | window motor | **never** |

**Measurement with the connector plugged in:** 31 to 32, about **3 to 4 Ω**.

### Connector X936: blue, 26-way, right inner sill directly in front of the B-pillar base (the lower of two stacked connectors)

Work on the half in which cavities 4 and 18 are populated (X936F); its wires continue to the left body controller. According to Tesla's schematic these cavities are populated in the other half only in premium cars.

| Cavity | Colour | Function | |
|---|---|---|---|
| **4** | **black (BK), 0.5 mm²** | tweeter **left, plus** | **tap** |
| **18** | **violet (VT), 0.5 mm²** | tweeter **left, minus** | **tap** |
| 26 | black, 0.5 mm² | rear door left, minus | never |
| **21** | violet, 0.35 mm² | **accelerator pedal sensor** | **never** |
| 12 | violet, 0.35 mm² | audio data line (A2B) | never |
| 2, 6, 8, 9, 16 | various, 0.35 mm² | **accelerator pedal sensor** | **never** |
| 3 | tan, 0.35 mm² | **brake switch** | **never** |
| 7/20, 10/22 | various, 0.35 mm² | CAN data buses | **never** |
| 5/19, 11/23 | green/grey, white/brown | headliner speakers (stay off) | never |
| 25 | white, 0.35 mm² | crash signal from the restraint control module | **never** |

**Measurement with the connector plugged in:** 4 to 18, about **3 to 4 Ω**.

---

## 5. Procedure

Allow a full day; 4 to 6 hours of actual work for a first-timer (estimated).

### A. At home: check the car, build the crossovers

1. On the touchscreen, **Controls > Software > Additional Vehicle Information** must show "AMD Ryzen" and a lithium-ion low-voltage battery. With a lead-acid battery step B does not apply: stop.
2. Cut the cable: **1.0 m** (right) and **2.0 m** (left). This is longer than needed; it is trimmed in the car.
3. On one end of each cable, cut the **marked wire** 10 cm from the end. Insert **capacitor** and **resistor** in series into the gap. That makes three joints: wire, capacitor, capacitor, resistor, resistor, wire.
4. For each joint: shorten component leads to about 15 mm, strip 7 mm of wire, crimp both in a red butt connector, shrink its sleeve. Every joint must survive a firm pull.
5. Cover bare component leads with heat-shrink tubing. Leave the **ceramic body of the resistor uncovered**: it is an insulator and may get hot at very high volume.
6. The **other wire** stays uninterrupted.
7. Check with the multimeter: the uninterrupted wire reads below 1 Ω end to end. The wire with the crossover shows no continuity; that is correct, the capacitor blocks DC.
8. Label the cables "Tweeter L, crossover → X175" and "Tweeter R, crossover → X175". The crossover always sits at the car computer end.

### B. Switch the low-voltage system off, and prove it

Follow Tesla's own page: [12V/LV Power, "Disconnect (Li-Ion)"](https://service.tesla.com/docs/Model3/ServiceManual/en-us/GUID-E11A35CC-1803-41C5-87F0-D7868FA3E51F.html). The list below summarises it and does not replace it. Read the warnings there first: closed windows may shatter when a door is opened, closed doors may lock you out, and airbags do not deploy while the power is off.

1. Unplug the charging cable. Move both front seats fully forward. Remove the rear seat cushion and unplug its connectors ([Tesla](https://service.tesla.com/docs/Model3/ServiceManual/en-us/GUID-30CF51D6-0EA2-4E8B-B915-2AF7156E608B.html)); the measuring point is underneath.
2. Switch the climate control off and wait at least 30 seconds.
3. Open boot and front trunk. Open all doors and lower all windows. Then do not move the windows for at least 1 minute. Put a shop towel through each rear door striker so the doors cannot latch.
4. **Controls > Safety > Power Off.**
5. Remove the rear underhood apron.
6. Unplug the low-voltage battery: release the green locking tab, pull the black lock outwards, pull the connector up.
7. Disconnect the first responder loop.
8. Wait **2 minutes** for the circuits to discharge.
9. Set the multimeter to DC voltage and check it on the low-voltage battery. Below 13 V or above 16 V it is not measuring reliably according to Tesla and must not be used. At 0 V the battery may have switched off internally; test the meter on another 12 V battery.
10. **High-voltage area, trained persons only:** unplug the harness from the high voltage controller connector in the ancillary bay and fit the protective cap.
11. **High-voltage area, trained persons only:** measure at the DC passthrough. **Continue only below 1 V.** Above 10 V, wait 2 minutes and measure again. If it stays above 10 V, the converter is still feeding the low-voltage system: stop.

Never touch orange cables or the high-voltage cap.

### C. Remove the trim (right side)

Tesla's pages show the left side; work mirror-inverted. Take a photo before releasing anything. Collect the clips.

1. Passenger footwell cover; unplug footwell light and emergency speaker ([Tesla](https://service.tesla.com/docs/Model3/ServiceManual/en-us/GUID-B1021D27-F10C-490E-B5DE-FC92351E561D.html)).
2. Right instrument panel end cap ([Tesla](https://service.tesla.com/docs/Model3/ServiceManual/en-us/GUID-F966829B-F227-486B-9AE8-55F4F733BE58.html)).
3. Right middle A-pillar trim ([Tesla](https://service.tesla.com/docs/Model3/ServiceManual/en-us/GUID-E1DDEA4B-6FBC-438D-997F-B3BD26910740.html)). The curtain airbag is above it: touch nothing up there and route no cable there.
4. Right lower A-pillar trim ([Tesla](https://service.tesla.com/docs/Model3/ServiceManual/en-us/GUID-2B48046D-F15C-4E02-B2C9-82D80BB25389.html)). X175 and X053A are now accessible.
5. Right rear seat bolster, **wearing safety glasses**: the retaining clips can come loose. Discard the plastic bracket ([Tesla](https://service.tesla.com/docs/Model3/ServiceManual/en-us/GUID-0DB2EA0B-A402-452D-B5EE-2835EC698120.html)).
6. Right rear sill trim ([Tesla](https://service.tesla.com/docs/Model3/ServiceManual/en-us/GUID-F372D367-AB8B-406C-9CCE-00C7545B7802.html)).
7. Right B-pillar trim, upper part first, then lower ([Tesla](https://service.tesla.com/docs/Model3/ServiceManual/en-us/GUID-827B04DC-BFCC-4644-9AC0-D795A4F659BC.html)). The blue connector X936 is now accessible.

### D. Measure before tapping anything

1. Set the multimeter to its lowest resistance range. Touch the tips together and note the value, typically 0.2 to 0.5 Ω. Subtract it from every reading.
2. Unplug **X175** from the car computer: open the lock, pull on the housing, never on the wires. Back-probe into the cavities:
   - 9 (yellow) to 10 (violet): **2.5 to 3.5 Ω**
   - 14 (tan) to 13 (black): **2.5 to 3.5 Ω**
3. **X053A** stays plugged in: 31 (white) to 32 (red): **3 to 4 Ω**.
4. **X936** stays plugged in: 4 (black) to 18 (violet): **3 to 4 Ω**.
5. **Continue only if all four readings are right.** If a tweeter pair is open, that wiring is missing in this car. Then install nothing, not even on the other side: a single tweeter shifts the stereo image. Reassemble the car.
6. Mark the eight correct wires with tape directly behind the connector.

### E. Tap the wires

1. Unwrap harness tape until the marked wire is exposed. Follow it with your fingers from the connector so that you stay on the same wire.
2. Place the Posi-Taps at least **5 cm behind the connector** and staggered so they do not touch. Follow the leaflet supplied with them.
3. **Seating test:** the Posi-Tap must not slide on the factory wire. If it slides, the wire is too thin for this model: remove the tap, cover the pinhole with insulating tape and stop. Do not improvise.
4. Connections, always **plus to plus**:

| Cable | Wire with crossover (crossover end at X175) | Uninterrupted wire |
|---|---|---|
| Tweeter right (X175 to X053A) | X175 **14** tan → X053A **31** white | X175 **13** black → X053A **32** red |
| Tweeter left (X175 along the right sill to X936) | X175 **9** yellow → X936 **4** black | X175 **10** violet → X936 **18** violet |

5. Route the cable to X936 alongside the factory harness under the sill trim, never across a seat rail, seat belt buckle or metal edge. Trim excess length before fitting the second Posi-Tap.
6. Fix the crossovers to the harness next to the car computer with cable ties. Not on the carpet, not on the glovebox mechanism.
7. Rewrap the harness with new fabric tape.

### F. Check while the power is still off

1. X175 still unplugged: 9 to 10 and 14 to 13 must still read **2.5 to 3.5 Ω**.
2. X053A 31 to 32 and X936 4 to 18 must still read **3 to 4 Ω**. A reading near 0 means a short circuit in the new cable: find and fix it.
3. Ground check: from each of the eight tapped wires to a bare body bolt there must be **no continuity**. None of these wires may ever touch ground: the outputs are bridged, so the minus wire carries signal too.
4. Plug **X175** back in until the lock clicks. Pull on the housing: it must not come off.

### G. Power on and listening test

1. Restore the power in the order of Tesla's section "Connect (Li-Ion)" on the page linked in step B: remove the cap and reconnect the high voltage controller harness (trained persons only), foam cover, rear seat cushion with its connectors, **then the first responder loop, and only then the low-voltage battery connector**. Before that, also reconnect footwell light and emergency speaker.
2. Wake the car. There must be no warning on the screen.
3. Set tone controls to 0 and volume to 3 of 11, play music with cymbals or vocals.
4. Balance fully left: with your ear at the left mirror triangle, the tweeter plays quietly. Repeat on the right. Balance back to centre.
5. Raise the volume slowly to a little above the highest level you ever use: no scratching, no crackling.
6. **Check the pedestrian warning sound**, because it runs through the same connector X175. Drive at walking pace on private ground with a second person standing safely to the side. If there is no sound, stop and check X175.

### H. Refit the trim

Reverse order of step C. Tesla requires new clips on the middle and lower A-pillar trim, the lower B-pillar trim and the rear sill trim when they are reused, and a new bracket on the bolster. Door seals must overlap the trim. Rear seat cushion: thread the belt buckles through, engage the front tabs, push-and-pull test. Footwell cover last.

---

## 6. Fine-tuning after a few days

- **Too bright:** first lower the treble in Tesla's equaliser. If that is not enough, swap the 1.5 Ω resistors for 2.7 Ω. The tweeter then plays about 4 dB instead of 2 dB quieter, and its worst-case power drops to 8 to 10 W (calculated).
- **Too little treble:** leave it. Less than 1.5 Ω makes the tweeter louder and loads it more.

---

## 7. Troubleshooting

Every repair starts with step B, including the voltage check.

| Symptom | Action |
|---|---|
| Warning on the screen | power off, check that X175 is fully seated, check the pedestrian warning sound |
| A dash speaker no longer plays | turn the volume down at once, power off, remove the Posi-Taps on that side, repeat step F |
| A tweeter stays silent | a Posi-Tap probably has no contact: power off, check, refit |
| Crackling or dropouts | as above |
| Everything sounds muffled after an update | remove the installation (section 8) and compare |

---

## 8. Removal, also before service visits for audio or electrical faults

1. Power off as in step B.
2. Trim off as in step C.
3. Unscrew all eight Posi-Taps and take out the cables.
4. Cover every pinhole with two layers of insulating tape.
5. Power on as in step G, then refit the trim.

The wiring is then back to factory function; the taped pinholes remain.

---

## Sources

- Tesla Electrical Reference prog-187, connector list: https://service.tesla.com/docs/Model3/ElectricalReference/prog-187/interactive/json/connector_reference_export.json
- Tesla Service Manual Model 3: 12V/LV Power [GUID-E11A35CC](https://service.tesla.com/docs/Model3/ServiceManual/en-us/GUID-E11A35CC-1803-41C5-87F0-D7868FA3E51F.html) and the trim procedures linked in steps B and C
- Posi Products catalogue (PTA2022: "Taps 20 gauge wire", tap O.D. 1.65 to 1.85 mm): https://cdn.shopify.com/s/files/1/0940/9730/files/posi_products_catalog.pdf
- SoundImports product pages, accessed 2026-12-09: [DMPC-8.2](https://www.soundimports.eu/de/dayton-audio-dmpc-82.html), [DNR-1.5](https://www.soundimports.eu/de/dayton-audio-dnr-15.html), [DPR10-1.5](https://www.soundimports.eu/de/dayton-audio-dpr10-15.html), [DNR-2.7](https://www.soundimports.eu/de/dayton-audio-dnr-27.html)
- EVOffer variant C: https://evoffer.gitbook.io/evoffer-installation-guide/model-3/speaker-activation-wire-variant-c
- TeslaTap, speaker data: https://teslatap.com/articles/audio-systems-for-the-model-3/
- Travis Llado, part 9: https://www.travisllado.com/2019/05/tesla-model-3-stereo-part-9-summary-and.html
- TDA7803A datasheet: https://github.com/doitaljosh/tesla-model3-premium-amp-re
- TeslaNorth, muffled audio after an update: https://teslanorth.com/2023/08/28/tesla-model-3-rwd-muffled-audio-fix-hansshow/
