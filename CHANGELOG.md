# Changelog

## 2026-12-30

**Safety corrections in the build plan and tweeter guide**
- Added the missing end of Tesla's Li-ion power-down procedure: unplug the high voltage controller connector and measure below 1 V at the DC passthrough. The first version stopped after "wait 2 minutes" without saying that steps were left out.
- Removed the claim that the airbag circuits are de-energised after 2 minutes. It had no source.
- Added the matching power-up order (high voltage controller harness first, battery connector last).
- Added safety glasses for the rear seat bolster and the new clip for the middle A-pillar trim, both required by Tesla.
- Added brake switch and CAN wires to the "never tap" table of connector X936, and a complete cavity list.
- The pedestrian warning test no longer has a person standing in front of the car.

**Other corrections**
- Fit of the EUR 1,649 set: downgraded from "proven" to "plausible, not confirmed". The manufacturer describes one connector pair, the car has two, and the stated model years start four months after this car was built.
- Research report: harness price, kit price and combined cost of stages 1 and 3 corrected; removed the claim that the amplifier set makes the tweeter stage superfluous.
- Parcel shelf mount: noted that EVOffer's own pages contradict each other.
- Posi-Tap PTA2022: marked as an open question. It needs a wire outside diameter of at least 1.65 mm, which Tesla does not publish.
- Parts total for the tweeters excludes the Posi-Taps, whose price was never checked.
- The 50 A fuse: the calculated full-power peak of 49 A is just below its rating. The first version said the current never gets near it.
- The substitute nut for the DC/DC stud was dropped from the shopping list; only the Tesla part is listed.

**Repository**
- Translated everything from German to English, marked superseded claims in the early notes, added README, SOURCES and this file.

## 2026-12-09

**Decisions**
- Amplifier MATCH UP 10DSP MK2 with harness PP-TES 1.7B Ryzen: the only plug-in combination found for Ryzen cars with base audio.
- Subwoofer Steg MT9 instead of the Long Range factory subwoofer: more power, and no hard-to-find connector.
- Tweeters through 8.2 µF + 1.5 Ω on the dash channels instead of in parallel.
- Headliner speakers stay off; parcel shelf is not retrofitted.
- Recommended order changed to tweeters first, amplifier set only if bass is missing: at low listening volume the extra amplifier power is barely audible.

**Corrections**
- "Every speaker gets its own channel, including the parcel shelf" was wrong. The only Ryzen harness has ten channels and cannot drive the inactive speakers.
- The EUR 119 harness quoted in the first report is the Intel version. The Ryzen version costs EUR 129.
- The wire warnings for X175, X053A and X936 first covered only part of the same-coloured wires, and missed the accelerator pedal wires.
