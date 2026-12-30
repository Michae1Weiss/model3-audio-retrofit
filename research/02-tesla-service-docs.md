# Build plan from Tesla documentation: Model 3 SR+ RWD, Shanghai from 2021-11-12 (SOP7 / prog-187), LHD, base audio

As of: 2026-12-09. All facts read directly from Tesla files (URL + quote). **[Inference]** = own conclusion, not confirmed by Tesla.

Abbreviations: ER = Electrical Reference prog-187 (`https://service.tesla.com/docs/Model3/ElectricalReference/prog-187/`), SM = Service Manual (`https://service.tesla.com/docs/Model3/ServiceManual/en-us/`), JSON = `…/prog-187/interactive/json/connector_reference_export.json`, VCRIGHT/VCLEFT/VCFRONT = Body Controller Right/Left/Front.

Data sources that proved particularly productive:
- SM full text of all 1247 pages: `https://service.tesla.com/docs/Model3/ServiceManual/en-us/index.json` (field `bodytext`, without torques)
- SM parts lists per procedure: `https://service.tesla.com/docs/Model3/ServiceManual/en-us/parts-and-tools.json` (part numbers + description; lists are grouped per chapter, not per step)
- Torques only in the HTML pages (`GUID-….html`, table "Torque Specifications")
- ER location images: `https://service.tesla.com/docs/Model3/ElectricalReference/prog-187/locations/<connector>.jpg` (path from the SVG attribute `location_path="../../locations/X936M.jpg"`)

---

## 1. Location of connectors and ground points (location images viewed)

All images: `https://service.tesla.com/docs/Model3/ElectricalReference/prog-187/locations/<name>.jpg`

| Connector | Image | Description of the location (from the image) |
|---|---|---|
| X171 (MCU LHD, Sumitomo 6098-6203, white) | X171.jpg | Passenger footwell, bulkhead (image shows the body without MCU/glovebox). Connector hangs on a short branch roughly centre-right on the bulkhead, to the left of the vertical main harness trunk at the right A-pillar, at the height of the upper footwell = installed position of the car computer behind the glovebox. |
| X175 (MCU LHD, Hirose GT25-16DS-HU, black) | X175.jpg | Same place, also a short branch to the left of the vertical trunk at the right A-pillar, slightly lower than X171. **[Inference]** Matches EVOffer "two connectors located at the bottom right [of the MCU]". |
| X050B (VCRIGHT, PREMIUM_AMP_ECU) | X050B.jpg | Upper end of the vertical harness trunk in the right footwell side wall, below the transition from A-pillar to cowl = installation location of the Body Controller Right. |
| X051 (VCRIGHT) | X051.jpg | Likewise at the upper right in the passenger footwell, on the VCRIGHT bracket (drawn transparent) at the right A-pillar. |
| X053A (VCRIGHT, front right door harness) | X053A.jpg | Image shows the right front door from the inside: connector at the end of the door harness, which leaves the door through the grommet on the hinge side (front edge) and plugs directly into VCRIGHT at the A-pillar. |
| X936M/X936F (blue, Yazaki 7286/7287-1918-90) | X936M.jpg, X936F.jpg | **Not in the kick panel**, but on the **right inner sill directly in front of the foot of the right B-pillar** (lower of two stacked connectors; X935M above it). Cross-check: X926M.jpg (right rear door) shows the same view, X926M sits in the pass-through of the right B-pillar. Access **[Inference]**: lower B-pillar trim RH (+ possibly lower A-pillar trim RH / carpet edge). **[Correction 2026-12-30: the first version saw a contradiction with EVOffer here. There is none; EVOffer also places the blue connector at the right B-pillar.]** |
| X935M | X935M.jpg | Upper connector of the same stack on the right sill in front of the B-pillar. |
| X981M/F (blue, to the headliner) | X981M.jpg | **Left** footwell/kick area: on the vertical trunk at the left A-pillar (VCLEFT side), at about half height. |
| X565 (front left tweeter) | X565.jpg | Driver's door, top front in the mirror triangle (door from the inside, connector at the top at the window corner). |
| X569 (headliner speaker left) | X569.jpg | Headliner harness K, front left on the roof frame above the left A-pillar (speaker is mounted on the headliner, see section 3i). |
| X970M (white, Sumitomo 6098-5686) | X970M.jpg | Inner side of the **right C-pillar, bottom**, behind the seat bolster of the right rear seat back; harness trunk comes down from the parcel shelf (orange tape on the trunk). |
| X970F (white, Sumitomo 6098-5695) | X970F.jpg | Overall view: parcel shelf harness Q runs across the parcel shelf, connector at the right C-pillar behind the right rear door. SM image GUID-244D89BB-85FB-4AFC-B7D2-C225B9BBB108 (package tray procedure) shows the same connector at the bottom of the right C-pillar, with the radio tuner module above it on the parcel shelf. |
| X600 (subwoofer, Sumitomo 6098-5680, 4-pin) | X600.jpg | Trunk, **right side**, pocket behind the right rear wheelhouse: short pigtail at the lower edge of the pocket (near the trunk floor). |
| X560/X561/X563 (premium amplifier) | X560.jpg, X561.jpg, X563.jpg | Same view, trunk right side: connectors on the harness trunk in the rear part of the pocket (towards the tail light), mid height. According to the SM, the amplifier sits on the back of the subwoofer enclosure (bracket). |
| G042 / G042_A / G042_D (trunk ground) | G042.jpg, G042_A.jpg, G042_D.jpg | Ring terminals on a body bracket at the very rear of the same right pocket, to the right of the amplifier connectors (towards the tail light). SM photo GUID-A48226EF-1150-41A5-B6D3-F5446AE5B382 (subwoofer procedure, "Remove the bolt that attaches the amplifier harness to the body") shows the real ring terminal with bolt on this bracket. |
| G032 (ground block, KSE K30M00121) | G032.jpg | Right inner sill **directly behind the foot of the right B-pillar** (ground block bolted on with a tab). |
| X005 (DCDC inline, 12 V main cable from the PCS) | X005.jpg | At the bottom of the right footwell at the foot of the A-pillar/sill. |
| X001 (LV battery) | X001.jpg | At the front under the rear frunk cover ("rear underhood apron"), behind the front cross member next to the coolant reservoir; next to it a red component, **[Inference]** presumably the "positive jump post". |
| X041 (Trailer Light Controller) | X041.jpg | Behind the rear bumper cover/cross member (outside the trunk). |

### Base car (BAUDIO) at the premium positions (option codes per wire, SVG)
Source: `…/prog-187/interactive/svg/audio_premium_amp.svg`, `lighting_exterior.svg`, `grounding_cabin.svg`, `power_distribution_vcright_1_2.svg`; PDFs `…/interactive/pdf/<page>_print.pdf`.

- **X970 exists in every car**: pins 6/7 carry the third brake light, **without an option code**: `X970M-6 EXL91-A … -> X050A-25 CHMSL_BRAKE_LIGHT`, `X970M-7 G602-A -> G032-11`; harness Q: `X274-2 -> X970F-6 | EXL91-B | 1068770-XX-D (Q) | - | 0.35` and `X274-1 -> X970F-7 | G602-B | 1068770-XX-D (Q) | - | 0.35`. Only pins 1 to 4 (AMP01 to 04, 0.5 mm²) are `PAUDIO`, both segment B (X560 → X970M, 1008 mm) and segment Q (X970F → X593 910 mm / X588 1455 mm).
  → Harness Q (parcel shelf) is also installed in the base car (because of the CHMSL); according to the schematic only the speaker wires are missing there. Housings X970M/F are 8-pin (2×4), 6 cavities occupied (JSON `cavityGrid`).
- **X600, X560, X561, X563**: all wires `PAUDIO`, device header in the PDF in bold "PAUDIO, Premium Amp Audio" and "PAUDIO, Speaker Subwoofer" respectively. No BAUDIO wire at these positions.
- **Ground in the trunk in the base car as well**: grounding_cabin_print.pdf (rendered): `G300-B BK 3.00 FLRB BAUDIO 2110.306121 4067955-XX-A (B)` from G032 PIN1 → **G042**; premium variant `G300-A BK 3.00 FLRB PAUDIO 2109.397037 4067955-XX-A (B)` G032 PIN1 → **G042_A**; amplifier `G091-A BK 3.00 FLRB PAUDIO 53.55 … X561-5 Ground Return` → **G042_D**. So: at the ground point at the right rear of the trunk there is a 3.0 mm² ground ring terminal in the base car too.
- **Anomaly**: SVG wire `X588-2 -> X053A-29 | AMP04-B | 1068770-XX-D (Q) | PAUDIO` contradicts the JSON (`X588 2 Speaker N … -> X970F 4`), drawing error in the SVG, JSON is authoritative.

---

## 2. 12 V / LV system

### Battery type: Li-ion ("16V battery"), not lead-acid
- ER prog-187, sheet 6 "Body Controller Front High Current" (`…/prog-187/interactive/pdf/body_controller_front_high_current_print.pdf`, rendered): device "**LV Battery**" X001 with `X001-1 Power In Batt+` → `BATT01-A RD 25 F91X 157.6 mm 3067964-XX-B (W)` → `X014-3 VBAT` (with branch "**Jump Post**"), `X001-5 LIN` → `BATT02-A GN 0.35` → `X010-60 LITHIUM_ION_BATTERY_LIN`, `X001-2 Ground Batt-` → `NEG01-A BKYE 25` → `X022-1 Chassis Ground` ("Attaches to heatshink") + `NEG02-A 35` → G001. No option code → applies to all SOP7 cars.
- JSON: `X001 | LV Battery | 1616121-00-A | JONHON EVL1-P2TJ-25WA`, cavity 5 "LIN … LITHIUM _ION_BATTERY_LIN".
- Cross-check SOP6 (Shanghai 2021-06-16 to 2021-11-11, prog-219, `…/prog-219/interactive/json/connector_reference_export.json`): `X001 12V Battery 1569114-00-A CPT KCRT1600-0202AA [Batt+ 35 mm²]`, `X002 12V Battery`, `X009 12V Battery … NTC (12V_BATTERY_TEMP_SENSOR)` = classic lead-acid terminal with temperature sensor. **The SOP7 start (2021-11-12) coincides with the change to Li-ion.**
- SM "12V/LV Power (Disconnect and Connect)" `GUID-E11A35CC-1803-41C5-87F0-D7868FA3E51F.html`: separate section "Disconnect (Li-Ion)"; "If the voltage across the battery terminals is less than 13 volts or greater than 16 volts, the multimeter is not measuring reliably".
- SM "Module - Body Controller - Front (Heat Pump)" `GUID-52FE5F9F-A02F-4D41-AFFF-0D0F433C9AED.html`: "Added removal and installation steps for vehicles with 16V batteries".
- SM "12V/LV Battery (Remove and Replace)" `GUID-A457202A-D5B8-4DAD-A374-C91A41A7B4F5.html`: "To determine which battery your vehicle uses, touch Controls > Software > Additional Vehicle Information." Li-ion: "Release positive jump post. Remove LV battery cable stand off. Remove the bolts (x3)"; torques: battery to bracket **6 Nm** (8 mm; early cars M6/10 mm: 10 Nm), **positive jump post 5 Nm**. After replacement: "Low Voltage > Power Distribution > Battery Icon > Learn New Battery … Once the routine is completed, the Mosfet and ECPA will be Closed." → Battery has internal switching/protection electronics.
- Location: at the front under the "rear underhood apron" (SM `GUID-513C83FE-1D5B-4FC1-B3EA-FA796E158252.html`: "Release the clips (x12) that attach the rear underhood apron").

### Power distribution (relevant for the amplifier supply)
- DC/DC (PCS in the HV battery) → `DCDC1-A RD 50 mm²` (harness B, 2082 mm) → inline X005/X004 (right footwell, bottom) → `DCDC2-A RD 35 mm²` → VCFRONT X015-3 "PCS". SM "Harness - Body - RH (LHD)" `GUID-4FAFAB2E-0425-4682-B665-CAA539ADB3FF.html`: "Release the cover on the positive 12V output cable at the DCDC passthrough. Remove and discard the nut …" (DCDC passthrough = under the rear seat bench at the HV battery).
- VCFRONT → VCRIGHT: `X015-1 High-Side Drive RIGHT_CONTROLLER` → `+BCM92-A RD 16 mm²` → X056-1; ground `+G291-A BK 6.00` → G014. VCLEFT analogous `+BCM91-A 16 mm²`, ground 6 mm² → G013.
- MCU: X170-7 "12V0-AUDIO" `AUD01-A WH 2.00` from VCFRONT X010-76 "MCU_AUDIO"; X170-9 MCU_LOGIC 2.0 mm²; X170-10 "GAMING" 2.0 mm²; ground `G014-A BK 4.00` → G012 (JSON).

### Premium amplifier supply (reference)
- `power_distribution_vcright_1_2_print.pdf` (rendered): "**X050B-11 High-Side Drive PREMIUM_AMP_ECU**", "AMP91-A RD 3.00 FLRB **PAUDIO** 3237.847336 4067955-XX-A (B)", "X561-6 Power In VbatAccIn14v0".
- JSON X050B-11: terminal `SUMITOMO 8240-4932` (4.8x0.8F), Tesla terminal PN `1116842-00-A` (= SM part "TERMINAL PIGTAIL:8240-4932, 3.00"). Ground X561-5 → G091-A 3.0 mm², 54 mm → G042_D.
- **No fuse specification**: the output is an electronic high-side driver in the VCRIGHT; Tesla states neither current nor fuse rating. The pin name "VbatAccIn14v0" suggests **[Inference]** an ignition-/accessory-switched supply, controlled by the VCRIGHT in software.
- SM parts list: `1567454-00-C | ASSEMBLY 2020, LOW VOLTAGE PREMIUM CONTROLLER, RIGHT` alongside `1100340-32-I | ASSEMBLY, LOW VOLTAGE CONTROLLER, RIGHT`. **[Inference]** There is a "premium" variant of the VCRIGHT; whether the base VCRIGHT has output X050B-11 populated/enabled is unproven ("premium" may also refer to seat motors).
- SM parts list: right body harness in variants `1067955-01-G / 3067955-01-C/-D … LHD, BASE` vs. `1067955-00-G / 3067955-00-C/-D … PREM`. **[Inference]** The base car presumably has a harness without AMP91/amplifier branches. **[Note 2026-12-30: the SOP7 schematic names 4067955 for this harness, so these part numbers may not cover SOP7.]**

### Official accessory power sources according to the documentation
- Only 12 V socket in the SOP7 schematic: front centre console, X197 "12V Power Socket Center Console": `AUX01-A BU 2.00` from **VCLEFT X031-3 "12V_SOCKET_FRONT"**, return `AUX03-A BN 2.00` to **X031-18 "12V_SOCKET_FRONT_GROUND_RETURN"** (ground runs back into the Body Controller, not to the car body!). SM `GUID-C9535891-0A7B-45B9-B732-F08306FDCE59.html` (socket removal).
- **No 12 V socket in the trunk** in the SOP7 schematic (all 50 pages searched).
- Owner's Manual (socket current rating) on tesla.com: HTTP 403 → not read.
- The SM contains no statement on retrofit/third-party accessories (full-text search "aftermarket", "non-Tesla", "accessor…" with no hits relating to electrics).
- Another 3.0 mm² wire: `X030B-11 TRAILER_ECU` (VCLEFT high-side) → `TRL10-A RD 3.00` → X041 Trailer Light Controller behind the rear fascia (towing.svg, without an option code). **[Inference]** Output only active when a tow hitch is configured, unsuitable.
- Li-ion vehicles have no "Fuse - Positive - 12V Battery" (this SM procedure `GUID-EB7FF845-…` concerns heat pump cars with lead-acid, "little fuse", nut 9 Nm).

### Sensible supply options for 30 to 50 A peak **[all Inference, not approved by Tesla]**
1. **Dedicated cable from the LV battery at the front** (positive at the "positive jump post" / Batt+ node BATT01, 40 to 60 A fuse directly at the source), through the bulkhead into the right footwell, then along the factory harness trunk B: right A-pillar → right sill (X005/X936/G032 area) → B-pillar → C-pillar bottom (X970) → trunk right side (X561/G042). Tesla does not mention a free grommet; according to the SM, the front main harness passes through the bulkhead at the body controllers ("Push the RH side of the electrical harness out through the bulkhead", Harness - Main Front (Info-Ryzen/Li-Ion) `GUID-C82436B6-17F8-4B02-A553-D3A878408BA7.html`). Cable length roughly 5 to 6 m → 10 mm² minimum, 16 mm² better.
   Risks: Li-ion battery with internal MOSFET cut-off; quiescent current/remote must switch off cleanly.
2. **Use the factory path X050B-11** (as premium does): only 3.0 mm², eFuse with unknown limit, wire/enablement in the base car questionable → at most as a remote/accessory signal or for a low-power DSP amp. Terminal: Sumitomo 8240-4932 / Tesla 1116842-00-A.
3. **DCDC passthrough under the rear seat bench** (50 mm², PCS output): unfused, HV battery ancillary bay → not recommended.
4. Cigarette lighter socket X197 (2.0 mm², ground via VCLEFT) → unsuitable.
- **Trunk ground**: ground bolt at the right rear in the pocket (G042/G042_A/G042_D), occupied by the G300-B ring terminal in the base car; additionally ground block G032 on the right sill behind the B-pillar. **[Inference]** Own ring terminal on the G042 bolt or own body ground next to it.

---

## 3. Service Manual procedures (steps, fasteners, torques, single-use parts)

Base URL: `https://service.tesla.com/docs/Model3/ServiceManual/en-us/`

**(a) Passenger footwell cover / MCU connectors**
- "Cover - Footwell - Passenger (LHD)" `GUID-B1021D27-F10C-490E-B5DE-FC92351E561D.html`: "Release the clips that attach the passenger footwell cover … Disconnect the electrical wiring harness connectors from the puddle light and emergency speaker. Do not disconnect the connectors by pulling on the harness." No screws, no torques.
- "Car Computer (Info-Ryzen) (Remove and Install)" `GUID-DAB73CE8-E5B6-4B59-BC90-4C636608A6B4.html`: computer on the bulkhead behind the glovebox; connectors: "connectors on the front side … 3x", "harness connectors (x10) on the LH side", "connectors (x7) from the RH side" ("Connector count might vary"). Nuts "4x nyloc nuts (newer vehicles have 6x), 13mm, 7.1 Nm … Discard nuts"; ground strap "1x bolt, 10mm, 7 Nm"; "Wear an ESD wrist strap". For pure connector work (Y-cable at X171/X175), removal is **[Inference]** not necessary.

**(b) Lower A-pillar trim (= "kick panel") RH/LH**
- Only the LH side is in the SM, RH is mirrored. "Trim - A-Pillar - Lower - LH" `GUID-2B48046D-F15C-4E02-B2C9-82D80BB25389.html`: beforehand "End Cap - Instrument Panel" (`GUID-F966829B-F227-486B-9AE8-55F4F733BE58.html`, clips only) and "Trim - A-Pillar - Middle" (`GUID-E1DDEA4B-6FBC-438D-997F-B3BD26910740.html`, "Release the upper clip … pull the trim upwards", new clip if reused). Then "Release the topmost clip … pull the rearmost part … upward … then pull the entire trim rearward". **"If reusing the same LH lower A-pillar trim, install new clips onto the trim."** "Make sure that the door seal overlaps".
- For X936 (on the sill in front of the B-pillar) additionally "Trim - B-Pillar - Lower - LH" `GUID-827B04DC-BFCC-4644-9AC0-D795A4F659BC.html`: prerequisites IP end cap, A-pillar middle+lower, rear seat cushion, 2nd row side bolster, rear sill trim, upper B-pillar (pull inwards at the bottom first); "If reusing … install new clips onto the trim."
- Parts: `1086293-00-M A-PILLAR LOWER TRIM ASSEMBLY - RIGHT HAND`, `1086306-00-I A-PILLAR MIDDLE … RIGHT`, `1086299-00-L B-PILLAR LOWER … RIGHT`, clips `1117701-00-A TRIM CLIP 8.5X0.7-1.6`, `1098408-00-B Clip 90666-SDA-A010-M1`, `1046116-00-A CLIP 4.8X15`.

**(c) Rear seat**
- "Seat Cushion - Lower - 2nd Row" `GUID-30CF51D6-0EA2-4E8B-B915-2AF7156E608B.html`: front seats fully forward; "While pressing the LH and RH tabs towards the LH side of the vehicle, lift the front edge"; disconnect connectors at both ends. Installation: thread the seat belt buckles through, "align the front guide tabs … push", pull/push test.
- "Bolster - Side - Seat - 2nd Row - LH" `GUID-0DB2EA0B-A402-452D-B5EE-2835EC698120.html`: fold the seat back down, "Pull … inward, and then move the bolster up"; **"Remove and discard the bolster plastic bracket … The bracket is one time use only."** Parts `1111033-00-E SECOND ROW BOLSTER CLIP`, bolster RH `1096031-01-J` (black).
- "Seat Back - 2nd Row - RH" `GUID-3616C1AF-7061-4506-A213-F32D4BF49E3E.html`: remove cushion + bolster RH, release the bolster bracket clips, seat heater connector, **hinge bracket nuts 18 Nm (13 mm)**, lift the seat back, move forwards/to the right, pull the inner pivot pin out of the LH seat back.

**(d) C-pillar bottom**
- "Trim - C-Pillar - Upper - LH" `GUID-CA7062E0-67B6-4F6E-8E04-41149EBDB913.html`: bolster out, "Lower the LH side rail trim", two clips, installation "by sliding it under the side curtain airbag".
- "Trim - C-Pillar - Rear - LH" `GUID-6F3F9038-0D26-496A-86DE-9DF91B9D9FE7.html`: bolster, side rail trim, upper C-pillar; **"Remove and discard the bolt that attaches the lower seatbelt anchor", new bolt, 30 Nm**; unclip the seat belt bezel, thread the belt through; new clips if reused.
- "Trim - Sill Panel - Rear - LH" `GUID-F372D367-AB8B-406C-9CCE-00C7545B7802.html` (= lower trim at the C-pillar/rear door sill): cushion + bolster out, "Pull upward at the lower corner … to release clips … to the lower C-pillar"; new clips if reused.
- "Trim - Side Rail - LH (Remove and Install)" `GUID-F8003271-ED02-4716-8E29-52A5BB1AE1BA.html`: 2 push clips (top one first), 2 tethers; "Do not remove the side rail trim tethers from the body side"; **"Install new push clips (x2)"**, audible click.

**(e) Parcel shelf trim**
- "Trim - Package Tray (Remove and Replace)" `GUID-DE9B8BE0-4E64-4D97-80F9-469B7648433E.html`: front seats forward; on both sides bolster, side rail trim, upper and rear C-pillar trim; "Release the clips that attach the package tray wiring harness to the C-pillar. **Disconnect the package tray harness connector from the RH body electrical harness.**" (= X970), disconnect the tuner connectors and antenna amplifier; "Release the clips (x2 or x4) … Number of clips vary on newer vehicles"; slide out forwards. For installation slide rearwards, engage the tabs.
- Parts: `1128021-00-I` / `1128021-00-K` **"PACKAGE TRAY, BASE, END ITEM"** vs. `1538903-00-F "PACKAGE TRAY, END ITEM"` and `1538903-00-A "PACKAGE TRAY NEW GRILLE, END ITEM"`. **[Inference]** The base car has its own parcel shelf trim, possibly without speaker grilles.

**(f) Parcel shelf speakers**
- "Speaker - Parcel Shelf - LH (Remove and Replace)" `GUID-E5795EEA-33F3-4FE4-B99B-EBD01BFE46E5.html` (RH analogous): cushion, both bolsters, both side rail trims, both upper C-pillars, package tray; "Release the tabs that attach the parcel shelf speaker grille"; **3 screws, 2.3 Nm** (Torx sheet-metal screw, image GUID-0E160604…); "**Support and then remove the speaker bracket underneath.**"; lift the speaker, disconnect the connector. Image GUID-2A2EF68C… shows a round speaker with a triangular 3-hole flange.
- No "premium only" note in the text.

**(g) Subwoofer and amplifier**
- "Subwoofer (Remove and Replace)" `GUID-82C78C01-5334-4662-83F3-561F5DA4DD7D.html`: disconnect 12 V; trunk sill trim + upper trunk garnish out; "Remove the clip that attaches the RH trunk side trim … Fold back the RH trunk side trim until the bolt … can be removed"; disconnect puddle lamp, "subwoofer connector (x1)", "amplifier connectors (x3)"; **"Make sure 12V power is disconnected before disconnecting the electrical connectors. Failure … can result in damage."**; "Remove the bolt that attaches the amplifier harness to the body" (= ground ring terminal G042_D, without torque specification); "Remove the bolt and nuts that attach the subwoofer to the body" **5.4 Nm**; amplifier to sub **4.3 Nm**.
- "Amplifier - Audio - External" `GUID-30D088CC-253F-43C5-838F-F84A277E6BCF.html`: remove the subwoofer first; "Screws (x3) that attach the audio amplifier to the subwoofer assembly | **4.3 Nm** | Torx T30".
- Images: GUID-E94A7276… (subwoofer = tall enclosure in the right trunk pocket, amplifier on a bracket on its back, connectors marked in red), GUID-8FC16E95… (mounting: 1 bolt top front, nut top rear, nut bottom front, amplifier bracket mounting at the rear).
- Parts (chapter 2121): `1079747-00-D AUDIO,SPEAKER,SUBWOOFER,ASSEMBLY`, `1079748-00-F AUDIO,AMPLIFIER,EXTERNAL`, fasteners `1011427-00-B M6-1.0x12`, `1448919-00-A SEMS HX M6-1x19`, `1016227-00-A NUT,HEX,FLG,M6` x2, `1137563-00-A KEPS HX M6` x3, `1128091-00-B SCR,HF,M6X16`. RH trunk trim: **`1097005-00-M "M3 TRUNK SIDE TRIM RIGHT HAND - SUBWOOFER ASSEMBLY"`** (LH: `1082932-00-M`). Body: `1108148-S0-A "REAR WHEELHOUSE OUTER COMPLETE - RIGHT HAND - WITH AMPLIFIER BRACKET"` (only RH variant listed → **[Inference]** bracket presumably in every body).

**(h) Trunk side trim RH**
- "Trim - Side - Trunk - RH" `GUID-35FA45BB-B84E-4601-B653-83C904936B5D.html`: **remove the RH rear seat back**; 2 carpet clips under the seat cushion off the studs; lift the carpet over the ISOFIX; trunk sill trim + garnish out; puddle lamp; push clips. (The subwoofer procedure manages with folding the trim back.)
- "Trim - Sill - Trunk" `GUID-65DAFEC6-8C71-450D-A401-8CD4EB2422E2.html` (beforehand "Trim - Floor - Trunk"), "Garnish - Trunk" `GUID-23140453-C088-49A7-B9ED-7FB4CD0C3D0A.html` (2 push clips + tabs).
- "Support Bracket - Trunk Side Trim" `GUID-289C54BD-9F5C-4149-A052-93993CDC7B61.html`: RH trim "3x push clips, 2x Velcro attachment, 1x clip, 1x connector"; bracket 3 fasteners **10 Nm (10 mm)**; part `1500372-00-A`.

**(i) Door tweeter / headliner speakers**
- "Tweeter - Front Door - LH" `GUID-078C741D-4A78-4C3D-8CC8-9E56E9E472FB.html`: "Pull straight up to release the clips that attach the LH front door tweeter assembly to the door. Do not pull … too far … connector is still attached." No screws.
- "Speaker - Headliner - LH" `GUID-9A241B50-5776-40F5-8239-8342A37643F4.html`: **"Remove the headliner from the vehicle"** (correction time 0.78 h); foam off, connector, **3 screws 0.5 Nm Torx T10** on the "headliner assembly"; "Some headliners come with glued speakers with 3 aligning pins … Use a hot glue gun …". → The "A-pillar speakers" are attached to the headliner at the front left/right.

**(j) Disconnecting 12 V/LV (Li-ion)**
- `GUID-E11A35CC-1803-41C5-87F0-D7868FA3E51F.html`, section "Disconnect (Li-Ion)": "Before disconnecting the 12V/LV power, make sure windows are not moved for at least 1 minute"; charge cable off; climate control off, wait 30 s; open all doors, windows down, towel in the rear door latches; "Power off the vehicle from the center display"; rear apron off; **"Disconnect the LV battery connector … Release the green locking tab, pull the black connector lock outwards … pull up"**; "Disconnect the first responder loop"; "allow 2 minutes for all electrical circuits to discharge". (Subsequent steps on the HV controller connector only for HV work.) Reconnection: "Connect the first responder loop BEFORE connecting the LV battery connector."

**Premium only?** No SM text says "premium only". The premium assignment follows from ER option codes (PAUDIO) and part names ("PREM", "SUBWOOFER ASSEMBLY", "PACKAGE TRAY, BASE").

---

## 4. Part numbers

### From SM parts lists (`parts-and-tools.json`)
| PN | Description |
|---|---|
| 1079747-00-D | AUDIO,SPEAKER,SUBWOOFER,ASSEMBLY (enclosure + driver) |
| 1079748-00-F | AUDIO,AMPLIFIER,EXTERNAL |
| **1068770-00-E** | **ASSEMBLY,HARN,PARCEL SHELF,PREM** (harness Q; ER: 1068770-XX-D (Q)) |
| 1097005-00-M | M3 TRUNK SIDE TRIM RIGHT HAND - SUBWOOFER ASSEMBLY |
| 1500372-00-A | TRUNK SIDE TRIM SUPPORT BRKT |
| 1108148-S0-A | REAR WHEELHOUSE OUTER COMPLETE - RH - WITH AMPLIFIER BRACKET |
| 1128021-00-I/-K | PACKAGE TRAY, BASE, END ITEM |
| 1538903-00-F / -A | PACKAGE TRAY, END ITEM / PACKAGE TRAY NEW GRILLE |
| 1784661-00-A / 1784662-00-A | DOOR TWEETER ASSEMBLY, FRONT LH / RH, PREM |
| 1079744-01-F | AUDIO SPEAKER WOOFER PREMIUM 200MM (x2) |
| 1079742-00-C | AUDIO SPEAKER FULL RANGE 100MM (x3) |
| 1486488-00-A | AUDIO, SPEAKER, FULL RANGE, 60MM (x2) |
| 1098737-00-B / 1079741-00-A | TWEETER PASSIVE 25MM / TWEETER ACTIVE 25MM |
| 1111750-99-C | SPEAKER FOAM (headliner) |
| 1567454-00-C / 1100340-32-I | LOW VOLTAGE PREMIUM CONTROLLER, RIGHT / LOW VOLTAGE CONTROLLER, RIGHT |
| 1067955-01-G, 3067955-01-C/D / 1067955-00-G, 3067955-00-C/D | HARN BODY RIGHT LHD BASE / PREM |

A dedicated parcel shelf speaker PN is not explicitly listed; **[Inference]** candidates 1079742-00-C (100 mm) or 1486488-00-A (60 mm), cannot be assigned. The chapter parts list is identical for all audio procedures.

### Connectors (JSON prog-187): for buying mating connectors
| Connector | Colour | Tesla PN | Manufacturer / MPN | Cavities | Terminals (manufacturer PN / Tesla PN) |
|---|---|---|---|---|---|
| X970M (male pins, harness B side) | WH | 1042590-00-A | Sumitomo 6098-5686 | 8 (2×4), occupied 1 to 4,6,7 | Sumitomo 8230-4925 (1.5x0.6M) |
| X970F (female, harness Q side) | WH | 1042591-00-A | Sumitomo 6098-5695 | 8 (2×4), occupied 1 to 4,6,7 | Sumitomo 8240-0215 (1.5x0.64F), Tesla 2187340-00-A |
| X970 pinout | | | | 1 AMP01 GY RparcelP, 2 AMP02 YE RparcelN, 3 AMP03 VT LparcelP, 4 AMP04 WH LparcelN (0.5 mm² each), 6 EXL91 BU CHMSL, 7 G602 BK ground | |
| X593 (parcel shelf speaker R) / X588 (L) | BK | 1015001-00-A | AMP (TE) 1-1534113-1 | 2 | AMP 5-963715-1 (0.63x0.63F); Tesla pigtail 2026034-00-A (quantity 40 in the parts data) or 1099458-00-A (0.75 mm²) |
| X600 (subwoofer) | BK | 1042589-01-A | Sumitomo 6098-5680 | 4 | Sumitomo 8240-0214, Tesla 2187341-00-A; 1 VC1+ GN, 2 VC1− RD, 3 VC2+ VT, 4 VC2− BN (1.5 mm²) |
| X560 (amp) | WH | 1042593-00-A | Sumitomo 6098-5713 | 12 (2×6), 8 occupied | Sumitomo 8240-0215 |
| X561 (amp) | GY | 1015425-00-A | Yazaki 7283-6467-40 | 12 (2×6), 10 occupied | Yazaki 7116-4272-02 (signal), 7116-4113-02 (positive/ground) |
| X563 (amp A2B) | BK | 1108466-00-A | AMP 2177586-1 | 2 occupied | AMP 2-1703930-1, Tesla 2026030-00-A |
| X050B (VCRIGHT) | WH | 1506907-01-A | Sumitomo 6098-8947 | 11 | Pin 11: Sumitomo 8240-4932, Tesla 1116842-00-A |
| X565/X575/X569/X579 | BK | 1015004-00-B | Delphi 13649797 | 2 | Delphi 13580635 |

---

## 5. Tweeters/headliner in the base car according to the documentation
- ER `audio_print.pdf` (sheet 3/50), bold device headers: "**PAUDIO** Speaker Front Left Door Tweeter (D)", "**PAUDIO** Speaker Front Right Door Tweeter (P)", "**PAUDIO** Speaker Headliner Left (K)", "**PAUDIO** Speaker Headliner Right (K)". The speakers themselves are therefore marked as premium components; the door woofers are called "Speaker Front Left/Right Door Prem", but without an option header (all cars).
- Parts: door tweeters only as "… FRONT LEFT/RIGHT HAND, PREM" (1784661/1784662). Front door trims exist as "PREM" (1514768/1514769, 1090409/1090411) and without a suffix (1761294-01-D LH, 1761296-01-D RH). **[Inference]** No evidence that base cars have tweeters/headliner speakers from the factory; the documentation only documents premium. The equipment observed in practice in Shanghai SOP7 cars (EVOffer Variant C, see [01-sop7-schematics.md](01-sop7-schematics.md)) is not in the Tesla documentation.
- Headliner parts: only "FRONT HEADLINER ASSEMBLY - PREMIUM - FIX GLASS ROOF" listed (1567613-95-D, 1101060-82-F), no base headliner in the list.
