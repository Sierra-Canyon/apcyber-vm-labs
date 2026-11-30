"""Check your Part 2 device table against Kestrel's five subnets.

Run it from this folder, after you save the evidence file:

    python3 check_segments.py

It reads the device table in ../../evidence/Lab07.5.md. For each device it checks
three things: the segment is one of the five, the address you gave fits that
segment's subnet, and no two devices share an address. It does not say whether
you put a device in the right segment. That part is your reasoning.
"""

import ipaddress
from pathlib import Path

SUBNETS = {
    "office": "192.168.10.0/24",
    "payments": "192.168.20.0/24",
    "guest": "192.168.30.0/24",
    "cameras and roaster": "192.168.40.0/24",
    "web store": "203.0.113.0/28",
}

EVIDENCE = Path(__file__).resolve().parents[2] / "evidence" / "Lab07.5.md"


def device_rows():
    """Yield (device, segment, address) for each row of the device table."""
    inside = False
    for line in EVIDENCE.read_text().split("\n"):
        if line.startswith("| Device | Segment | Address"):
            inside = True
            continue
        if inside:
            if not line.startswith("|"):
                return
            cells = [c.strip() for c in line.strip("|").split("|")]
            if cells[0].startswith(":--"):
                continue
            while len(cells) < 3:
                cells.append("")
            yield cells[0], cells[1], cells[2]


def check(device, segment, address, seen):
    if not segment:
        return "BLANK    no segment yet"
    seg = segment.lower()
    if seg.startswith("disabled"):
        return "OK       turned off, so it needs no address"
    match = next((s for s in SUBNETS if seg.startswith(s)), None)
    if match is None:
        return f"WRONG    '{segment}' is not one of the five segments"
    if not address:
        return "BLANK    no address yet"
    try:
        ip = ipaddress.ip_address(address)
    except ValueError:
        return f"WRONG    '{address}' is not an IP address"
    net = ipaddress.ip_network(SUBNETS[match])
    if ip not in net:
        return f"WRONG    {address} is not inside {net}, the {match} subnet"
    if ip in (net.network_address, net.broadcast_address):
        return f"WRONG    {address} is the first or last address of {net}, which no device can use"
    if address in seen:
        return f"WRONG    {address} is already used by {seen[address]}"
    seen[address] = device
    return f"OK       {address} is inside {net}"


if __name__ == "__main__":
    if not EVIDENCE.exists():
        print(f"Cannot find {EVIDENCE}. Merge Add Lab 7.5 first.")
    else:
        seen = {}
        rows = list(device_rows())
        for device, segment, address in rows:
            print(f"{device:<30}{check(device, segment, address, seen)}")
        print(f"\n{len(rows)} devices checked")
