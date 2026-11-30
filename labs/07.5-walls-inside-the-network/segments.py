"""Kestrel's five segments, and how many addresses each subnet holds.

Run it from this folder:

    python3 segments.py               every segment, its VLAN, and its subnet's size
    python3 segments.py 192.168.40.60 which segment that address belongs to
"""

import ipaddress
import sys

# The plan for Kestrel: each segment is its own VLAN and its own subnet.
SEGMENTS = [
    ("Office", 10, "192.168.10.0/24"),
    ("Payments", 20, "192.168.20.0/24"),
    ("Guest", 30, "192.168.30.0/24"),
    ("Cameras and roaster", 40, "192.168.40.0/24"),
    ("Web store", 50, "203.0.113.0/28"),
]


def show_all():
    print(f"{'SEGMENT':<21}{'VLAN':<6}{'SUBNET':<18}{'ADDRESSES':<11}FIRST TO LAST")
    for name, vlan, subnet in SEGMENTS:
        net = ipaddress.ip_network(subnet)
        # The first address names the subnet and the last one is broadcast,
        # so a device can use everything in between.
        first, last = net[1], net[-2]
        print(f"{name:<21}{vlan:<6}{subnet:<18}{net.num_addresses:<11}{first} to {last}")


def find(address):
    ip = ipaddress.ip_address(address)
    for name, vlan, subnet in SEGMENTS:
        if ip in ipaddress.ip_network(subnet):
            print(f"{address} is in {subnet}: the {name} segment, VLAN {vlan}")
            return
    print(f"{address} is not in any of Kestrel's five segments")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        find(sys.argv[1])
    else:
        show_all()
