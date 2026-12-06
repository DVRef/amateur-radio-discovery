# Amateur Radio Station Discovery

**An open specification for amateur radio stations to find each other on a local network, with mDNS alone.**

Hotspots, repeaters, radios and apps each publish one small record, `_amateur-radio._udp`. Any other station or app on the network sees who is there, what they do on the air, and whether their radio is on (and if not, why), whatever software they run.

No server. No account. No internet. No vendor lock-in.

```
$ avahi-browse -rt _amateur-radio._udp
=   eth0 IPv4 MW0MWZ Shack DMR          _amateur-radio._udp  local
   hostname = [shack-pi.local]
   address = [192.168.1.20]
   port = [0]
   txt = ["dmrts=2" "dmrcc=1" "tx=438800000" "rx=438800000" "rf=on" "id=2345678" "modes=dmr" "call=MW0MWZ" "role=hotspot" "txtvers=1"]
=   eth0 IPv4 G4XYZ Car M17             _amateur-radio._udp  local
   hostname = [g4xyz-car.local]
   address = [192.168.1.31]
   port = [0]
   txt = ["m17can=0" "tx=433475000" "rx=433475000" "rf=on" "modes=m17" "call=G4XYZ" "role=hotspot" "txtvers=1"]
```

## Why

**Stations should know about each other.** Today every project advertises itself its own way, or not at all, so a hotspot cannot see the repeater in the next room and an app cannot list the hotspots on the network unless they come from the same vendor.

**Loops are a real problem.** A hotspot in the car joins the house Wi-Fi as you drive home. Both hotspots are on the same frequency and mode, one transmits into the other's receiver, and the traffic goes round and round the network. With this record, the second hotspot sees the first one and holds off before it ever keys up.

**It has to work for everyone.** Loop prevention only works if every station on the network takes part. That needs one shared record, owned by no single project.

## What's in the record

| What | Keys |
| --- | --- |
| Who the station is | `call`, `id`, `role`, `sw` |
| What it does on the air | `rx`, `tx`, `modes` |
| The state of its radio | `rf` (starting, on, held, off, fault), `rfsince`, `heldby` |
| How to get in | `dmrcc`, `dmrts`, `dstarmod`, `p25nac`, `nxdnran`, `m17can`, `fmctcss`, `fmdcs`, `fmburst`, `pocsagtx` |
| What it is logged in to | `logins` |
| Who gives way in a clash | `up`, `joined`, `mac` |
| Optional extras | `loc`, `api` |

Covered modes: D-STAR, DMR, System Fusion, P25, NXDN, M17, dPMR, POCSAG, APRS and analogue FM. Every role: hotspot, repeater, radio, app, gateway and bridge.

The full details are in **[SPEC.md](SPEC.md)**.

## Get started

| I want to… | Read |
| --- | --- |
| Understand the idea in five minutes | This page |
| Publish a record from my hotspot, repeater or app | [docs/publishing.md](docs/publishing.md) |
| Find stations from my software | [docs/browsing.md](docs/browsing.md) |
| Add loop prevention | [docs/loop-check.md](docs/loop-check.md) |
| Get answers to common questions | [docs/faq.md](docs/faq.md) |
| Know every rule | [SPEC.md](SPEC.md) |

Publishing takes one file on any Linux system with Avahi. [examples/amateur-radio.service](examples/amateur-radio.service) is a complete one: edit the callsign and frequencies, copy it to `/etc/avahi/services/`, done.

## Design principles

- **Everything is in the advertisement.** A reader never needs to connect anywhere, so records still work when relayed across networks.
- **Vendor-neutral.** No project owns the name or the format. Software can still publish its own record alongside for anything that is its own.
- **International.** People see names in their own language and script; software reads plain ASCII. No band plan, date format or callsign format is assumed.
- **Fails safe.** mDNS is not authenticated, so a record is advice only. A forged record can at most stop a transmitter, never start one.
- **Small.** One record per RF channel, normally under 400 bytes.
- **Built on standards.** Plain mDNS ([RFC 6762](https://www.rfc-editor.org/rfc/rfc6762)) and DNS-SD ([RFC 6763](https://www.rfc-editor.org/rfc/rfc6763)), supported by Avahi, Apple Bonjour, Windows and every common language.

## Status

**Version 1 is a draft.** It is open for review, and changes are welcome before it is marked stable. The service name `amateur-radio` will be registered with IANA.

### Implementations

| Software | Status |
| --- | --- |
| [Pi-Star](https://www.pistar.uk) | In progress |
| [WSPD Palisade](https://wpsd.radio) | In progress |

Implementing it? Open a pull request to add your project here.

## Get involved

This specification belongs to everyone who uses it. Developers of hotspot firmware, repeater controllers, radio apps and gateways are all invited to take part.

- **Questions and ideas:** open an [issue](https://github.com/MW0MWZ/amateur-radio-discovery/issues).
- **A new mode, role or key:** use the *New token* issue form.
- **A change to the text:** open a pull request.

[CONTRIBUTING.md](CONTRIBUTING.md) explains how changes are agreed.

## Licence

The specification and documentation are licensed under [Creative Commons Attribution 4.0](LICENSE): use them, implement them, translate them and share them, with credit. The code in [examples/](examples) is under the [MIT licence](examples/LICENSE), so it can be copied into any project.
