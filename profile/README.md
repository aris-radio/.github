<p align="center"><a href="https://aris-radio.github.io/arisr-live/"><img src="https://raw.githubusercontent.com/aris-radio/.github/main/brand/banner.svg" alt="ARIS Radio. One open language for every device." width="100%"></a></p>

**Devices of different makers should be able to talk to each other. Without the cloud, without coverage, without asking anybody for permission.**

ARIS is an open standard for that. Each device finds its neighbours and forwards for the others, so a message crosses a valley by jumping from one to the next.
If there is no way through, somebody passing by carries it. Everything is encrypted, and everything is open: protocol, firmware, boards and tools.

<p align="center">
  <a href="https://aris-radio.github.io/arisr-live/"><b>▶ Try the network in your browser</b></a> &nbsp;·&nbsp;
  <a href="https://aris-radio.github.io/documentation/"><b>Read the book</b></a> &nbsp;·&nbsp;
  <a href="https://github.com/aris-radio/hardware"><b>See the boards</b></a>
</p>

## What ARIS Radio is

An open standard, and what is needed to use it: protocol, firmware, boards, programs and a book. It is for short messages, with a few numbers or some text, between devices that have no Internet or cannot
depend on it: sensors in the field, gates and pumps, alarms, orders to a group of machines.

| | |
|---|---|
| **Who can use it** | Anybody, also to earn money. Nothing to sign and nothing to pay |
| **Who can manufacture** | Anybody, from the specification or from our boards, respecting [their licences](https://aris-radio.github.io/documentation/inside/manufacturers.html). The legal declarations of the product are the maker's |
| **What is sold** | Today, nothing. Finished boards, when they have been built and measured. Never the protocol, a subscription or your data |
| **Who looks after it** | This project. The *ARIS Alliance* that would do it is not a legal entity yet |

[The long answer](https://aris-radio.github.io/documentation/about.html)

## Where do you come from?

| | |
|---|---|
| **I have never touched a radio** | [Start here](https://aris-radio.github.io/documentation/): from zero to your first message, and you can begin without buying anything |
| **I make things** | A sensor in [Home Assistant](https://aris-radio.github.io/documentation/build/bridge.html) with one command. [Python, C and Arduino](https://github.com/aris-radio/lib-arisr-c) |
| **I am an engineer** | [The specification](https://aris-radio.github.io/documentation/inside/protocol.html), [the network in C](https://github.com/aris-radio/lib-protoarisr-c), [how to add another radio](https://aris-radio.github.io/documentation/inside/radios.html) |
| **I teach** | The Edu board and a [simulator](https://aris-radio.github.io/arisr-live/) that shows each message byte by byte |
| **I manufacture** | [What you can change, and how to be compatible](https://aris-radio.github.io/documentation/inside/manufacturers.html). No fees, no permission |

## The boards

| | |
|---|---|
| <a href="https://github.com/aris-radio/hardware/tree/main/boards/nano"><img src="https://raw.githubusercontent.com/aris-radio/hardware/main/docs/images/nano.png" alt="ARIS Nano" width="100%"></a><br><b>Nano</b><br>Goes inside your product. 23 × 54.5 mm | <a href="https://github.com/aris-radio/hardware/tree/main/boards/mini"><img src="https://raw.githubusercontent.com/aris-radio/hardware/main/docs/images/mini.png" alt="ARIS Mini" width="100%"></a><br><b>Mini</b><br>Runs from a battery and charges it. 66 × 36 mm |
| <a href="https://github.com/aris-radio/hardware/tree/main/boards/classic"><img src="https://raw.githubusercontent.com/aris-radio/hardware/main/docs/images/classic.png" alt="ARIS Classic" width="100%"></a><br><b>Classic</b><br>Every pin, and a slot for a second radio. 76 × 50 mm | <a href="https://github.com/aris-radio/hardware/tree/main/boards/edu"><img src="https://raw.githubusercontent.com/aris-radio/hardware/main/docs/images/edu.png" alt="ARIS Edu" width="100%"></a><br><b>Edu</b><br>To learn: big button, lights, sensor. The size of a bank card |

One firmware for all four. Designed and checked by the tools, **not manufactured yet**: they will be on sale when they have been built and measured.

## What it does

* **A network that organises itself.** No gateway, no server, no central point that fails.
* **Messages that arrive.** Acknowledged, repeated and, if there is no radio path, carried by a courier.
* **Security as standard.** AES-128-GCM, protection against replays, and keys that change by radio.
* **One language.** *ARIS Data*: a temperature is a temperature, whoever made the thermometer.
* **More than one radio.** LoRa to go far. Open FSK, without LoRa, to go fast. Yours, if you write its driver.

## What is true today

| | |
|---|---|
| Protocol, network and firmware | Tested in simulation, and the real binaries in emulated boards |
| On real radio | **Not measured yet.** If you have two boards with an SX1276, [this is the most valuable help](https://github.com/aris-radio/documentation/blob/main/FIRST-RADIO.md) |
| Boards | Designed. Never built, not certified |

ARIS was founded in 2022, to solve one problem: [telling the same thing to a whole swarm of drones at once](https://github.com/aris-radio/documentation/tree/main/legacy).

<sub>[Contribute](https://github.com/aris-radio/.github/blob/main/CONTRIBUTING.md) · [Report a vulnerability](https://github.com/aris-radio/.github/blob/main/SECURITY.md) · Code GPL-2.0-or-later, boards CERN-OHL-S-2.0, book CC BY 4.0</sub>
