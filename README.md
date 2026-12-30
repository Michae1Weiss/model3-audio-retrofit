# Model 3 SR+ audio retrofit

Research, decisions and build instructions for better sound in one specific car: a Tesla Model 3 SR+ (rear-wheel drive) built in Shanghai in April 2022, AMD Ryzen, base audio, left-hand drive, lithium-ion low-voltage battery. Other build dates have different connectors and wiring.

> **Status: desk research plus first measurements on the car ([note 09](research/09-car-measurements.md)). Nothing has been built or installed.**
>
> **Safety**
> - Disconnecting the battery is not enough. The low-voltage system must be **measured below 1 V** before any connector is touched ([tweeter guide, step B](docs/03-tweeter-guide.md)). That check happens next to high-voltage components and is for trained persons only.
> - Tapping the wrong wire is the main risk. The connectors also carry accelerator pedal, brake switch, crash signal and data bus wires, some in the same colours.
> - No warranty for correctness. You act at your own risk.

## In short

- The car has two tweeters (mirror triangles) and two headliner speakers that are fitted but play no music. In a Long Range, a second amplifier frees the channels that drive them; the SR+ does not have it. The left tweeter probably plays warning sounds.
- Plugging in parts or changing a setting does not turn the car into a Long Range. The `audioType` configuration is set by Tesla only.
- **Stage 1, recommended first:** ten-channel DSP amplifier with a plug-in harness on the seven speakers that play today, about EUR 1,270 without tools, or about EUR 500 with a used amplifier. The fit of the harness is likely, not confirmed ([section 4.2](docs/02-build-plan.md)).
- **Stage 2, only if something is missing:** a subwoofer, or the tweeters on their own DSP channels. Tweeters are on hold until the left one is measured.
- Headliner speakers and parcel shelf: left alone, with reasons.

![Heat and peak current of each option](docs/img/heat.png)

## Contents

| Path | What it is |
|---|---|
| [docs/01-research-report.md](docs/01-research-report.md) | What is possible, what is not, and the evidence |
| [docs/02-build-plan.md](docs/02-build-plan.md) | Full conversion: decisions, calculations, shopping list, procedure |
| [docs/03-tweeter-guide.md](docs/03-tweeter-guide.md) | Tweeters only: wire tables, measurements, procedure |
| [docs/04-options-compared.md](docs/04-options-compared.md) | What the silent speakers are for; kit, self-made and DSP compared |
| [research/](research/) | Working notes behind the documents |
| [calculations/](calculations/) | Python scripts and their output (need `numpy`, some also `scipy`, `matplotlib` or `ngspice`) |
| [SOURCES.md](SOURCES.md) | Every external link and where it is used |
| [CHANGELOG.md](CHANGELOG.md) | Decisions and corrections |

## How far to trust the research notes

| Note | Basis |
|---|---|
| [01 SOP7 schematics](research/01-sop7-schematics.md) | Tesla's schematics and connector list, read directly. **Takes precedence** |
| [09 Car measurements](research/09-car-measurements.md) | Measured on this car on 2026-12-30 |
| [10 Forums and build logs](research/10-forums-and-build-logs.md) | Owner reports and one build log, read directly on 2026-12-30 |
| [02 Tesla service docs](research/02-tesla-service-docs.md) | Tesla's service manual, read directly |
| [03 Products](research/03-products.md) | Manufacturer and dealer pages, read directly |
| [04 Electrical](research/04-electrical.md) | Datasheets and measurements, partly search extracts |
| [05 Amplifier electronics](research/05-amplifier-electronics.md), [06 audioType](research/06-audiotype-config.md), [07 Speakers and harness](research/07-speakers-and-harness.md), [08 Retrofit options](research/08-retrofit-options.md) | Written first, largely from search extracts. Outdated claims are marked **[Superseded]** |

Prices and stock are from 2026-12-09. Tesla documents, manuals and datasheets are linked, not included, because they are copyrighted. The original German text was translated on 2026-12-30.

Typography: long dashes were replaced throughout, also inside quotes (for example "8 to 32 Volt" for a range written with a dash).
