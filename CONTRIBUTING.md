# Contributing

Issues and changes are welcome, in English so that everybody can take part.

* **Tested on real hardware?** Follow [FIRST-RADIO.md](https://github.com/aris-radio/documentation/blob/main/FIRST-RADIO.md) and open an issue with board, region, spreading factor, distance and the output of `arisr stats`, also if it went well.
* **Code**: C11 with no warnings, no dynamic memory and no operating system in the module. Run the tests of the repository before opening the pull
  request, and add one that fails without your change.
* **Protocol**: a change in what goes through the air starts with an issue in [documentation](https://github.com/aris-radio/documentation).
  Specification, library and test vectors change together.
* **Hardware**: ERC and DRC with no errors and no new exclusions. Say what has been measured and what only calculated.
* **Commits**: `type: summary` ([Conventional Commits](https://www.conventionalcommits.org)), one topic per pull request.

Never commit keys of real networks.
