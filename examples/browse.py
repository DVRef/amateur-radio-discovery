#!/usr/bin/env python3
"""List every amateur radio station on the network, as they come and go.

Needs python-zeroconf:  pip install zeroconf   (Debian: python3-zeroconf)
Run:  python3 browse.py          every station
      python3 browse.py dmr      only stations working DMR (a subtype)
"""
import sys
import time

from zeroconf import ServiceBrowser, ServiceListener, Zeroconf

SERVICE = "_amateur-radio._udp.local."


def txt(info):
    # Keys are compared without regard to case; values are ASCII
    out = {}
    for k, v in info.properties.items():
        try:
            out[k.decode("ascii").lower()] = (v or b"").decode("ascii")
        except UnicodeDecodeError:
            pass  # not valid: ignore the key
    return out


def show(zc, type_, name, verb):
    info = zc.get_service_info(type_, name, timeout=3000)
    if info is None:
        return
    rec = txt(info)
    if rec.get("txtvers") != "1":
        print(f"{verb} {name}: unknown txtvers, shown only")
        return
    freq = ""
    if "rx" in rec and "tx" in rec:
        freq = f" rx {int(rec['rx']) / 1e6:.4f} tx {int(rec['tx']) / 1e6:.4f} MHz"
    print(f"{verb} {rec.get('call', '?')} ({rec.get('role', '?')})"
          f" modes {rec.get('modes', '?')} rf {rec.get('rf', '-')}{freq}")


class Listener(ServiceListener):
    def add_service(self, zc, type_, name):
        show(zc, type_, name, "+")

    def update_service(self, zc, type_, name):
        show(zc, type_, name, "~")

    def remove_service(self, zc, type_, name):
        print(f"- {name}")


browse = SERVICE
if len(sys.argv) > 1:
    browse = f"_{sys.argv[1]}._sub.{SERVICE}"  # e.g. _dmr._sub._amateur-radio._udp

zc = Zeroconf()
ServiceBrowser(zc, browse, Listener())
print(f"Browsing {browse}; Ctrl+C to stop")
try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    pass
finally:
    zc.close()
