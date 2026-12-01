# Changelog

Changes to the specification, newest first.

## Version 1, draft (2026-12-01)

- `rf` states `held` and `fault` alongside `starting`, `on` and `off`; `rfsince`; `heldby`.
- `joined` and `mac`; the loop check's "heard" rules (DMR colour code, NXDN RAN, P25 NAC); the tie-break order (on air, joined, up, MAC, instance name); going on air.
- First public draft: service type `_amateur-radio._udp`, one instance per RF channel, mode and role subtypes, the TXT keys, mode and role registries, publishing and reading rules, the loop and overlap check, internationalisation, and security and privacy.
