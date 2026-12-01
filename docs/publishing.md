# Publishing a record

This page shows how to make your station visible. Pick the way that suits your software; the result on the network is the same.

## 1. Work out your record

Write down one record for each RF channel. You need:

| Key | Your value | Notes |
| --- | --- | --- |
| `txtvers` | `1` | Always first |
| `role` | `hotspot`, `repeater`, `radio`, `app`, `gateway` or `bridge` | [The roles](../SPEC.md#roles) |
| `call` | Your callsign | Exactly as issued: `MW0MWZ`, `EA8/MW0MWZ`, `MW0MWZ/P` |
| `modes` | e.g. `dmr,ysf` | [The mode tokens](../SPEC.md#modes) |
| `rf` | `starting`, `on`, `held`, `off` or `fault` | Stations with RF only: [what each means](../SPEC.md#3-txt-record) |
| `rx`, `tx` | Frequencies in Hz | `438.8 MHz` is `438800000` |
| Access keys | e.g. `dmrcc=1` | Only for your modes, only when set |

A station with RF also sends `up`, `joined` and `mac`, which decide who gives way in a clash ([the tie-break](../SPEC.md#tie-break)). They must be current each time the record is sent, so publish them from your program; a fixed service file leaves them out.

Then add any of `id`, `sw`, `logins`, `loc` and `api` that you know. **Leave out anything you don't know**: a missing key means "unknown".

Also choose an **instance name**: what people see in a list. Any language, up to 63 bytes, for example `MW0MWZ Shack DMR`.

And the **subtypes**: one for each mode in `modes`, plus one for the role. A DMR hotspot has `_dmr` and `_hotspot`.

## 2. Publish it

### Linux with Avahi: a service file

The simplest way. Avahi is already running on most Linux systems, including Raspberry Pi OS.

1. Copy [examples/amateur-radio.service](../examples/amateur-radio.service).
2. Change the name, the subtypes and the TXT records to your own.
3. Put it in `/etc/avahi/services/`.

Avahi publishes it straight away. When you edit the file, Avahi publishes the change by itself, so software can update the record by rewriting the file. Use one file per RF channel.

### Linux with Avahi: from a script

`avahi-publish` publishes for as long as it runs:

```sh
avahi-publish -s \
  --subtype=_m17._sub._amateur-radio._udp \
  --subtype=_hotspot._sub._amateur-radio._udp \
  "G4XYZ Car M17" _amateur-radio._udp 0 \
  txtvers=1 role=hotspot call=G4XYZ modes=m17 \
  rf=on rx=433475000 tx=433475000 m17can=0
```

The `0` is the port: nothing to connect to. Stop it with Ctrl+C, which sends a goodbye so other stations drop the record at once.

### From your own program

Every common language has an mDNS / DNS-SD library: Avahi's and Apple's dns_sd C APIs, python-zeroconf, Go, Java, .NET, Android's NsdManager and Apple's Network framework. Register a service of type `_amateur-radio._udp` with port 0 and your TXT record.

[examples/publish.py](../examples/publish.py) is a working Python example. It:

- publishes with `rf=starting`
- waits, which is where a loop check goes ([loop-check.md](loop-check.md))
- updates the record to `rf=on`
- sends a goodbye when it stops

The Python example does not register subtypes. Where your library supports them, add one per mode and one for the role.

## 3. Keep it right

Other stations act on your record, so it must say what the station is doing **now**:

- When the radio starts or stops, change `rf` at once, to the state that says why: `held` (gave way, with `heldby`), `off` (turned off) or `fault` (cannot work).
- When frequencies, modes or access details change, update the record at once.
- When your software stops, unregister the record so a goodbye is sent.

## Checklist

- [ ] `txtvers=1` is the first TXT string.
- [ ] Every key is lower case, and every value is plain ASCII.
- [ ] Frequencies are whole numbers of Hz.
- [ ] Keys you don't know are left out, not sent empty or as 0.
- [ ] One record per RF channel.
- [ ] One subtype per mode, plus the role.
- [ ] `rf` changes the moment the radio does, and says why it is off.
- [ ] `up`, `joined` and `mac` are current, and `mac` is the address of the interface the record goes out on.
- [ ] Nothing private: no serial numbers or passwords, and `loc` only if the user turns it on.
- [ ] The whole TXT record is under 400 bytes.
