# Lab 7.5: Walls Inside the Network

Every `<!-- output: ... -->` line is filled in for you by `scripts/record.py`. Do not type in those code blocks. Type each answer on the line that starts `Answer:`, after the colon. Fill in the tables by typing between the `|` marks.

Today Kestrel's roastery is one flat network, 192.168.10.0/24: every device can reach every other device. At each cafe, the card readers share a switch with the customer Wi-Fi. The store server sits in the roastery closet. Your job is to split Kestrel into five segments, each its own VLAN and subnet, with the web store in a screened subnet.

## Part 1: Subnets

### Step 2: Your own VM's subnet

<!-- output: step2 -->

**1. Your VM's IP address, and its subnet.**

Answer:

**2. In a /24 subnet, how many of the four numbers do all the addresses share? Give one more address that would be on your VM's subnet.**

Answer:

### Step 3: Kestrel's five segments

<!-- output: step3 -->

**3. How many addresses does the Guest subnet hold? How many does the Web store subnet hold?**

Answer:

**4. Why does the Web store get such a small subnet?**

Answer:

## Part 2: Put every device in a segment

The segments are Office, Payments, Guest, Cameras and roaster, and Web store. Type the segment's name exactly as Step 3 printed it. Then give each device an address inside that segment's subnet. The break room jack can go in a segment or be `disabled`, with no address.

| Device | Segment | Address |
|:--|:--|:--|
| Bookkeeper's laptop | | |
| Bookkeeping server | | |
| Office printer | | |
| Roaster controller | | |
| Camera recorder | | |
| Cafe card readers | | |
| Customer Wi-Fi access point | | |
| Staff tablets | | |
| Store server | Web store | 203.0.113.10 |
| Break room jack | | |

### Step 5: Check your table

<!-- output: step5 -->

**5. Did every row say OK? If one said WRONG, what was wrong, and how did you fix it?**

Answer:

**6. Where did you put the staff tablets, and why there and not with the customer Wi-Fi?**

Answer:

## Part 3: Who may talk to whom

For each pair, write Allow or Block, and one reason.

| From → To | Allow or Block | Why |
|:--|:--|:--|
| Guest → Payments | | |
| Guest → internet | | |
| Office → Web store, SSH | | |
| Cameras and roaster → Office | | |
| Payments → internet | | |
| Web store → Office | | |

## Part 4: The screened subnet

Put these five in order, from the internet to Kestrel's office: **firewall 1**, **firewall 2**, **the internet**, **Kestrel's internal segments**, **the screened subnet with the store server**.

1.
2.
3.
4.
5.

**7. Firewall 1 lets customers reach the store on port 443. What does firewall 2 stop?**

Answer:

**8. Before today, malware on the roaster controller could reach what? After today, what can it reach?**

Answer:

**9. Why does putting each segment in its own subnet make the firewall's rules easier to write?**

Answer:
