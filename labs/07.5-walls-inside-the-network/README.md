# Lab 7.5: Walls Inside the Network

**Meeting:** 39 · Walls Inside the Network
**Graded:** as part of the Meeting 39 classwork.
**Turn in:** `evidence/Lab07.5.md` in your lab repository, pushed on the `lab07.5` branch with a pull request, by the end of the period.

Lab 7.5 sits between Labs 07 and 08. Kestrel's roastery is one flat network, so a break-in on any device can reach every other one. You split it into five segments, each its own VLAN and subnet, decide what may cross between them, and place the web store in a screened subnet. Most of this lab is the evidence file. Three commands show your own VM's subnet, the size of each of Kestrel's subnets, and whether the addresses you chose fit. Keep your finished file: Lab 08 and Friday's placement handout use it.

## Lab rules

- Every Kestrel device and address in this lab is made up for this course.
- The commands only read your own VM's settings and your own evidence file. Nothing is sent anywhere.

## Step 1: Start a branch

First, on GitHub, merge the pull request **Add Lab 7.5** in your lab repository. Then, in the VM, with your own GitHub username in place of `<your-username>`:

```bash
cd ~/version_control/apcyber-2026-2027-vm-labs-<your-username>
git switch main
git pull
git switch -c lab07.5
cd labs/07.5-walls-inside-the-network
gnome-text-editor ../../evidence/Lab07.5.md &
```

*You should see* `Switched to a new branch 'lab07.5'`, then the evidence file opens. Every command below runs from this folder, so the script is `../../scripts/record.py`. The lab number is `07.5`.

## Part 1: Subnets

### Step 2: Your own VM's subnet

```bash
python3 ../../scripts/record.py 07.5 step2 "ip -4 -br addr show scope global; ip route | grep -v default"
```

*You should see* your VM's address with `/24` after it, then a route line for the whole subnet, ending in `.0/24`. That route is how your VM knows which addresses are on its own network.

### Step 3: Kestrel's five segments

```bash
python3 ../../scripts/record.py 07.5 step3 python3 segments.py
```

*You should see* five segments, each with a VLAN number, a subnet, how many addresses it holds, and the first and last address a device can use.

Want to know which segment an address belongs to? `python3 segments.py 192.168.40.60` tells you. You do not need to record it.

## Part 2: Put every device in a segment

### Step 4: Fill in the device table

In the evidence file, give each device a segment and an address inside that segment's subnet. Type the segment's name exactly as Step 3 printed it. Ask for each device: if this device is broken into, what else should it be able to reach? Save with **Ctrl+S**.

### Step 5: Check your table

```bash
python3 ../../scripts/record.py 07.5 step5 python3 check_segments.py
```

*You should see* one line per device. `OK` means the address fits the segment. `WRONG` says what to fix: change the table, save, and run Step 5 again until every row is OK. The checker does not judge which segment you chose. That is your reasoning, and questions 6 and 8 ask for it.

## Part 3 and Part 4: No commands

### Step 6: Answer the questions

Fill in Part 3's table, put Part 4's five boxes in order, and type each answer after `Answer:`, questions 1 to 9. Save with **Ctrl+S**.

## Step 7: Turn it in

Save the file first, then:

```bash
cd ../..
git add evidence/Lab07.5.md
git commit -m "Lab 7.5: evidence"
git push -u origin lab07.5
gh pr create --fill --base main --reviewer jd12
```

*You should see* a link to your pull request. Do not merge it.

## If it broke

| You see | Fix |
|:--|:--|
| `Cannot find .../evidence/Lab07.5.md` | Merge **Add Lab 7.5** on GitHub, then `git switch main`, `git pull`, `git switch lab07.5`, `git merge --no-edit main`. |
| `cd: labs/07.5-walls-inside-the-network: No such file or directory` | Same fix as the first row. |
| `There is no <!-- output: step2 --> line` | The lab number or step name is typed wrong. The lab number is `07.5`. Copy the command from this README. |
| Step 5 shows every row `BLANK` | Save the evidence file with **Ctrl+S**, then run Step 5 again. |
| Step 5 says `is not one of the five segments` | Type the segment's name the way Step 3 printed it, for example `Cameras and roaster`. |
| Step 2 prints nothing before the route | Check that the VM's network is on, then run Step 2 again. |
| The editor says the file changed on disk | Choose **Reload**. |
