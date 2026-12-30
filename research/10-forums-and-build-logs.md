# Forums and build logs (2026-12-30)

> **Status: owner reports, read directly.** None of this was measured on this car. Tesla's schematic takes precedence where they differ ([note 01](01-sop7-schematics.md)).

## Build log: UP 10DSP MK2 in a 2023 Model 3 RWD with base audio

[alex-aprm/tesla-model3-dsp-install](https://github.com/alex-aprm/tesla-model3-dsp-install), November to December 2026. The closest match to this project.

- **Wiring:** self-made adapters between X171, X175, X936 and X053, no factory wire cut. Seven inputs, nine outputs: the seven factory speakers plus both tweeters. The published pins match Tesla's connector list and our schematic notes.
- **Location:** plywood board in the right side pocket of the boot, on three factory mounting points.
- **Power:** from the 12 V output under the rear seat. The author says that the car switches this output off when it sleeps, so the amplifier's capacitors recharge at every wake-up and cause "a string of electrical errors". Fix: 1 Ω / 100 W resistor, bypassed by an 80 A solid-state relay that is switched by the 12 V socket circuit. A second fuse sits in series with the resistor.
- **Tesla's signal, measured there:** the dash channel dips by about 12 dB at 1 to 3 kHz and rises by about 15 dB towards 16 kHz. The door channel peaks at 80 to 100 Hz and fades out above 200 Hz.
- **Crossovers used:** tweeters above 3237 Hz (24 dB per octave), dash 180 to 3237 Hz, door woofers below 350 Hz with inverted polarity, rear doors above 150 Hz, centre above 300 Hz.
- **Limits:** all speakers were replaced by Focal parts. The log does not mention warning sounds from the left tweeter.

## The left mirror tweeter already plays warning sounds

- "Der Hochtöner im linken Spiegeldreieck gibt auch beim RWD Systemtöne aus (z.B. Tempomat)" [the tweeter in the left mirror triangle also plays system sounds in the RWD, e.g. cruise control] ([TFF, March 2023](https://tff-forum.de/t/soundsystem-sr-upgrade/78194/1366), Ryzen harness examined).
- An SR+ 2019 owner needed an extra input and output on the driver's side because Autopilot and collision sounds already play there ([TFF, September 2022](https://tff-forum.de/t/speaker-city-plug-play-soundsysteme-fuer-tesla/168526/43)).
- A third owner checked this in the car and agreed for the Autopilot chimes ([TFF](https://tff-forum.de/t/speaker-city-plug-play-soundsysteme-fuer-tesla/168526/44)).
- **Fits the schematic:** the left tweeter wire from X936 to the left body controller has no option code, so it exists in all cars. The right one has no such exception.
- **Fits a signal name:** a community CAN database lists `ADSP_requestFailoverSpeaker` ([opencartools/ESP32-DualCAN](https://github.com/opencartools/ESP32-DualCAN), `dbc/Model3_CH.dbc`). That this speaker is the left tweeter is an inference.
- **Not known:** whether the body controller really drives the tweeter, and whether it disconnects its output when silent.

## UP 10DSP with the Ryzen harness in a car built in January 2022

[TFF, December 2025](https://tff-forum.de/t/soundsystem-sr-upgrade/78194/1905): MATCH UP 10DSP, PP-TES 1.7B Ryzen, Steg MT9, set from CarHifi-Store Bünde.

- The system plays with this harness. Best evidence so far that it fits an early Ryzen SR+; the post does not name the factory.
- The amplifier's power plug takes 6 mm² with a ferrule, or 10 mm² without one. The manufacturer advises against ferrules in this plug.
- Ground cable: 1 m was too short, 1.5 m is better. Plus: 4 m.
- The owner found the bass weak at first and was satisfied after changing the setup.

## Soft start: contradicting reports

| Report | Amplifier | Without soft start |
|---|---|---|
| [Build log](https://github.com/alex-aprm/tesla-model3-dsp-install) | UP 10DSP MK2 | errors |
| [TFF](https://tff-forum.de/t/speaker-city-plug-play-soundsysteme-fuer-tesla/168526/43), SR+ 2019 | UP 10DSP and a large bass amplifier | no errors |
| [TMC](https://teslamotorsclub.com/tmc/threads/my-model-3-audio-sq-build-log-helix-audiofrog-hat.218999/page-2), SR+ 2021 | Helix V Eight | no errors; a separate bass amplifier did cause them |
| [TMC](https://teslamotorsclub.com/tmc/threads/2020-m3p-aftermarket-sub-amp-causing-errors.356322/), Performance 2020 | 800 W bass amplifier | errors, fixed with 5 Ω / 100 W and a relay |

One of these builders refused the resistor because it can overheat and start a fire if something fails ([TMC, page 4](https://teslamotorsclub.com/tmc/threads/my-model-3-audio-sq-build-log-helix-audiofrog-hat.218999/page-4)). The [design in the build plan](../docs/02-build-plan.md) answers this with a small fuse and a thermal cutoff.

## Activation kits

- **EVOffer variant C for Ryzen, examined by an electrical engineer** ([TFF](https://tff-forum.de/t/soundsystem-sr-upgrade/78194/1366)): tweeter and headliner speaker of each side are added in parallel to the dash speaker, so one output drives three speakers. The right tweeter is tapped with a clamp connector. No crossover is mentioned for this kit, unlike for Hansshow's.
- **An older TeslaOffer harness** ([TMC, 2021](https://teslamotorsclub.com/tmc/threads/my-model-3-audio-sq-build-log-helix-audiofrog-hat.218999/)): no capacitors visible, 1.34 Ω per side stated.
- **Contradiction:** a car audio dealer writes that the tweeters have a capacitor directly on the speaker ([TFF](https://tff-forum.de/t/speaker-city-plug-play-soundsysteme-fuer-tesla/168526/48)). A resistance measurement settles it: a built-in capacitor reads as open circuit.
- **Damage:** one installer knows of four failed car computers, one of which had other modifications too ([TFF](https://tff-forum.de/t/soundsystem-sr-upgrade/78194/1726)). Hearsay, no cause proven.
- With a Hansshow kit, warning sounds became much louder ([TFF](https://tff-forum.de/t/soundsystem-sr-upgrade/78194/763)).

## Other points

- An eCall error appears if the car wakes up while the emergency speaker in the passenger footwell is unplugged ([TFF](https://tff-forum.de/t/soundsystem-sr-upgrade/78194/764)).
- Phone calls: a TMC member asks whether the DSP's delay causes echo for the other party ([TMC, page 4](https://teslamotorsclub.com/tmc/threads/my-model-3-audio-sq-build-log-helix-audiofrog-hat.218999/page-4)). No Model 3 case was found.
- Subwoofer only: Steg MT9 with a Kicker Key 500.1 for about EUR 800, no errors reported ([TFF](https://tff-forum.de/t/diy-projekt-der-sr-bekommt-einen-subwoofer/307640/39)).

## What was searched

TFF by keyword, single posts and pages of the large threads. TMC: five threads opened, the 86-page Hansshow thread only on page 1. TMC's own search was not used. GitHub: keyword searches since April 2022 returned 14,738 repositories; in 148 busy periods only the first 100 hits were visible.
