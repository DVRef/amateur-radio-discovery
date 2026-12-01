#!/usr/bin/env python3
"""Publish an _amateur-radio._udp record, and update it when the radio
state changes.

Needs python-zeroconf:  pip install zeroconf   (Debian: python3-zeroconf)
Run:  python3 publish.py
"""
import socket
import time

from zeroconf import ServiceInfo, Zeroconf

SERVICE = "_amateur-radio._udp.local."


def record(rf):
    # txtvers first; leave out any key whose value is not known
    return {
        "txtvers": "1",
        "role": "hotspot",
        "call": "MW0MWZ",
        "modes": "dmr",
        "id": "2345678",
        "sw": "example/1.0",
        "rf": rf,
        "rx": "438800000",
        "tx": "438800000",
        "dmrcc": "1",
        "dmrts": "2",
        # A station with RF also sends up, joined and mac, current each
        # time the record is sent: they decide who gives way in a clash
        # (SPEC.md, Tie-break). Left out here to keep the example short.
    }


def local_address():
    # The address other stations reach this host on
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("192.0.2.1", 9))  # no packet is sent
        return s.getsockname()[0]
    finally:
        s.close()


HOST = socket.gethostname() + ".local."
ADDRESS = socket.inet_aton(local_address())


def service(name, rf):
    return ServiceInfo(
        SERVICE,
        name,
        addresses=[ADDRESS],
        port=0,  # nothing to connect to
        properties=record(rf),
        server=HOST,
    )


zc = Zeroconf()
# Instance name: for people, UTF-8. A name already taken on the network
# becomes "... -2" (RFC 6762 section 9), so use the name it was given.
info = service("MW0MWZ Shack DMR." + SERVICE, "starting")
zc.register_service(info, allow_name_change=True)
print(f"Published {info.name} with rf=starting")

time.sleep(5)  # listen for neighbours here, then check for loops

info = service(info.name, "on")  # radio on: announce the change at once
zc.update_service(info)
print("Updated to rf=on; Ctrl+C to stop")

try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    pass
finally:
    zc.unregister_service(info)  # sends goodbye packets
    zc.close()
