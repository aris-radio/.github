# ARIS Radio

Messages between devices over LoRa, without Internet, operators or gateways. Nodes find each other, forward for each other and
encrypt what they say. Everything is open: protocol, firmware, board and tools.

**[arisr-live](https://github.com/aris-radio/arisr-live)**: the network running in a web page, chunk by chunk, and the board in 3D.

| Repository | What it is |
|---|---|
| [documentation](https://github.com/aris-radio/documentation) | Specification of the protocol, architecture, security. Start here |
| [lib-protoarisr-c](https://github.com/aris-radio/lib-protoarisr-c) | The protocol in C, with its simulator |
| [firmware-core](https://github.com/aris-radio/firmware-core) | What the firmware of every module shares |
| [firmware-stm32f4xx](https://github.com/aris-radio/firmware-stm32f4xx) | Firmware for the STM32F411 module |
| [firmware-stm32f1xx](https://github.com/aris-radio/firmware-stm32f1xx) | Firmware for the STM32F103 prototype |
| [hardware-stm32f4xx](https://github.com/aris-radio/hardware-stm32f4xx) | The module in KiCad |
| [lib-arisr-c](https://github.com/aris-radio/lib-arisr-c) | Use a module from a computer or another microcontroller, in C or Python |

**State.** The protocol and firmware pass their tests, in simulation and emulation. The board is designed and has not been built.
Nobody has measured the system on real radio yet: if you have two boards with an SX1276, that is the most valuable help.
