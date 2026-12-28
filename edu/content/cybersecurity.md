title: Cybersecurity
short: Learn to protect people, companies and industrial plants. Practise finding attacks in logs, fixing insecure code and leading an incident.
intro: Security is about protecting what matters, not about being afraid. You learn to think like a defender, from your own password to a whole factory.
need: Only the browser. Everything is defence, practised on invented examples. From the Foundation level it helps to know a little Linux, networks and Python.
outcomes: explain risks so that others understand and act; protect accounts, networks and backups; find attacks in logs and write rules that detect them; fix the most common holes in code; protect industrial control systems according to IEC 62443; lead an incident and build a security programme
=== What security is, how fraudsters work and how you protect yourself and others.
## what-is-security | What is security about? | 15
Security protects three things. The first letters make it easy to remember: **CIA**.
- **Confidentiality:** only the right people can see it. Your medical record.
- **Integrity:** it is right and has not been changed. Your bank balance.
- **Availability:** it works when it is needed. The emergency number.
Different businesses rank them in different ways. A bank fears wrong numbers. A water works fears most of all that the pumps stop.
**Risk** is how likely something is, multiplied by how bad it gets. You can never remove all risks. You choose which ones to reduce, and which ones you can live with.
Protection comes in **layers**. A house has a lock, an alarm and insurance. If one layer fails, the next is still there.
~~~sort Confidentiality | Integrity | Availability
A customer list ends up on the internet = Confidentiality
Somebody changes the account number on an invoice = Integrity
The website is down on the busiest shopping day = Availability
A colleague reads salaries they should not see = Confidentiality
The temperature limit in a freezer is changed secretly = Integrity
All files are locked by ransomware = Availability
~~~
? What is integrity in security?
- Being honest
+ That information is right and has not been changed without permission
- That nobody can read it
= A changed account number can cost more than a leaked one.
? Why several layers of protection?
+ Because any single one can fail
- Because it looks impressive
- Because one is always free
= Layers give you time to discover the attack before it reaches what matters.
? A risk is unlikely but would sink the company. What do you do?
- Ignore it
+ Take it seriously and reduce either the likelihood or the damage
- Wait until it happens
= Backups do not prevent a fire, but they make it possible to survive one.
## phishing | See through fraud | 20
Fraudsters do not attack computers but feelings. They use a few triggers again and again: **hurry, fear, authority, curiosity, kindness**.
Read an address from the **end**. In `login.bank.example.com-check.net/bank` the real owner is `com-check.net`. Everything before is decoration.
| Sign | Example |
| Something must happen now | "Your account closes in two hours" |
| New payment details | "We have changed banks" |
| Secrecy | "Do not tell anyone, it is a surprise" |
| An unusual way | Gift cards, a private number, a QR code on a sticker |
Voices and videos can be faked today, so the face of a manager in a call is no proof. Agree on a rule: money and passwords are **always** checked through another channel, whoever is asking.
Did you click? It happens to everyone. **Tell somebody at once.** The first ten minutes are worth more than all excuses.
~~~sort Stop and check | Probably fine
The "manager" asks for gift cards by text message = Stop and check
A reminder about a meeting that you booked yourself = Probably fine
A supplier writes that they have a new account number = Stop and check
An approval request on your phone that you did not start = Stop and check
A newsletter that you signed up for, without a request to log in = Probably fine
~~~
~~~py Write `real_owner(url)` that returns the last two parts of the host name, for example `com-check.net`. That is enough for ordinary domains. (Real programs use a list, because some countries have endings such as co.uk.)
from urllib.parse import urlsplit

def real_owner(url):
    return url

print(real_owner("https://login.bank.example.com-check.net/bank"))
--- check
W = {"https://login.bank.example.com-check.net/bank": "com-check.net", "https://www.example.com/login": "example.com", "https://example.com@evil.test/x": "evil.test", "http://example.org:8443/": "example.org", "https://EXAMPLE.com": "example.com"}
for u, w in W.items(): assert real_owner(u) == w, f'{u} belongs to {w}, but you got {real_owner(u)}. Use urlsplit(url).hostname.'
--- solution
from urllib.parse import urlsplit

def real_owner(url):
    host = urlsplit(url).hostname
    return ".".join(host.split(".")[-2:])

print(real_owner("https://login.bank.example.com-check.net/bank"))
~~~
? Who owns https://example.com.safe-login.net?
- example.com
+ safe-login.net
- Nobody
= Read from the end of the host name.
? Your phone asks you to approve a sign-in that you did not start. What does it mean?
- A fault in the phone
+ Somebody probably has your password. Refuse, change it and report it
- That you should approve so that it stops
= Repeated requests are a method for making you tired. Never approve what you did not start.
? A colleague admits that they clicked on a link. What do you say?
- How could you?
+ Thank you for telling us so quickly
- Do not tell anyone
= Anyone who is shamed keeps quiet the next time, and then the attack goes on for weeks.
@old cyber 1 accounts-and-access
@old cyber 5 backups-that-survive
## updates-and-devices | Protect your devices | 20
A phone or a computer that is updated, locked and encrypted stops most attacks.
- **Update automatically,** including the browser and the router. When a hole becomes known, attacks begin within days.
- **Lock the screen** and turn on encryption (BitLocker, FileVault, or on by default in the phone). Then a stolen computer is only a lost machine.
- **Install from known sources.** Ask why a torch app wants to read your contacts.
- **Do not work as administrator** every day.
- **Separate.** Put cameras, televisions and other gadgets in the guest network, away from the computer with the family photos.
- **An old device** that no longer gets updates should not be on the internet.
Open wireless networks are less dangerous than they were, because almost everything is encrypted with HTTPS. The largest risk is a false login page. Your own phone as a hotspot is the simplest protection.
~~~do Check your own devices today
- Automatic updates are on in the computer and in the phone
- The screen locks by itself within five minutes
- The disk is encrypted, and I know where the recovery key is
- The router has a new password and the latest software
- I have removed three apps that I do not use
- I know how to lock and erase the phone if it disappears
~~~
? A laptop is stolen on a train. What decides if it is a data leak?
- How expensive it was
+ If the disk was encrypted and the screen was locked
- If it was switched on
= Without encryption the disk can be moved to another computer and read.
? An old camera at home no longer gets updates. What do you do?
- Nothing, it works
+ Replace it, or put it in a network without access to the internet and your other devices
- Turn the lens around
= Old cameras are used in large attacks without the owner noticing anything.
? Why are security updates more urgent after they have been published?
+ Attackers read the update and learn what the hole was
- They become more expensive
- They stop working
= The update is a description of the fault, for anyone who can read it.
#! project-family-security | Project: security for a family or club | 120
Choose a family, a club or a small business that says yes. Help them to become clearly safer in one evening.
~~~do Do this together with them
- List what is most important: photos, money, member lists, the website
- For each one: what could happen, and how bad would it be?
- Start a password manager and change the five most important passwords
- Turn on two-step verification for e-mail and bank-like services
- Set up a backup and restore a file as proof
- Agree on a rule for payments, and on what you do when somebody has clicked
- Write it on one page, in words that everybody understands
- Come back after a month. What is still working?
~~~
? The family thinks that the password manager is difficult. What do you do?
- Insist
+ Begin with one person and the three most important accounts, and help them until it feels easy
- Write the passwords on a note on the screen
= Security that is not used is no security. A small step that lasts beats a large one that is abandoned.
=== Networks, logs, encryption and code. The technician's tools for protection.
@old cyber 0 divide-the-network
@old cyber 2 firewall-rules
## hashing-and-encryption | Encryption, hashing and signatures | 35
Three tools that are often confused:
| Tool | Answers | Can it be undone? |
| Encryption | Who can read it? | Yes, with the key |
| Hash | Has it been changed? | No |
| Signature | Who made it, and is it unchanged? | It is verified with a public key |
A **hash** is a fingerprint. Change one letter and the whole print is different.
**Passwords** must never be stored, not even encrypted. Store a slow hash with a unique **salt**: Argon2, scrypt or bcrypt. Slowness is the point. An ordinary SHA-256 can be guessed thousands of millions of times per second.
**HTTPS** combines them. Certificates show who the server is, a key is agreed upon, and then fast encryption does the job.
The first rule: **do not invent your own encryption.** Use well-known libraries with their standard settings.
~~~py Store and check a password in the right way. Use `hashlib.scrypt` with a random salt of 16 bytes. Compare with `hmac.compare_digest`, which takes the same time whether it is right or wrong.
import hashlib, hmac, os

def store(password):
    return hashlib.sha256(password.encode()).hexdigest()

def check(password, stored):
    return store(password) == stored

s = store("correct horse")
print(check("correct horse", s), check("wrong", s))
--- check
import re
a, b = store("secret"), store("secret")
assert a != b, 'The same password gives the same result both times. Use os.urandom(16) as a salt, and store it with the hash.'
assert check("secret", a) and check("secret", b), 'The right password should be accepted.'
assert not check("Secret", a) and not check("", a), 'A wrong password must be refused.'
assert 'scrypt' in src, 'Use hashlib.scrypt, which is slow on purpose.'
assert 'compare_digest' in src, 'Compare with hmac.compare_digest.'
--- solution
import hashlib, hmac, os

def slow_hash(password, salt):
    return hashlib.scrypt(password.encode(), salt=salt, n=2**14, r=8, p=1)

def store(password):
    salt = os.urandom(16)
    return salt.hex() + ":" + slow_hash(password, salt).hex()

def check(password, stored):
    salt, wanted = stored.split(":")
    return hmac.compare_digest(slow_hash(password, bytes.fromhex(salt)).hex(), wanted)

s = store("correct horse")
print(check("correct horse", s), check("wrong", s))
~~~
? Why should a password hash be slow?
- To save power
+ So that each guess costs an attacker time
- Because the computer is old
= A tenth of a second does not disturb a person who signs in, but ruins thousands of millions of guesses.
? What is the salt for?
- To make the password longer to write
+ To give equal passwords different hashes, so that ready-made tables do not help
- To encrypt the hash
= The salt is not secret. It only has to be unique.
? A file on a website has its checksum on the same page. What does it protect against?
+ Errors during the download, but not someone who has taken over the page
- Everything
- Nothing
= An attacker changes both. A signature with a key that is kept somewhere else protects better.
## secure-code | Close the most common holes | 40
Most holes in web programs have the same origin: **data from outside is treated as code**.
- **SQL injection:** a form field becomes part of the database question. Protection: parameters, always.
- **Cross-site scripting (XSS):** text from a user becomes a script in another person's browser. Protection: escape on output. Modern frameworks do it, unless you turn it off.
- **Broken access control:** you change `/invoice/17` to `/invoice/18` in the address and see someone else's. Protection: check the ownership on the server at **every** request. This is the most common of all.
- **Path traversal:** the file name `../../etc/passwd`. Protection: check where the path ends up.
Checks in the browser are for comfort. Only what the server checks counts.
~~~py The function has two holes. It can be fooled with SQL, and it shows other people's invoices. Correct both. `user` is the one who is signed in. Return the amount, or `None` if the invoice does not exist or belongs to someone else.
import sqlite3
db = sqlite3.connect(":memory:")
db.executescript("""
CREATE TABLE invoice (id INTEGER, owner TEXT, amount INTEGER);
INSERT INTO invoice VALUES (17, 'kim', 500), (18, 'alex', 90000);
""")

def amount(user, invoice_id):
    row = db.execute("SELECT amount FROM invoice WHERE id = " + invoice_id).fetchone()
    return row[0] if row else None

print(amount("kim", "17"))
print(amount("kim", "18"))
--- check
assert amount("kim", "17") == 500, 'Kim should still see their own invoice.'
assert amount("kim", "18") is None, "Kim can read Alex's invoice. Add the owner to the question."
for x in ("0 OR 1=1", "17 OR id=18", "0 UNION SELECT amount FROM invoice WHERE id=18", "18 --"):
    try: r = amount("kim", x)
    except Exception as e: raise AssertionError(f'The input {x!r} gives an error: {e}. With parameters it only becomes an invoice that does not exist.')
    assert r is None, f'The input {x!r} fools the function and gives {r}. Use ? and send the values separately.'
assert amount("x' OR '1'='1", "18") is None, 'The user name must also be sent as a parameter.'
--- solution
import sqlite3
db = sqlite3.connect(":memory:")
db.executescript("""
CREATE TABLE invoice (id INTEGER, owner TEXT, amount INTEGER);
INSERT INTO invoice VALUES (17, 'kim', 500), (18, 'alex', 90000);
""")

def amount(user, invoice_id):
    row = db.execute("SELECT amount FROM invoice WHERE id = ? AND owner = ?", (invoice_id, user)).fetchone()
    return row[0] if row else None

print(amount("kim", "17"))
print(amount("kim", "18"))
~~~
> Only test systems that you own or have written permission to test. Without permission it is a crime, even with good intentions. Many companies have a page that describes how to report a hole safely.
? The button "Delete" is hidden for ordinary users. Is it enough?
- Yes
+ No, the server must also check the permission
- Yes, if the button is well hidden
= Anyone can send the request without the button.
? What stops SQL injection for certain?
- Removing apostrophes
+ Parameters, so that data never becomes part of the question
- A long password
= Filters can be walked around. Separation cannot.
? A comment with <script> runs in the browsers of other visitors. What was missing?
- A firewall
+ Escaping when the text is shown
- Encryption
= < should become &lt;, so that the browser shows it instead of running it.
@old cyber 4 traces-in-the-log
@old cyber 6 update-without-stopping
#! project-lab | Project: your own practice lab | 300
Build a small network in virtual machines, separated from everything else. Here you can attack and defend without hurting anybody.
~~~do Build it safely
- Two or three virtual machines in a **separate** network without contact with your home network
- One of them is a web program made for practice, with known holes
- One of them collects logs from the others
- Take a snapshot, so you can go back
~~~
~~~do Practise
- Find and use one hole in the practice program. Then find the traces of it in the log
- Close the hole in the code, and show that the attack no longer works
- Write a firewall that only lets through what is needed
- Write a detection rule that finds the attack, and test it with ordinary traffic as well
- Write a report on two pages: finding, risk, proof and measure. One page for a technician and one for a manager
~~~
~~~sh Warm up with an invented log. Which address tried many times, and did it get in?
@file /home/student/auth.log
02:11 fail admin 198.51.100.7
02:11 fail root 198.51.100.7
02:12 fail admin 198.51.100.7
08:59 ok kim 10.0.0.40
02:13 fail backup 198.51.100.7
02:14 ok backup 198.51.100.7
09:10 fail alex 10.0.0.41
09:10 ok alex 10.0.0.41
@goal Count failed attempts per address, the most first :: out 4 198.51.100.7
@goal See if that address succeeded: `grep` twice with a pipe :: only 02:14 ok backup 198.51.100.7
@goal Write the name of the account that must be locked in `lock.txt` :: is /home/student/lock.txt backup
@solution
grep fail auth.log | awk '{ print $4 }' | sort | uniq -c | sort -rn
grep 198.51.100.7 auth.log | grep ok
echo backup > lock.txt
~~~
? You have learned an attack in your lab and wonder if your school is vulnerable. What do you do?
- Test it at night
+ Ask the person responsible for written permission first
- Test only a little
= The skill is the same for attackers and defenders. Permission is the difference.
? Why must the practice machines be in a separate network?
- To make them faster
+ They have known holes, and somebody else could use them to reach your real devices
- The program requires it
= Vulnerable machines never belong on a network with something you care about.
? You have closed the hole. How do you prove it?
- By saying that the code is changed
+ By running the same attack again and seeing it fail, while ordinary use still works
- By restarting the server
= Keep the attack as an automatic test. Then the hole cannot come back unnoticed.
=== Threat modelling, detection, rules and incidents. You protect a whole organisation.
## threat-modelling | Threat modelling | 35
It is a hundred times cheaper to find a weakness on a whiteboard than in production. Threat modelling is four questions:
1. What are we building? Draw it, with arrows for data and lines where the **trust changes**.
2. What can go wrong?
3. What do we do about it?
4. Did we do it well enough?
For the second question **STRIDE** helps. Go through every arrow that crosses a line:
| Letter | Threat | Protection |
| S | Pretending to be someone else | Strong sign-in |
| T | Changing data | Signatures, permissions |
| R | Denying that you did it | Logs that cannot be changed |
| I | Leaking information | Encryption, least privilege |
| D | Making it unavailable | Limits, capacity |
| E | Getting higher permissions | Checks on the server |
Invite those who build, those who operate and those who know the business. An hour is enough for a new function.
~~~sort Spoofing | Tampering | Information disclosure | Denial of service
Somebody signs in with a stolen password = Spoofing
The price is changed on the way from the browser = Tampering
An error message shows the database password = Information disclosure
A robot fills in the form 10 000 times a minute = Denial of service
A sensor is replaced by a false one that sends good values = Spoofing
The backup is on an open storage area = Information disclosure
~~~
? Where in the drawing do you look first?
- At the prettiest box
+ Where data crosses from less trusted to more trusted
- At the database
= That is where input must be checked and the identity proved.
? When should a threat model be made?
- After the first attack
+ When something is designed, and again when it changes
- Once a decade
= A living page that is updated with the design is worth more than a thick report.
? You find 40 threats. What next?
- Fix all of them before anything is released
+ Rank them by risk, and write down which ones you accept and who decided
- Hide the list
= An accepted risk with a name on it is a decision. An unspoken one is a trap.
@old cyber 3 nis2-and-iso-27001
## detection | Write rules that find attacks | 40
Sooner or later somebody gets in. The question is whether you notice it in ten minutes or ten months.
Describe **behaviour**, not just addresses. An attacker changes address in a second, but must always do certain things: sign in, look around, move on, take data. **MITRE ATT&CK** is an open map of these methods. Use it to see which ones you would notice.
A detection rule needs: what it looks for, which log is required, what a **normal** explanation could be, and what the person on duty should do.
Two numbers pull in different directions. **Precision:** how many of the alarms are real? **Recall:** how many of the real attacks are found? If one attack in ten thousand events is real, even a rule that is 99 percent right drowns you in false alarms.
~~~py Write `detect(events, tries, window)`. Return a sorted list of addresses that have had at least `tries` failed sign-ins **followed by a success** from the same address, all within `window` seconds before the success. Events are `(time, address, ok)` in order of time.
def detect(events, tries, window):
    return []

events = [(0, "A", False), (10, "A", False), (20, "A", False), (25, "A", True),
          (30, "B", False), (31, "B", True),
          (40, "C", False), (50, "C", False), (60, "C", False)]
print(detect(events, 3, 60))
--- check
assert detect(events, 3, 60) == ["A"], f'Only A has three failures and then a success. C never got in and B only failed once. You got {detect(events, 3, 60)}.'
e = [(0, "D", False), (500, "D", False), (1000, "D", False), (1001, "D", True)]
assert detect(e, 3, 60) == [], 'The failures are spread over a long time. Only count those within the window before the success.'
assert detect(e, 3, 1001) == ["D"], 'With a longer window D should be found.'
e = [(0, "E", False), (1, "F", False), (2, "E", False), (3, "F", True)]
assert detect(e, 2, 60) == [], 'Do not mix the addresses. F has only one failure.'
--- solution
def detect(events, tries, window):
    failed, found = {}, set()
    for time, address, ok in events:
        if not ok:
            failed.setdefault(address, []).append(time)
        elif sum(time - t <= window for t in failed.get(address, [])) >= tries:
            found.add(address)
    return sorted(found)

events = [(0, "A", False), (10, "A", False), (20, "A", False), (25, "A", True),
          (30, "B", False), (31, "B", True),
          (40, "C", False), (50, "C", False), (60, "C", False)]
print(detect(events, 3, 60))
~~~
~~~calc
1 000 000 events a day, 10 are attacks. The rule finds all 10 and is wrong on 1 percent of the rest. How many false alarms? = 10000 ± 10 alarms
What share of the alarms are real, in percent? = 0.1 ± 0.01 %
You improve the rule to 0.01 percent wrong. How many false alarms? = 100 ± 1 alarms
~~~
? One password is tried against 500 accounts, once each. Which rule finds it?
- Five failures on the same account
+ Failures on many different accounts from the same source in a short time
- None
= It is called password spraying, and it is made to go under the limit per account.
? A rule gives 300 alarms a day, all false. What do you do?
- Ask for more staff
+ Change it, or remove it until it can be made better
- Leave it on, just in case
= It hides the one that is real, and teaches people to click it away.
? Why is a rule on an IP address weak?
+ The attacker changes it in a moment
- Addresses are secret
- It uses too much memory
= Use such lists for blocking what is already known, and behaviour for discovering what is new.
## vulnerability-management | Prioritise vulnerabilities | 35
A scan of a normal company finds thousands of holes. Nobody can close all of them this week. Choosing correctly is the whole job.
Ask four questions:
1. **Is it being used** in real attacks? There are public lists, such as CISA's KEV.
2. **Can it be reached** from the internet, or only from inside?
3. **What does it lead to?** A test machine or the payroll?
4. **How likely** is it to be used soon? EPSS gives an estimate from 0 to 1.
**CVSS** says how serious the hole is in itself, from 0 to 10. It says nothing about your environment. A 9.8 on a machine that is switched off can wait. A 7 that is being used right now against your public server cannot.
Agree on times, for example: known attacks on something public, 48 hours. Critical in other cases, 14 days. The rest, at the next maintenance. If you cannot update, reduce the risk in another way and write down until when.
~~~py Sort the list. Give every hole a deadline in days: 2 if `exploited` and `public`; 14 if `exploited` **or** if `cvss` is at least 9 and `public`; 30 if `cvss` is at least 7; otherwise 90. Return `(id, days)` with the shortest time first, and the highest cvss first when equal.
holes = [
    {"id": "H1", "cvss": 9.8, "exploited": False, "public": False},
    {"id": "H2", "cvss": 7.2, "exploited": True, "public": True},
    {"id": "H3", "cvss": 9.1, "exploited": False, "public": True},
    {"id": "H4", "cvss": 5.0, "exploited": False, "public": True},
    {"id": "H5", "cvss": 6.5, "exploited": True, "public": False},
]

def plan(holes):
    return sorted(((h["id"], 90) for h in holes))

print(plan(holes))
--- check
r = plan(holes)
assert r[0] == ("H2", 2), 'H2 is being used in attacks and is public. It comes first, with 2 days, even though its CVSS is lower.'
assert r == [("H2", 2), ("H3", 14), ("H5", 14), ("H1", 30), ("H4", 90)], f'You got {r}.'
--- solution
holes = [
    {"id": "H1", "cvss": 9.8, "exploited": False, "public": False},
    {"id": "H2", "cvss": 7.2, "exploited": True, "public": True},
    {"id": "H3", "cvss": 9.1, "exploited": False, "public": True},
    {"id": "H4", "cvss": 5.0, "exploited": False, "public": True},
    {"id": "H5", "cvss": 6.5, "exploited": True, "public": False},
]

def plan(holes):
    def days(h):
        if h["exploited"] and h["public"]:
            return 2
        if h["exploited"] or (h["cvss"] >= 9 and h["public"]):
            return 14
        return 30 if h["cvss"] >= 7 else 90
    return [(h["id"], days(h)) for h in sorted(holes, key=lambda h: (days(h), -h["cvss"]))]

print(plan(holes))
~~~
? What does CVSS 9.8 tell you on its own?
- That you must work tonight
+ That the hole is serious in general, but not how exposed you are
- That someone has broken in
= Your environment decides the risk.
? An old machine in production cannot be updated. What do you do?
- Forget it
+ Isolate it, limit who can reach it, monitor it and plan the replacement with a date
- Switch it off at once
= Compensating measures are fine, as long as they are written down and have an end date.
? What must you know before you can handle vulnerabilities at all?
+ Which systems you have and who owns them
- Which attackers exist
- The price of all scanners
= You cannot protect what you do not know about. The inventory is always step one.
@old cyber 7 first-hours
#! project-assessment | Project: a security assessment | 480
Examine a real small organisation that has given written permission. You will show them the way, not break in.
~~~do Agree first
- Written permission: what may be examined, when, how and by whom
- What you do if you find something serious, and how the report is protected
~~~
~~~do Examine
- Interview three people about what must not stop
- Inventory of systems, accounts, suppliers and data
- Permissions, two-step verification, updates, backup and restore test
- What is visible from the internet, with tools that only look
- A threat model for the most important system
~~~
~~~do Deliver
- The five largest risks, with likelihood, consequence and a proposal with cost
- What can be done on Monday, within a month and within a year
- A comparison with the ten areas in NIS2 Article 21, if they are covered by it
- A presentation in 20 minutes without technical abbreviations
- A follow-up after three months
~~~
? You find an open customer register on the first day. What do you do?
- Save it for the report
+ Tell the contact person at once, in the way you agreed
- Download it as proof
= Serious findings are reported immediately. Take the smallest possible proof, never the data itself.
=== Industrial security, leading incidents, economy and programmes. For those who are responsible.
## industrial-security | Protect industrial control systems | 40
In an office a restart is annoying. In a plant it can hurt people. That turns the order around: **safety and availability first**.
The standard series **IEC 62443** is built for this. Three ideas carry it:
- **Zones and conduits.** Group equipment with the same need for protection in a zone. All traffic between the zones goes through a controlled conduit.
- **Security levels, SL 1 to 4.** From protection against mistakes, to protection against skilled attackers with large resources. Each zone gets the level it needs.
- **Shared responsibility** between owner, integrator and supplier.
In practice you begin with a **zone in between** (DMZ) for the office and the plant. No connection goes straight through. Remote access goes through a jump host, with two-step verification, a time limit and recording, and somebody in the plant opens it.
Be careful with tools. An active scan can knock out an old PLC. Listen passively instead, and test on spare equipment.
Never connect the safety system to the ordinary network without very good reason.
~~~py Check the flows. The levels are office 4, dmz 3.5, scada 3, control 2 and safety 1. Return the flows that break the rules: 1) nothing may go straight between level 4 and anything below 3.5, 2) nothing at all may be sent **to** `safety`, 3) the protocols `telnet` and `ftp` are never permitted. Keep the order.
level = {"office": 4, "dmz": 3.5, "scada": 3, "control": 2, "safety": 1}
flows = [("office", "dmz", "https"), ("office", "control", "s7"), ("scada", "dmz", "opcua"),
         ("scada", "control", "opcua"), ("control", "safety", "modbus"), ("safety", "scada", "opcua"),
         ("scada", "control", "telnet"), ("scada", "office", "smb")]

def violations(flows):
    return []

for f in violations(flows):
    print(f)
--- check
w = [("office", "control", "s7"), ("control", "safety", "modbus"), ("scada", "control", "telnet"), ("scada", "office", "smb")]
g = violations(flows)
assert ("scada", "office", "smb") in g, 'The rule applies in both directions: scada straight to the office is not allowed either.'
assert ("safety", "scada", "opcua") not in g, 'Data may go from safety, but not to it.'
assert g == w, f'You got {g}.'
--- solution
level = {"office": 4, "dmz": 3.5, "scada": 3, "control": 2, "safety": 1}
flows = [("office", "dmz", "https"), ("office", "control", "s7"), ("scada", "dmz", "opcua"),
         ("scada", "control", "opcua"), ("control", "safety", "modbus"), ("safety", "scada", "opcua"),
         ("scada", "control", "telnet"), ("scada", "office", "smb")]

def violations(flows):
    found = []
    for a, b, protocol in flows:
        high, low = max(level[a], level[b]), min(level[a], level[b])
        if (high == 4 and low < 3.5) or b == "safety" or protocol in ("telnet", "ftp"):
            found.append((a, b, protocol))
    return found

for f in violations(flows):
    print(f)
~~~
? A supplier wants a permanent VPN straight to the PLC. What do you offer?
- What they ask for
+ Access through a jump host that is opened when needed, with their own accounts and a log
- No access at all
= They need to do their job, and you need to know when, who and what.
? How do you make an inventory of an old plant safely?
- With a fast scan of everything
+ By listening to the traffic passively, and with drawings and a walk through the plant
- By restarting the units
= Old equipment can stop from unexpected packets. The walk also finds what is not in any drawing.
? What comes first in a plant if security and personal safety are in conflict?
+ Personal safety
- Confidentiality
- The budget
= An emergency stop must never require a password.
## incident-command | Lead an incident | 40
In a crisis the technology is seldom the most difficult part. It is the coordination.
**Roles.** One **incident leader** who decides and does not sit at the keyboard. One who leads the technical work, one who handles communication and one who writes a **log** of everything with times. In a small company one person has several roles, but say which ones aloud.
**Rhythm.** Short meetings at fixed times: what do we know, what do we believe, what do we do now, who does what by when?
**The phases:** prepare, detect, limit, remove, recover, learn. Limiting is a balance. If you switch off everything the business stops. If you wait, it spreads. Decide in advance who may pull the plug.
**Reporting.** For organisations covered by NIS2, an early warning is required within 24 hours, a notification within 72 hours and a final report within a month. For personal data, GDPR normally gives 72 hours. Check with a lawyer what applies to you, **before** it happens.
**Communication.** Say what you know, what you are doing and when you will speak next. Never guess about the extent. Use another channel than the one the attacker may be reading.
~~~py Work out the deadlines. `aware` is when you became aware of the incident. Return a dictionary with the times for `early` (24 h), `notification` (72 h) and `final`, which here is 30 days after the notification deadline, and `next`: the name of the first one that has not passed at the time `now`, or `None`.
from datetime import datetime, timedelta

def deadlines(aware, now):
    return {"early": aware, "notification": aware, "final": aware, "next": "early"}

print(deadlines(datetime(2026, 3, 2, 22, 30), datetime(2026, 3, 4, 8, 0)))
--- check
D = datetime; a = D(2026, 3, 2, 22, 30); r = deadlines(a, D(2026, 3, 4, 8, 0))
assert r["early"] == D(2026, 3, 3, 22, 30), 'The early warning is 24 hours after you became aware.'
assert r["notification"] == D(2026, 3, 5, 22, 30), 'The notification is 72 hours after, also counted from when you became aware.'
assert r["final"] == D(2026, 4, 4, 22, 30), 'The final report is counted from the notification deadline here.'
assert r["next"] == "notification", f'On 4 March at 08:00 the early warning has passed, so the next is notification, not {r["next"]}.'
assert deadlines(a, a)["next"] == "early" and deadlines(a, D(2027, 1, 1))["next"] is None, 'At the start the next is early, and when all have passed it is None.'
--- solution
from datetime import datetime, timedelta

def deadlines(aware, now):
    result = {"early": aware + timedelta(hours=24), "notification": aware + timedelta(hours=72)}
    result["final"] = result["notification"] + timedelta(days=30)
    result["next"] = next((name for name, t in result.items() if t >= now), None)
    return result

print(deadlines(datetime(2026, 3, 2, 22, 30), datetime(2026, 3, 4, 8, 0)))
~~~
? The incident leader is the best technician. What is the danger?
+ They sink into the technology, and nobody leads
- None
- They become too fast
= Let the best technician work on the technology, and someone else keep the overview.
? The journalist asks how many customers are affected. You do not know. What do you say?
- Hardly any
+ We are investigating, and will give an update at 15:00
- No comment
= A guess that turns out to be wrong costs more trust than the incident itself.
? Why must the plan be ready before?
- For the auditor
+ Because nobody finds contacts, permissions and legal deadlines calmly at three in the morning
- It is a tradition
= Practise it as well. A plan that nobody has tried is a draft.
## risk-in-money | Express risk in money | 35
Red, yellow and green say little. Is a red one worth two yellow ones? A management team decides about money, so speak that language, and be honest about how uncertain it is.
A simple start is **expected loss per year**:
```
expected loss = times per year × cost each time
```
A measure is worth it if it lowers the expected loss by more than it costs. But the average hides the worst year. So describe a **range**: "in nine years out of ten below 2 million, in one year out of ten above".
Estimate in intervals: "I am 90 percent sure that it costs between 0.5 and 4 million." Then let the computer simulate ten thousand years. It is called the **Monte Carlo method**.
~~~py Simulate. Each year an incident happens with the probability `p`. If it does, the cost is evenly distributed between `low` and `high`. Write `simulate` that returns a list of yearly costs. Use `rng.random()` and `rng.uniform(low, high)`.
import random

def simulate(p, low, high, years, rng):
    return [0] * years

years = sorted(simulate(0.3, 0.5, 4.0, 10_000, random.Random(1)))
print("mean per year ", round(sum(years) / len(years), 2), "million")
print("9 years of 10 below", round(years[8999], 2), "million")
--- check
y = simulate(0.3, 0.5, 4.0, 20_000, random.Random(7))
assert len(y) == 20_000, 'There should be one value per year.'
share = sum(v > 0 for v in y) / len(y); assert 0.28 < share < 0.32, f'About 30 percent of the years should have an incident, but it is {share:.0%}.'
hit = [v for v in y if v > 0]; assert min(hit) >= 0.5 and max(hit) <= 4.0 and 2.15 < sum(hit) / len(hit) < 2.35, 'The cost should be evenly distributed between low and high.'
--- solution
import random

def simulate(p, low, high, years, rng):
    return [rng.uniform(low, high) if rng.random() < p else 0 for _ in range(years)]

years = sorted(simulate(0.3, 0.5, 4.0, 10_000, random.Random(1)))
print("mean per year ", round(sum(years) / len(years), 2), "million")
print("9 years of 10 below", round(years[8999], 2), "million")
~~~
~~~calc
An attack is expected every fifth year and costs 3 million. Expected loss per year in thousands? = 600 ± 1 thousand
A measure for 150 thousand a year halves the likelihood. What does it save net per year, in thousands? = 150 ± 1 thousand
~~~
? What is wrong with only showing the average?
- Nothing
+ It hides the unusual year that could sink the company
- It is too exact
= That is why insurance exists: rare and large losses that you cannot carry yourself.
? You are uncertain about an estimate. What do you do?
- Leave it out
+ Give a range, and say what it is based on
- Guess an exact number
= An honest range is more useful than a false decimal.
? A measure costs more than the loss it prevents. What do you recommend?
- To do it anyway
+ Not to do it, unless the law or danger to people requires it
- To hide the calculation
= Laws and human lives are not weighed against kronor in the same way.
## security-programme | Build a security programme | 40
Single measures die when the enthusiast leaves. A programme lives on.
**Begin with a framework,** so that nothing is forgotten. NIST CSF 2.0 has six functions: govern, identify, protect, detect, respond and recover. ISO 27001 is the choice when you need a certificate. They fit together well.
**Three questions each quarter:** where are we, where do we want to be, and which three things move us the most?
**Measure what changes behaviour.** "The share of accounts with two-step verification" and "days until a critical hole is closed" are good. "The number of blocked attacks" only sounds impressive.
**Build it into the work.** Security in code: threat model at design, automatic scanning in the pipeline, a list of all components (SBOM), signed deliveries and a clear way to report holes. The EU's Cyber Resilience Act makes much of this a legal requirement for products with digital parts.
**Suppliers** are part of your surface. Rank them by what they can do to you, and set requirements in the agreement.
**Culture** is what happens when nobody is watching. It is built by managers who follow the rules themselves, and by thanking those who report.
~~~py Choose measures within a budget. Each one has a cost and a reduction of risk. Return the names of the combination that gives the largest reduction without exceeding the budget, sorted. With few measures you can try all the combinations.
from itertools import combinations

options = {"MFA": (40, 90), "Backup test": (20, 40), "New firewall": (90, 60), "Training": (30, 35), "Logging": (60, 70)}

def choose(options, budget):
    return []

print(choose(options, 130))
--- check
from itertools import combinations as _c
def _b(o, b):
    return max((sum(o[n][1] for n in s) for r in range(len(o) + 1) for s in _c(o, r) if sum(o[n][0] for n in s) <= b))
for b in (20, 60, 90, 130, 150, 240):
    g = choose(options, b); assert sum(options[n][0] for n in g) <= b, f'With the budget {b} your choice costs too much: {g}.'
    v = sum(options[n][1] for n in g); assert v == _b(options, b), f'With the budget {b} it is possible to reduce the risk by {_b(options, b)}, but {g} only gives {v}.'
assert choose(options, 130) == sorted(choose(options, 130)), 'Sort the names.'
--- solution
from itertools import combinations

options = {"MFA": (40, 90), "Backup test": (20, 40), "New firewall": (90, 60), "Training": (30, 35), "Logging": (60, 70)}

def choose(options, budget):
    best, value = [], 0
    for size in range(len(options) + 1):
        for names in combinations(options, size):
            cost = sum(options[n][0] for n in names)
            gain = sum(options[n][1] for n in names)
            if cost <= budget and gain > value:
                best, value = sorted(names), gain
    return best

print(choose(options, 130))
~~~
? Which measure says the most about real security?
- The number of blocked e-mails
+ The time from a known critical hole to a closed one
- The number of pages in the policy
= It shows if the organisation can act, and it can be improved.
? The management asks: are we secure? What do you answer?
- Yes
- No
+ These are our three largest risks, this is what we do about them and this is what we accept
= Security is not a state but an ongoing choice.
? A developer reports a serious mistake of their own. What do you do as a manager?
- Give a warning
+ Say thank you, fix it together and change what made the mistake possible
- Keep quiet about it
= How you react this time decides if you hear about the next one.
#! project-security-lead | Final project: head of security for 90 days | 1200
You have just been appointed in a company with 200 people, a factory and a web shop. It covers a real case, an invented company or your own workplace.
~~~do Day 1 to 30: understand
- Meet every department: what must not stop, and what are they worried about?
- Inventory and a map of zones for both the office and the factory
- A risk register with ten risks in money and ranges, each with an owner
- A quick check of the basics: two-step verification, backup, updates, remote access
~~~
~~~do Day 31 to 60: act
- Carry out the three measures that give the most
- Write an incident plan and hold an exercise with the management
- Write five detection rules and test them
- Set requirements for the three most important suppliers
~~~
~~~do Day 61 to 90: make it last
- A plan for a year with budget, measures and goals, chosen from a framework
- Security in the way the company develops and buys
- A report to the board on two pages
- A presentation where somebody plays a critical finance director
~~~
? The factory manager refuses all changes during production. How do you begin?
- Report them to the board
+ Start with what does not touch production, listen to their risks and plan the rest for the maintenance stop
- Do it at night without telling anyone
= They know what a stop costs. When you share the goal, that person becomes your best ally.
