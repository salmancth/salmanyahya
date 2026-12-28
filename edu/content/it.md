title: IT support and networks
short: Learn how computers and networks work, solve problems methodically and run IT for a whole company. With endless subnetting drills and simulated faults.
intro: Behind every school, shop and hospital there is someone who makes the computers work. You begin with what is inside the box and end with a plan for the day everything goes down.
need: Any computer or phone with a browser. Nothing is installed and nothing can break.
outcomes: explain how a computer and the internet work, in plain words; solve support cases with a method instead of luck; plan IP networks and find network faults; look after accounts, Microsoft 365 and backups; run changes and documentation so others can trust them; write and test a recovery plan
=== How computers, files and the internet work, and how to stay safe.
## inside-a-computer | What is inside a computer | 15
Every computer, from a phone to a server, has the same main parts. Think of a kitchen.
| Part | In the kitchen | What it does |
| Processor (CPU) | The cook | Carries out the instructions |
| Memory (RAM) | The worktop | Holds what you are working with right now, and is emptied when the power goes |
| Storage (SSD) | The pantry | Keeps files when the computer is off |
| Network card | The delivery door | Sends and receives data |
| Power supply | The electricity to the stove | Gives every part the right voltage |
A small worktop makes even a fast cook slow, because things must be carried back and forth to the pantry. A computer with too little memory behaves in the same way.
Data is measured in **bytes**. A letter is about one byte, a photo a few million (megabytes, MB) and a film a few thousand million (gigabytes, GB).
Network speed is measured in **bits**, and there are 8 bits in a byte. A connection of 100 Mbit/s therefore moves about 12.5 megabytes per second at best.
~~~calc
A 100 Mbit/s connection moves how many megabytes per second? = 12.5 ± 0.1 MB/s
A file of 1 000 MB takes how long at that speed? = 80 ± 1 s
How many photos of 4 MB fit on a 64 GB memory card? Count 1 GB as 1 000 MB. = 16000 ± 700 photos
~~~
? The computer is fine until you open many programs, and then everything is slow. What is probably full?
+ The memory (RAM)
- The screen
- The power supply
= When the memory is full, the computer has to use the storage instead, and that is many times slower.
? You write a text and the power fails before you save. Why is it gone?
- The processor forgot it
+ It was only in the memory, which needs power
- The file was too large
= Saving means moving it from memory to storage.
? You pay for 200 Mbit/s and download at 25 MB per second. What is wrong?
- The connection is eight times too slow
+ Nothing, 200 divided by 8 is 25
- The disk is broken
= Bits and bytes are often confused. Divide by 8.
## files-and-systems | Files, folders and the operating system | 15
The **operating system**, such as Windows, macOS, Linux, Android or iOS, sits between the programs and the hardware. It shares out memory and processor time, and it decides who may do what.
Files live in folders, and every file has an address, called a **path**.
```
C:\Users\Alex\Documents\report.docx      Windows
/home/alex/Documents/report.docx         Linux
```
The letters after the last dot, the **file extension**, tell the system which program opens the file. Turn on "File name extensions" in Windows. Then you will see that `invoice.pdf.exe` is a program and not a document.
Good names save hours. Write the date as year-month-day, because then the files sort themselves in the right order: `2026-03-01_minutes_board.docx`.
~~~sort Safe to open | Stop and ask
holiday.jpg from your own camera = Safe to open
invoice.pdf.exe = Stop and ask
minutes.docx from a colleague you just spoke to = Safe to open
An unexpected .zip with the password in the e-mail = Stop and ask
A document that asks you to "Enable content" = Stop and ask
~~~
? What does the operating system do?
- It only shows the desktop
+ It shares the hardware between the programs and controls access
- It makes the internet faster
= Without it every program would have to know every kind of disk, screen and keyboard.
? Which file name sorts correctly by date?
- minutes 1 March 2026
- 01-03-2026 minutes
+ 2026-03-01 minutes
= The largest unit first makes alphabetical order the same as time order.
? You drag a file to the recycle bin. Is the data gone?
+ No, it can be brought back, and even emptied files can often be recovered for a while
- Yes, at once
= That is why disks must be erased securely before a computer is sold or given away.
## how-the-internet-works | How the internet works | 20
The internet is many networks that have agreed to talk in the same way. When you open a page, this happens in less than a second:
1. Your computer asks a **DNS server**: which address does `edu.example.com` have? DNS is the telephone book of the internet.
2. It gets a number back, an **IP address**, such as `203.0.113.10`.
3. The message is cut into small **packets**, each with sender and receiver.
4. **Routers** pass the packets on, one step at a time. They may take different ways.
5. The server answers, and your computer puts the packets together again in the right order.
At home the box from your provider is several things at once: a router, a switch, a wireless access point and a firewall.
~~~sh A page does not open. Find out how far the traffic gets. Try the four commands and draw your own conclusion.
@cmd ping (?:-c \d+ )?192\.168\.1\.1
64 bytes from 192.168.1.1: time=1.2 ms
64 bytes from 192.168.1.1: time=1.1 ms
2 packets transmitted, 2 received, 0% packet loss
@cmd ping (?:-c \d+ )?1\.1\.1\.1
64 bytes from 1.1.1.1: time=9.8 ms
64 bytes from 1.1.1.1: time=9.6 ms
2 packets transmitted, 2 received, 0% packet loss
@fail ping (?:-c \d+ )?example\.com
ping: example.com: Temporary failure in name resolution
@fail nslookup example\.com
;; connection timed out; no servers could be reached
@cmd nslookup example\.com 1\.1\.1\.1
Server:   1.1.1.1
Name:     example.com
Address:  203.0.113.10
@goal Check the router: `ping 192.168.1.1` :: out 192.168.1.1: time
@goal Check the internet by number: `ping 1.1.1.1` :: out 1.1.1.1: time
@goal Ask another DNS server: `nslookup example.com 1.1.1.1` :: out 203.0.113.10
@goal Write what is broken, one word: `echo ... > answer.txt` (router, internet or dns) :: is answer.txt dns
@solution
ping 192.168.1.1
ping 1.1.1.1
ping example.com
nslookup example.com 1.1.1.1
echo dns > answer.txt
~~~
? What does DNS do?
- It protects against viruses
+ It translates names into IP addresses
- It makes the network wireless
= People remember names and computers use numbers.
? You can reach 1.1.1.1 but not example.com. What is probably wrong?
- The cable
+ The name lookup (DNS)
- The screen
= The connection works, since you reach an address by number. It is only the name that cannot be translated.
? Why is a message cut into packets?
- To hide it
+ So that many can share the same line, and only lost pieces are sent again
- To make it larger
= A long message does not block the line, and one lost packet does not ruin the rest.
## stay-safe | Stay safe online | 20
Most break-ins do not begin with a genius in a hoodie. They begin with somebody clicking, or using the same password in two places. Four habits stop most of it.
1. **A long, unique password for every service.** Let a password manager remember them. Four random words are both stronger and easier to remember than `P4ssw0rd!`.
2. **Two-step verification**, first of all for your e-mail. Anyone who controls your e-mail can reset the rest.
3. **Update.** An update often closes a hole that is already being used.
4. **Stop when it is urgent.** Hurry, fear and prizes are the tools of the fraudster.
**Phishing** is a message that pretends to come from someone you trust. Look at the real sender address and at where the link leads. If in doubt, contact the person in another way, with a number you already had.
~~~py How long would it take to guess a password? A strong attacker is assumed to try ten thousand million times per second. Change the values and compare. There is no right answer, only surprises.
def years(symbols, length):
    guesses = symbols ** length / 2          # half of them, on average
    return guesses / 10_000_000_000 / 60 / 60 / 24 / 365

print("8 lower case letters:     ", round(years(26, 8), 6), "years")
print("8 of all kinds:           ", round(years(95, 8), 2), "years")
print("16 lower case letters:    ", round(years(26, 16)), "years")
print("5 random words of 7776:   ", round(years(7776, 5)), "years")
~~~
? Which account should you protect first with two-step verification?
- The one for games
+ Your e-mail
- The one for the weather app
= Almost every other password can be reset through your e-mail.
? "Your parcel is waiting. Pay 19 kr within two hours." What do you do?
- Click and look
+ Go to the company's own app or address by yourself
- Answer and ask
= Never use the link in the message. If there is a parcel, you will find it on the real page.
? Which password is the strongest?
- P@ssw0rd2026
- Your dog's name and birth year
+ Four or five words picked at random
= Length and randomness win. Known tricks such as @ for a are the first thing attackers try.
## support-method | Solve problems like a professional | 20
A good support technician does not know every answer. The method finds it.
1. **Listen and define.** What happens, what should happen, since when, for whom? What changed just before?
2. **See it yourself.** Recreate the fault, or ask for a picture.
3. **Start with the simple and likely.** Power, cable, restart, right account.
4. **Halve the problem.** Does it work on another computer? With another account? On another network? Every answer removes half of the possibilities.
5. **Change one thing at a time**, and undo what did not help.
6. **Check with the user** that it works, and write down the cause and the solution.
Be kind. The person who calls is already stressed. "I will find out" is a better answer than a guess.
~~~sort One person | Everyone
Only Kim cannot print, others can = One person
Nobody on floor 2 has a network = Everyone
One computer is slow after an update = One person
All e-mail has stopped since 09:10 = Everyone
Your own password does not work = One person
~~~
> The question "Who else has the problem?" decides everything that follows. One person means that you look at the computer or the account. Many people means a shared service, and then you inform first and search afterwards.
? A user says "the internet is broken". What do you ask first?
- Have you tried buying a new computer?
+ What exactly happens, and does it work for anyone else?
- What is your password?
= You need to know what and for whom. You never need the password.
? You changed three settings and now it works. What is the problem?
- Nothing
+ You do not know which one helped, or what the others may cause
= Undo two of them and see. The next time you fix it in a minute.
? The case is solved. What remains?
- Nothing
+ To check with the user and write down the cause and solution
- To delete the case
= Your notes are the reason the next case takes five minutes instead of two hours.
#! project-home-network | Project: map a network | 90
Draw the network at home, at school or in a club. Ask the owner first. You may only examine networks that you have permission for.
~~~do Do this
- Write down every device: name, type and how it is connected
- Find the IP address of your own computer and of the router (`ipconfig` in Windows, `ip a` in Linux)
- Draw a picture with the internet at the top and the devices at the bottom
- Check that the router does not still have its factory password
- Check that the wireless network uses WPA2 or WPA3
- Update one device that has not been updated for a long time
- Show the drawing to someone and explain the way from their phone to a web page
~~~
=== IP addresses, subnets, services and fault finding. What a technician uses every day.
## binary-and-ip | Binary numbers and IP addresses | 25
A computer only knows on and off, 1 and 0. In a binary number every place is worth twice as much as the one to the right.
```
128  64  32  16   8   4   2   1
  1   1   0   0   0   0   0   0   = 128 + 64 = 192
```
An **IPv4 address** is 32 bits, written as four numbers from 0 to 255: `192.168.1.10`. One part tells which network it is and the rest which device. The **mask** shows where the border is.
`/24` means that the first 24 bits are the network. Then `192.168.1` is the network and the last number is the device.
Some addresses may only be used inside: `10.x.x.x`, `172.16.x.x` to `172.31.x.x` and `192.168.x.x`. The router translates them to a public address on the way out, which is called **NAT**. The new version, **IPv6**, has 128 bits, so there are enough for everything.
~~~drill binary
~~~
? What is 11000000 in decimal?
+ 192
- 128
- 224
= 128 + 64 = 192.
? Which address is private?
- 8.8.8.8
+ 172.20.5.1
- 172.40.1.1
= 172.16 to 172.31 are private. 172.40 is outside that range.
? Two computers have 192.168.1.10/24 and 192.168.2.10/24. What do they need to talk to each other?
- Nothing
+ A router
- A longer cable
= They are in different networks, and between networks traffic goes through a router.
? A computer has given itself an address that starts with 169.254. What does it mean?
+ It got no answer from the DHCP server
- It has the best address
- It is infected
= It could not get an address, so it made one up that only works on the same cable. Check the cable, the port and the DHCP server.
## subnetting | Divide networks into subnets | 30
A large network is divided for two reasons: **order**, so that broadcasts do not disturb everyone, and **security**, so that a guest cannot reach the payroll server.
Every extra bit in the mask halves the network. Remember this table:
| Mask | Written out | Addresses | Usable |
| /24 | 255.255.255.0 | 256 | 254 |
| /25 | 255.255.255.128 | 128 | 126 |
| /26 | 255.255.255.192 | 64 | 62 |
| /27 | 255.255.255.224 | 32 | 30 |
| /28 | 255.255.255.240 | 16 | 14 |
| /30 | 255.255.255.252 | 4 | 2 |
Two addresses cannot be used by devices: the first is the name of the network and the last is **broadcast**, to everybody.
Example: which network does `192.168.1.77/26` belong to? The step is 64, so the networks begin at 0, 64, 128 and 192. 77 lies between 64 and 128. The network is `192.168.1.64` and broadcast is `192.168.1.127`.
~~~drill subnet
~~~
~~~py Python can check your answers. Write `fits(devices)` that returns the smallest mask (the largest number after the slash) with room for that many devices. Do not forget the two addresses that cannot be used.
import ipaddress
net = ipaddress.ip_interface("192.168.1.77/26").network
print(net, net.broadcast_address)

def fits(devices):
    return 24

print(fits(50))
--- check
for d, m in ((50, 26), (62, 26), (63, 25), (2, 30), (3, 29), (254, 24), (255, 23), (14, 28), (15, 27)):
    assert fits(d) == m, f'For {d} devices /{m} is right, but the function gives /{fits(d)}.'
--- solution
def fits(devices):
    mask = 30
    while 2 ** (32 - mask) - 2 < devices:
        mask -= 1
    return mask

print(fits(50))
~~~
? How many devices fit in a /27?
- 32
+ 30
- 27
= 32 addresses minus network and broadcast.
? Which network does 10.0.0.200/25 belong to?
- 10.0.0.0
+ 10.0.0.128
- 10.0.0.192
= The step is 128, so there are two networks: from 0 and from 128.
? Why put guests in their own network?
- They get a faster connection
+ So that a guest device cannot reach the company's own computers
= The division only helps if a firewall also controls what may pass between the networks.
## dns-and-dhcp | DNS and DHCP | 25
Two services do so much of the work that nobody notices them until they stop.
**DHCP** lends an address to every device that connects. The conversation has four steps: discover, offer, request, acknowledge. Along with the address come the mask, the router (**default gateway**) and the DNS servers. Give servers and printers a fixed address, or a reservation in the DHCP server.
**DNS** answers questions about names. There are different kinds of answers:
| Type | Tells | Example |
| A | IPv4 address | example.com → 203.0.113.10 |
| AAAA | IPv6 address | example.com → 2001:db8::10 |
| CNAME | Another name for the same thing | www → example.com |
| MX | Where e-mail goes | mail.example.com |
| TXT | Text, for example who may send e-mail | v=spf1 … |
**TTL** says for how long an answer may be remembered. Lower it the day before a move, and the change takes effect quickly.
~~~sh The company has moved its website to 203.0.113.50, but some still reach the old one. Find out why.
@cmd dig (?:\+short )?example\.com
example.com.    2740   IN  A  203.0.113.10
;; SERVER: 192.168.1.1 (your own router)
@cmd dig (?:\+short )?example\.com @ns1\.example\.net
example.com.    3600   IN  A  203.0.113.50
;; SERVER: ns1.example.net (the one that owns the answer)
@cmd dig (?:\+short )?www\.example\.com @ns1\.example\.net
www.example.com.  3600  IN  CNAME  example.com.
@cmd dig example\.com MX
example.com.    3600   IN  MX  10 mail.example.com.
@goal Ask your own router: `dig example.com` :: out 203.0.113.10
@goal Ask the server that owns the answer: `dig example.com @ns1.example.net` :: out 203.0.113.50
@goal Find where the e-mail goes: `dig example.com MX` :: out mail.example.com
@goal At most how many seconds until your router asks again? `echo ... > seconds.txt` :: is seconds.txt 2740
@solution
dig example.com
dig example.com @ns1.example.net
dig example.com MX
echo 2740 > seconds.txt
~~~
? New computers get no network, but the old ones work until they are restarted. What do you suspect?
- DNS
+ DHCP
- The screen driver
= The old ones still have a borrowed address. The new ones cannot get one: the server is down or the addresses are finished.
? You are moving a server tomorrow. What do you do with the TTL today?
+ Lower it, for example to 300 seconds
- Raise it
- Nothing
= Then nobody remembers the old address for more than five minutes.
? Where does the MX record point?
- To the website
+ To the server that receives e-mail
- To the DNS server
= MX stands for mail exchange. A wrong MX record means that e-mail does not arrive, although the website works.
## ports-and-protocols | Ports and protocols | 25
The IP address leads to the right building, and the **port** to the right door. One server can have many services, each behind its own number.
**TCP** sets up a connection and makes sure everything arrives, in the right order. It is used for web, e-mail and files. **UDP** just sends. It is used for speech, video and DNS, where speed matters more than a lost packet.
| Port | Service | Remember |
| 22 | SSH | Safe remote control |
| 53 | DNS | Name lookup |
| 80, 443 | HTTP, HTTPS | Web, 443 is encrypted |
| 445 | SMB | File sharing in Windows, never open to the internet |
| 3389 | RDP | Remote desktop, never open to the internet |
"Connection refused" and "timed out" are two different clues. Refused means that you reached the machine but nothing is listening there. Timed out means that something on the way, often a firewall, threw the packet away.
~~~drill ports
~~~
? You get "connection refused" on port 443. What does it tell you?
- The cable is broken
+ The server can be reached, but no web service is listening
- The password is wrong
= Something answered no. Check if the service is running.
? Which protocol suits a phone call over the network?
- TCP
+ UDP
= A lost packet gives a short click. Waiting for it to be sent again would give a delay.
? A server has port 3389 open to the internet. What do you do?
- Change it to port 3390
+ Close it and use a VPN or a similar secure way in
- Nothing, it has a password
= Open remote desktops are found within minutes and attacked day and night. Another number hides it only for a moment.
## windows-troubleshooting | Troubleshoot Windows | 30
Begin with the tools that are already there.
| Tool | Answers |
| Task Manager (Ctrl + Shift + Esc) | What is using processor, memory and disk right now? |
| Event Viewer | What happened at 09:10? |
| Services | Is the service running, and does it start by itself? |
| Reliability Monitor | On which day did it begin? |
**PowerShell** does the same for one computer or five hundred. The commands are built as verb and noun, so you can almost guess them.
```
Get-Process | Sort-Object CPU -Descending | Select-Object -First 5
Get-Service -Name Spooler
Restart-Service -Name Spooler
Get-WinEvent -LogName System -MaxEvents 20
Test-NetConnection server1 -Port 445
```
Always run `Get-` before `Set-`, `Stop-` or `Remove-`. Many commands also have `-WhatIf`, which shows what would happen without doing it.
~~~sh Nobody can print. The commands below work like in PowerShell. Find the cause, fix it and check.
@cmd Get-Service -Name Spooler
Status   Name      DisplayName
Stopped  Spooler   Print Spooler
@cmd Get-WinEvent -LogName System(?: -MaxEvents \d+)?
08:58  Error  The Print Spooler service terminated unexpectedly.
08:57  Error  C: is at or near capacity. 0 GB free.
@fail Restart-Service -Name Spooler|Start-Service -Name Spooler
Failed to start service 'Print Spooler'. There is not enough space on the disk.
@cmd Get-Volume -DriveLetter C
DriveLetter  Size    SizeRemaining
C            237 GB  0 GB
@cmd Clear-RecycleBin -DriveLetter C(?: -Force)?
Removed 41 GB.
@cmd Get-Volume -DriveLetter C | after Clear-RecycleBin
DriveLetter  Size    SizeRemaining
C            237 GB  41 GB
@cmd Start-Service -Name Spooler | after Clear-RecycleBin
@cmd Restart-Service -Name Spooler | after Clear-RecycleBin
@cmd Get-Service -Name Spooler | after (Start|Restart)-Service
Status   Name      DisplayName
Running  Spooler   Print Spooler
@goal See that the service has stopped: `Get-Service -Name Spooler` :: out Stopped  Spooler
@goal Find out why in the log: `Get-WinEvent -LogName System` :: out near capacity
@goal Free up space: `Clear-RecycleBin -DriveLetter C` :: out Removed 41 GB
@goal Start the service and check that it is running :: out Running  Spooler
@solution
Get-Service -Name Spooler
Get-WinEvent -LogName System
Clear-RecycleBin -DriveLetter C
Start-Service -Name Spooler
Get-Service -Name Spooler
~~~
> In real life you ask before you empty someone's recycle bin. Many people use it as an archive.
? What does -WhatIf do?
- It asks a question
+ It shows what a command would do, without doing it
- It runs the command faster
= Use it every time before you change many things at once.
? The service stops again every day. What is the right measure?
- A script that restarts it every hour
+ To find out why it stops
- To reinstall Windows
= Restarting removes the symptom. The log tells you the cause, as with the full disk here.
? Where do you look to see what happened at a certain time?
- Task Manager
+ Event Viewer
- Control Panel
= Task Manager only shows now. The log remembers.
#! project-office-network | Project: design an office network | 180
A company with 45 people is moving to new premises. It has an office, guests, a small warehouse with scanners, four cameras and two servers. You get the block `10.20.0.0/22`.
~~~do Your proposal must contain
- An address plan with a separate network for office, guests, warehouse, cameras and servers, each with room to double
- A drawing with router, firewall, switches and access points
- A table of what may talk to what. Start from "nothing" and open what is needed
- Which devices have fixed addresses, and why
- A list with what the equipment costs roughly, and what happens if each part breaks
- A page for the customer without a single technical word
~~~
~~~py Check your plan. Fill in your networks, and the program looks for overlaps and for networks outside the block.
import ipaddress
block = ipaddress.ip_network("10.20.0.0/22")
plan = {"office": "10.20.0.0/25", "guests": "10.20.1.0/24", "servers": "10.20.1.0/28"}

def problems(plan):
    found = []
    return found

print(problems(plan))
--- check
r = problems({"a": "10.20.0.0/25", "b": "10.20.0.64/26"})
assert r, 'a and b overlap, but the function finds nothing. Compare every pair with overlaps().'
assert not problems({"a": "10.20.0.0/25", "b": "10.20.0.128/25"}), 'These two do not overlap and should give an empty list.'
assert problems({"a": "10.21.0.0/24"}), '10.21.0.0/24 is outside the block. Use subnet_of(block).'
--- solution
import ipaddress
from itertools import combinations
block = ipaddress.ip_network("10.20.0.0/22")
plan = {"office": "10.20.0.0/25", "guests": "10.20.1.0/24", "servers": "10.20.1.0/28"}

def problems(plan):
    nets = {name: ipaddress.ip_network(n) for name, n in plan.items()}
    found = [f"{name} is outside the block" for name, n in nets.items() if not n.subnet_of(block)]
    found += [f"{a} and {b} overlap" for a, b in combinations(nets, 2) if nets[a].overlaps(nets[b])]
    return found

print(problems(plan))
~~~
=== Accounts, Microsoft 365, backups and service. How IT is run in a company.
## identity | Accounts and permissions | 30
Who are you, and what may you do? These are two different questions. **Authentication** proves who you are. **Authorisation** decides what you may do.
In many companies **Active Directory** (AD) holds accounts, computers and groups in the local network. **Microsoft Entra ID** does the job for cloud services. The two are often synchronised, so that people have one account.
Three rules carry far:
- **Least privilege.** Give only what the job requires. Administrators have a separate account for administration.
- **Groups, not persons.** The person is placed in a role group, such as `Finance`, and the group gets the permission. When somebody changes jobs you change one membership.
- **The whole journey.** Joining, moving and leaving. Most forgotten permissions come from people who have changed jobs inside the company.
~~~py Find what is wrong in the accounts. Return the names of people who are in a group that their department should not have, or who have left but are still active. Sort the names.
allowed = {"Finance": {"finance-files", "all-staff"}, "Sales": {"crm", "all-staff"}}
people = [
    {"name": "Kim", "dept": "Finance", "left": False, "active": True, "groups": {"finance-files", "all-staff"}},
    {"name": "Robin", "dept": "Sales", "left": False, "active": True, "groups": {"crm", "finance-files"}},
    {"name": "Alex", "dept": "Sales", "left": True, "active": True, "groups": {"all-staff"}},
]

def review(people, allowed):
    return []

print(review(people, allowed))
--- check
assert review(people, allowed) == ["Alex", "Robin"], f'Alex has left but is active, and Robin still has finance-files. The function gives {review(people, allowed)}.'
assert review([{"name": "Bo", "dept": "Sales", "left": True, "active": False, "groups": set()}], allowed) == [], 'Someone who has left and is no longer active is in order.'
assert review([{"name": "Cy", "dept": "IT", "left": False, "active": True, "groups": {"crm"}}], allowed) == ["Cy"], 'A department that is missing in the list has no permissions at all. Use allowed.get(dept, set()).'
--- solution
allowed = {"Finance": {"finance-files", "all-staff"}, "Sales": {"crm", "all-staff"}}
people = [
    {"name": "Kim", "dept": "Finance", "left": False, "active": True, "groups": {"finance-files", "all-staff"}},
    {"name": "Robin", "dept": "Sales", "left": False, "active": True, "groups": {"crm", "finance-files"}},
    {"name": "Alex", "dept": "Sales", "left": True, "active": True, "groups": {"all-staff"}},
]

def review(people, allowed):
    found = []
    for p in people:
        extra = p["groups"] - allowed.get(p["dept"], set())
        if extra or (p["left"] and p["active"]):
            found.append(p["name"])
    return sorted(found)

print(review(people, allowed))
~~~
? Someone moves from Finance to Sales. What is most often forgotten?
- To give the new permissions
+ To take away the old ones
- To change the e-mail address
= The person asks for what is missing, but nobody asks to lose anything.
? Why give permissions to groups and not to persons?
+ It is easier to see and change who can do what
- It is required by law
- Groups are safer than passwords
= With 200 people and 50 folders, individual permissions quickly become impossible to survey.
? An employee is leaving on Friday. What do you do first on Friday afternoon?
- Delete the account
+ Block sign-in and end active sessions
- Wait until Monday
= Delete later, when files and e-mail have been handed over. Blocking is immediate and can be undone.
## microsoft-365 | Run Microsoft 365 | 30
Many companies have their e-mail, files and meetings in Microsoft 365. As an administrator you work with a few areas that are connected.
| Part | Used for | Think about |
| Entra ID | Accounts, groups, sign-in rules | Two-step verification for everyone |
| Exchange Online | E-mail and calendars | Shared mailboxes instead of shared passwords |
| SharePoint and Teams | Files and collaboration | Who owns the team, and what may be shared outside? |
| OneDrive | Personal files | What happens when the person leaves? |
| Intune | Computers and phones | Encryption, updates and remote wipe |
**Conditional Access** is rules for signing in: for example, two-step verification for everyone, no sign-in with old protocols, and only managed computers to sensitive data. Test every rule on a small group first. Keep an emergency account outside the rules, with a very long password in a safe and an alarm when it is used.
Three DNS records protect the company's name in e-mail: **SPF** lists who may send, **DKIM** signs every message and **DMARC** says what the receiver should do with those that fail.
~~~sort Shared mailbox | Team | OneDrive
Everyone in support answers info@ = Shared mailbox
A project with files, chat and meetings = Team
Your own half-finished draft = OneDrive
Invoices that three people take turns to handle by e-mail = Shared mailbox
Documents that must remain when a person leaves = Team
~~~
? A new rule for sign-in is going to be introduced. How do you begin?
- With everybody on Monday morning
+ With a small group and in report-only mode
- With the management only
= Then you see who would have been blocked, before anyone is blocked.
? Six people share one password for info@. What is better?
- A longer password
+ A shared mailbox that each one opens with their own account
- Six copies of each e-mail
= Then you can see who did what, and nobody needs a new password when someone leaves.
? What does DMARC do?
- Encrypts e-mail
+ Tells receivers what to do with messages that fail the check, and sends reports
- Stops all spam
= Begin with p=none, read the reports, and tighten to quarantine and reject.
## backup | Backups that work | 30
A backup exists for one reason: to be **restored**. Until you have tried, you only have a hope.
The rule **3-2-1** is easy to remember: three copies, on two different kinds of storage, one of them somewhere else. Today a fourth is added: one copy that **cannot be changed**, because ransomware looks for the backups first.
Two questions decide the design. Ask the business, not the technician:
- **RPO:** how much work may be lost? Backup every night means up to 24 hours.
- **RTO:** how long may it take until it works again?
Synchronisation is not a backup. If you delete a file in a synchronised folder, it is deleted everywhere.
~~~calc
Backup runs every fourth hour. How many hours of work can be lost at worst? = 4 ± 0 h
You restore 2 000 GB at 100 MB per second. How many hours does it take? 1 GB = 1 000 MB. = 5.6 ± 0.2 h
One full copy is 500 GB and every day changes 10 GB. How much storage do one full and 30 daily changes need? = 800 ± 5 GB
~~~
> Do a restore test every quarter. Pick a file, a mailbox and a whole server. Write down how long it took. That number is your real RTO, whatever it says in the plan.
? The files are in a folder that is synchronised with the cloud. Is it a backup?
- Yes, there are two copies
+ No, errors and deletions are synchronised as well
= Version history helps for a while, but a separate copy is needed.
? Which copy survives ransomware best?
- The one on a disk that is always connected
+ One that cannot be changed or that is not connected
- The one in the same server
= The attacker with administrator rights deletes everything that can be reached.
? Who decides how much data may be lost?
- The IT technician
+ The one responsible for the business
- The supplier
= IT says what each level costs. The business chooses.
## service-management | Tickets, priorities and service | 25
A support desk without order helps the one who shouts loudest. With order it helps where it matters most.
**Priority** comes from two questions: how many are affected (impact), and how long can it wait (urgency)?
| Who is affected | Can wait | Urgent |
| Many affected | Priority 2 | Priority 1 |
| Few affected | Priority 4 | Priority 3 |
Tell the difference between three kinds of case. An **incident** is something that has stopped, and the goal is to get it going again quickly. A **problem** is the cause behind it, and it is allowed to take time. A **request** is an order, such as a new computer.
Good notes answer: what was the fault, what was the cause, what did we do, and how do we know that it works?
~~~py Sort the queue. Lowest priority number first, and the oldest first when they are equal. `many` and `urgent` give the priority according to the table.
tickets = [
    {"id": 1, "many": False, "urgent": False, "age": 90},
    {"id": 2, "many": True, "urgent": True, "age": 5},
    {"id": 3, "many": False, "urgent": True, "age": 30},
    {"id": 4, "many": True, "urgent": False, "age": 60},
    {"id": 5, "many": False, "urgent": True, "age": 45},
]

def queue(tickets):
    return [t["id"] for t in tickets]

print(queue(tickets))
--- check
r = queue(tickets)
assert r[0] == 2, 'Ticket 2 affects many and is urgent, so it comes first.'
assert r == [2, 4, 5, 3, 1], f'The order should be [2, 4, 5, 3, 1], but it is {r}. Many affected is priority 2, few and urgent priority 3.'
--- solution
tickets = [
    {"id": 1, "many": False, "urgent": False, "age": 90},
    {"id": 2, "many": True, "urgent": True, "age": 5},
    {"id": 3, "many": False, "urgent": True, "age": 30},
    {"id": 4, "many": True, "urgent": False, "age": 60},
    {"id": 5, "many": False, "urgent": True, "age": 45},
]

def queue(tickets):
    def priority(t):
        if t["many"]:
            return 1 if t["urgent"] else 2
        return 3 if t["urgent"] else 4
    return [t["id"] for t in sorted(tickets, key=lambda t: (priority(t), -t["age"]))]

print(queue(tickets))
~~~
? The mail server is down for everybody. What is the first goal?
- To find the root cause
+ To get it working again, and tell people
- To write a report
= Restore first. The cause is examined afterwards, as a problem.
? The same printer has been restarted by support 14 times. What should happen?
- A fifteenth restart
+ A problem case that finds the cause
- The user should be more careful
= Fourteen incidents with the same cause are one problem.
? Which note is the most useful?
- Fixed
+ Disk C was full because of old logs. Deleted 40 GB and set up cleaning every week. Checked with Kim.
- User error
= The next person can do the same thing, and can see if it returns.
#! project-small-company | Project: IT for a small company | 480
A firm with 20 people has shared passwords, no backup and a server under a desk. You have one month and a limited budget. This is a very common first job.
~~~do Deliver
- A list of everything: computers, accounts, services, suppliers and what they cost
- The five largest risks, in order, with a proposal for each
- Separate accounts for everyone, with two-step verification
- A backup according to 3-2-1 and a report from a restore you have done
- A checklist for new employees and one for people who leave
- A way to report faults, and a list of what counts as urgent
- A one-hour course for the staff about passwords and phishing
~~~
~~~do Practise for real
- Build it in a free test environment or with two virtual machines
- Let a friend play the owner and ask difficult questions about cost
- Hold the course for real people, and change it afterwards
~~~
=== Monitor, document, change and recover. For those who are responsible when it matters.
## monitoring | Monitoring that wakes the right person | 30
Good monitoring discovers problems before the users do, and stays quiet the rest of the time.
Measure from the outside in. First: **can the user do the job?** Then the services, and last the individual server. A server at 95 percent processor may be perfectly fine, if the users are happy.
Every alarm must pass three questions: does someone have to do something, now, and do they know what? Otherwise it is information and belongs in a chart. Too many alarms teach people to ignore them all.
A single bad value is noise. Require that it lasts, and let it clear at a lower value than it was triggered, so that the alarm does not flutter.
~~~py Write `alarms(values, limit, count)` that returns the positions where an alarm **starts**. It starts when `count` values in a row are above `limit`. The same alarm must not start again until a value has been at or below the limit.
def alarms(values, limit, count):
    return [i for i, v in enumerate(values) if v > limit]

print(alarms([50, 95, 60, 95, 96, 97, 98, 40, 95, 95, 95], 90, 3))
--- check
r = alarms([50, 95, 60, 95, 96, 97, 98, 40, 95, 95, 95], 90, 3)
assert 1 not in r, 'A single high value at position 1 should not give an alarm.'
assert r == [5, 10], f'The alarms should start at positions 5 and 10, but the function gives {r}.'
assert alarms([90, 90, 90], 90, 2) == [], 'Exactly at the limit is not above it.'
--- solution
def alarms(values, limit, count):
    starts, row = [], 0
    for i, v in enumerate(values):
        row = row + 1 if v > limit else 0
        if row == count:
            starts.append(i)
    return starts

print(alarms([50, 95, 60, 95, 96, 97, 98, 40, 95, 95, 95], 90, 3))
~~~
? The team gets 200 alarms a day and acts on three. What do you do?
- Hire more people
+ Remove or change those that nobody needs to act on
- Turn off all of them
= Go through one week. Every alarm must lead to an action, or it should be a chart.
? What is the best single thing to monitor for a web shop?
- The processor of the server
+ That a test purchase goes through
- The number of files
= It checks the whole chain just as the customer experiences it.
? A disk is 80 percent full. When is it urgent?
- Always
+ It depends on how fast it is filling up
- Never
= 80 percent that grows one percent a year can wait. One percent an hour cannot.
## change-and-documentation | Change without chaos | 30
Most major outages begin with a change that somebody made. That is no reason to stop changing, but a reason to do it in small, controlled steps.
A change needs five answers: **what** and why, **who is affected**, **how do we test**, **how do we go back**, and **how do we know that it succeeded**? The way back must be tried in advance. Decide a time when you turn around, before you start.
Documentation has different readers:
- **The drawing:** how is it connected? One page.
- **The runbook:** what do I do at 03:00 when alarm X comes? Exact commands.
- **The decision:** why did we choose this? Half a page, with the alternatives you rejected.
Put the documents where people look, with an owner and a date. A wrong manual is worse than none.
~~~sort Standard change | Needs approval | Emergency
Replace a keyboard = Standard change
Monthly updates according to the usual routine = Standard change
New firewall for the whole company = Needs approval
Move the database to a new server = Needs approval
Close a hole that is being used by attackers right now = Emergency
~~~
? It is 23:30, the change was due to be finished at 23:00 and "almost works". What do you do?
- Go on, it is nearly finished
+ Go back, as decided in advance
- Go home
= That is why the time is decided before, when everybody is rested. "Almost" is how nights become mornings.
? What belongs in a runbook?
- The history of the system
+ Exact steps, commands and whom to call
- The names of everyone who has worked with it
= The reader is tired and stressed. Let a new colleague try it, and improve what was unclear.
? Why write down the alternatives you rejected?
+ So that the next person does not have to start the discussion again without knowing the reasons
- To blame somebody
- Because it looks thorough
= In two years the conditions may have changed. Then you can see if the reasons still hold.
## disaster-recovery | When everything goes down | 35
Fire, ransomware or a broken cooling system: one day it happens. A recovery plan turns panic into a list.
Begin with the business. Which activities must work, and what do they depend on? The order usually becomes: network and power, identities (without sign-in nothing works), backups, databases and finally applications.
Keep the plan **somewhere that does not depend on what has gone down**. A plan on the file server is no help when the file server is encrypted. Print the phone numbers.
Practise. Begin with a **tabletop exercise**: two hours around a table with an invented event. Then restore for real in an isolated environment.
~~~py Work out the order in which the systems must be started. `needs` tells what every system requires. Return a list where everything comes after what it needs, in alphabetical order when several are possible. Raise `ValueError` if there is a circle.
needs = {
    "shop": ["database", "identity"],
    "database": ["storage"],
    "identity": ["network"],
    "storage": ["network"],
    "network": [],
}

def start_order(needs):
    return sorted(needs)

print(start_order(needs))
--- check
r = start_order(needs)
assert sorted(r) == sorted(needs), 'Every system should be in the list exactly once.'
for s, ds in needs.items():
    for d in ds: assert r.index(d) < r.index(s), f'{s} is started before {d}, which it needs.'
assert r == ["network", "identity", "storage", "database", "shop"], f'When several can start, take them in alphabetical order. You got {r}.'
try: start_order({"a": ["b"], "b": ["a"]})
except ValueError: pass
except RecursionError: raise AssertionError('A circle makes the function run for ever. Discover that nothing can be started, and raise ValueError.')
else: raise AssertionError('a needs b and b needs a. That should raise ValueError.')
--- solution
needs = {
    "shop": ["database", "identity"],
    "database": ["storage"],
    "identity": ["network"],
    "storage": ["network"],
    "network": [],
}

def start_order(needs):
    order = []
    while len(order) < len(needs):
        ready = sorted(s for s in needs if s not in order and all(d in order for d in needs[s]))
        if not ready:
            raise ValueError("circle: " + ", ".join(sorted(set(needs) - set(order))))
        order.append(ready[0])
    return order

print(start_order(needs))
~~~
? Where should the recovery plan be?
- Only on the file server
+ Also on paper or somewhere independent of your own systems
- In the head of the manager
= The day you need it, your own systems may be out of reach.
? Why does identity come early in the order?
- It is the easiest
+ Almost everything else requires that someone can sign in
- It is the smallest
= Think also of yourselves: how do you sign in when the sign-in service is down?
? The restored server works. What do you check before the users are let in?
- That it looks nice
+ That what caused the damage is gone and that the data is complete
- Nothing
= If the attacker is still there, you start again from the beginning tomorrow.
## lead-it | Lead IT as a service | 30
At this level the hard part is choosing. There is always more to do than there is time and money.
**Translate into consequences.** "The server is old" does not move a management team. "If it breaks we cannot invoice for three days, and it happens within two years with about one chance in three" does.
**Total cost** is more than the purchase: licences, power, time, training and removal. Compare over the whole life, often three to five years.
**Suppliers** need an owner on your side. Agree on what is measured, what happens when it is not kept, and how you get your data back when you leave.
**Automate** what is done often and always in the same way. Do not automate a bad process, because then you just make errors faster.
~~~py Compare two proposals over five years. Return the name of the cheaper one and the difference in kronor. `once` is paid at the start and `yearly` every year. The hours are per year.
options = {
    "own server": {"once": 90000, "yearly": 12000, "hours": 60},
    "cloud service": {"once": 10000, "yearly": 38000, "hours": 10},
}

def cheapest(options, years, hour_cost):
    return "own server", 0

print(cheapest(options, 5, 600))
--- check
assert cheapest(options, 5, 600) == ("cloud service", 100000), f'With 600 kr per hour the cloud service is 100000 kr cheaper over five years, but you got {cheapest(options, 5, 600)}.'
assert cheapest(options, 5, 100) == ("own server", 25000), 'With 100 kr per hour the own server is 25000 kr cheaper. Calculate instead of writing the answer.'
--- solution
options = {
    "own server": {"once": 90000, "yearly": 12000, "hours": 60},
    "cloud service": {"once": 10000, "yearly": 38000, "hours": 10},
}

def cheapest(options, years, hour_cost):
    totals = {n: o["once"] + years * (o["yearly"] + o["hours"] * hour_cost) for n, o in options.items()}
    best, second = sorted(totals, key=totals.get)[:2]
    return best, totals[second] - totals[best]

print(cheapest(options, 5, 600))
~~~
? How do you describe a risk to the management?
- With technical details
+ What can happen, how likely it is, what it costs and what you propose
- By saying that it is urgent
= They decide about money and risk every day. Give them the same kind of basis for IT.
? A task takes two minutes, is done twice a year and is easy. Should it be automated?
- Yes, everything should
+ No, it costs more to build and maintain than it gives
= Four minutes a year. Take what is done every day, or what goes wrong when done by hand.
? What do you agree with a cloud supplier before you sign?
- The colour of the logo
+ How you get your data out, and what happens when the service is down
= It is easy to get in. The way out must be decided while you still have something to negotiate with.
#! project-recovery-exercise | Final project: the recovery exercise | 900
Lead a real exercise, in a company, a club or with friends who play the roles. You are responsible for the scenario, the plan and the lessons learned.
~~~do Before
- Choose three important activities and agree on RPO and RTO with the person responsible
- Draw what they depend on, all the way to power and sign-in
- Write the plan: order, commands, contacts and who decides
- Write a scenario with five events that arrive during the exercise, such as "the backup from yesterday is damaged"
~~~
~~~do During and after
- Run the tabletop exercise in two hours, with one person who only takes notes
- Restore at least one system for real in an isolated environment and time it
- Compare the times with the promised RTO
- Hold a review without blame: what helped, what was missing, what was luck?
- Make a list with owner and date for each improvement, and follow up after a month
- Present the result to a decision-maker in ten minutes
~~~
? The exercise shows that recovery takes 30 hours, but 8 were promised. What do you do?
- Write 8 in the report
+ Show the figure and propose either an investment or a new promise
- Practise until the number is right
= The purpose of the exercise is to find the difference on a calm Tuesday.
