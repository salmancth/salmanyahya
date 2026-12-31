# Education portal

The site behind `edu.salmanyahya.com` and its nine course addresses. Plain HTML, CSS and JavaScript, built by one Python script. An account is optional (see Good to know).

| Address | Content |
|---|---|
| `edu` | All courses, study paths, practice drills, page for teachers, search |
| `it.edu`, `python.edu`, `linux.edu`, `network.edu`, `automation.edu`, `robotics.edu`, `cloud.edu`, `cybersecurity.edu`, `itsm.edu` | One course each, four levels: Start, Foundation, Professional, Advanced |

Each level ends with a project and a test of 12 random questions (80 percent to pass).

## Work with it

```
python -X utf8 edu/build.py          # content -> edu/dist (not in git)
python -X utf8 edu/test.py python    # runs every solution of one course, and checks that the start code fails
python -X utf8 edu/audit.py          # links, anchors, ids, titles, descriptions
python -X utf8 edu/preview.py        # http://edu.localhost:4190, http://python.localhost:4190 ...
bash edu/publish.sh python           # uploads and compares; no name means all ten
```

## Two languages

Every page exists in English (`/first-program`) and Swedish (`/sv/first-program`), with the same address name, the same exercises and shared progress. The menu links to the other language.

- `content/sv/<course>.md` is the Swedish text. It must have the same lessons, exercises and right answers as the English file; `build.py` stops if they differ.
- In the code, `_('English', 'Svenska')` (Python) and `m_('English', 'Svenska')` (JavaScript) hold the texts of the pages themselves.
- Code, variable names, program output and the answers of the practice terminal stay in English, as at work. Explanations, comments, goals and feedback are translated.
- `python -X utf8 edu/test.py sv python` runs the Swedish exercises. Change both files when you change a lesson.

## The large courses: `content/more/`

Automation has 548 lessons, Networking about 100, IT service management about 60 and the other courses about 250 each. Apart from the core lessons above, their lessons are in `content/more/<course>-<level>-<number>.txt`, with both languages in the same file. `mix.py` splits them.

- `English ¦ Svenska` on one line. A line without the sign is the same in both languages. Inside a line: `{{English¦Svenska}}`.
- `+++ Module ¦ Modul` starts a group of lessons, and `## address | Title ¦ Titel` starts a lesson.
- Exercises: `py` (Python), `sh` (terminal), `sort`, `calc`, `order` (put lines in order), `fill` (write a short answer), `do` (a task away from the screen), `drill`, `shift` (a day at work: situations with choices), in Robotics `rap` (write RAPID for a robot cell) and in Automation `st` (program a PLC in structured text).
- In a `rap` exercise the start program must fail its goals and the solution must reach them. `static/cell.js` runs the program together with the main site's `rapid.js`. Copy an exercise in `content/more/robotics-1-*.txt` to see the format.
- In an `st` exercise, `@in` and `@out` are the signals, `@sim` a hidden signal, `@plant` one line of code that plays the machine, and `@goal text :: test` a test that starts from zero. In a test, `x:=1` sets a signal, `200ms` lets time pass, `y=1` checks, `y#3` counts rising edges and `never:a&b` must never happen. The start program must fail at least one test and the solution must pass them all. `static/plc.js` runs the program.
- In a `net` exercise (Networking) `topo.py` reads the drawing: `@switch`, `@router` and `@pc` with a place, `@link`, `@conf` for what is already set, `@goal text :: rule` and `@solution` with `[R1]` or `[R1 conf]`. `static/net.js` is the simulator: it answers commands and really forwards the packets, so that a goal such as `ping PC1 SRV` is true only when it works. The rules are listed at the end of `net.js` (`&&`, `||` and `!` may be used).
- When a course has files in `content/more/`, the `+++` lines in its core file are not used.
- In a `sh` exercise, `@cmd` is a command with a fixed answer, `@fail` one that goes wrong, and `@rootcmd` one that needs sudo. `| after ...` makes the answer depend on an earlier command.
- A `shift` starts with the time (`@07:10`). Then at least four situations: `?` what happens, `+` the good choice, `-` at least two others, and `=` after each one for what it leads to. A wrong choice costs time, and the learner chooses again.
- `python -X utf8 test.py linux only:shift-` tests only the exercises whose address has that text.
- `bash edu/check.sh linux` tests one course in both languages at the same time. Do not change the address of a lesson that is online: the learner's progress is stored under it.

## The ship project: `/ship` on the Automation address

A made-up ferry, M/S Nordvik, gets a new control system: ten PLCs, AVEVA SCADA, Windows servers and a network ring. 33 lessons in `content/ship/`, in both languages in the same file, and a simulator at `/ship-simulator`. It is not connected to any shipping company; keep it that way (no real names, logos or data).

- `ship.py` builds the pages, the drawings and the files to download. `phases.txt` holds the line under each phase, `references.txt` the sources, `protocols.txt` the forms and `windows/` the PowerShell scripts. The scripts have not been run on a real server.
- In a lesson, a line that starts with `@@` puts in something ready-made: `@@film`, `@@shot`, `@@draw`, `@@plc`, `@@io`, `@@ip`, `@@alarms`, `@@ps`, `@@dl`, `@@yt`, `@@code`, `@@refs`. Look in `special()` in `ship.py`.
- `static/ship-plc.js` holds the ten PLC programs, their signals and the alarms. `static/ship.js` is the ship itself (engines, tanks, network) and `static/ship-ui.js` the screens and the eight tasks. The I/O list, the alarm list and the programs in the lessons all come from `ship-plc.js`, so change them there.
- `content/ship/media/` holds the films and pictures, recorded from the simulator. If you change a screen, they must be recorded again.
- `python -X utf8 test.py ship` and `python -X utf8 test.py sv ship` test the exercises.

## Case projects: three in every course, two in Networking and IT service management

Made-up companies. First ones: `/clinic-project` (it), `/heat-project` (python), `/newspaper-project` (linux), `/mill-project` (robotics), `/bus-project` (cloud) and `/water-project` (cybersecurity); Automation has the ship. Second ones: `/school-project` (it), `/bakery-project` (python), `/forest-project` (linux), `/dairy-project` (automation), `/parcel-project` (robotics), `/runapp-project` (cloud) and `/proof-project` (cybersecurity). Keep them made up: no real names, logos or data.

- All of a project is in `content/case/<course>.txt` (the second one in `<course>-2.txt`, a third would be `<course>-3.txt`), both languages in one file. A new file there makes a new project. Progress is saved under the file name, so do not rename files that are online. Search for the company name first, so that it is not a real one; `case.py` builds the pages, the box on the course page and the tiles on the home page.
- Third ones, shorter with 7 or 8 steps: `/merge-project` (it), `/blood-project` (python), `/radio-project` (linux), `/lock-project` (automation), `/window-project` (robotics), `/flood-project` (cloud) and `/door-project` (cybersecurity).
- Networking: `/festival-network` and `/factory-network`. IT service management: `/bus-desk` and `/two-become-one`.
- The top of the file holds name, texts, four facts (`fact:`), sources (`ref:`) and the picture (`@@hero` to `@@end`, SVG 520 x 320). The steps are written like other lessons.
- Extra blocks in a step, each ended by `@@end`: `@@draw W H | label | caption` (lines `b` box, `r` frame, `t` text, `l` line), `@@file name [show] | label` (a file to download) and `@@form name | label` (a Word form, `.` is an empty cell).
- `python -X utf8 test.py case` and `python -X utf8 test.py sv case` test all of them; `case:linux` only one.

## Files

- `content/<course>.md` the material. `build.py` reads it, and also brings in the older lessons from `../courses.py` where a line says `@old <course> <number> <address>`.
- `hub.py` the pages on `edu`.
- `harness.py` runs a learner's Python and the checks. The same file is used in the browser and in `test.py`.
- `static/py.js` Python in the browser (Pyodide from jsDelivr, in a worker). `static/shell.js` the simulated Linux. `static/drill.js` the drills. `static/edu.js` everything else on the page.
- `static/edu.css` is added after the main site's `site.css`.

The easiest way to write a lesson is to copy one with the same kind of exercise in `content/`.

## Good to know

- Progress is kept in the learner's browser only, in one small cookie per course shared by the ten addresses. Every lesson, test and project step is one bit in it. The place of the bit comes from `content/ids.json`, which the build adds new lessons to. Commit that file, and never remove or move anything in it: every learner's progress would point at the wrong lessons.
- Accounts are optional: `accounts.py` (pages), `static/account.js`, `account/app.php` (server). Login is a code by e-mail, no passwords. On the server `app.php`, `rules.json` and `exam.json` are in `~/edu-account`, outside the public folders, and make their own `data.db` (SQLite), `key`, a copy per weekday and `errors.log` there. Never delete or publish those. Every address has a small `api.php`. `python -X utf8 edu/account/test.py` tests the server part, `publish.sh account` sends it. Mail and robot check come from the main site's `site/api/mail.php`.
- A certificate needs the core lessons, the four projects and the four tests of a course, **one big project** (any of them) and the **final exam**: 20 questions, five from each level, 16 right to pass, 40 minutes, and 24 hours before the next try. The server chooses and marks the questions. `build.py` writes the list to `account/rules.json`, so publish `account` too when core lessons or projects change.
- The exam questions are in `edu/exam/<course>.txt`, which is **not in git** because anybody could read the answers here. Keep a copy somewhere safe. `# 1` starts a level, `? lesson | question ¦ fråga` a question, and the first answer is the right one. Without the folder no `exam.json` is made, and `publish.sh account` stops if there is none.
- Profile (all optional): name, telephone, city, country, date of birth, what you do, school or workplace, goal and picture. The picture is made square and small in the browser. A date of birth under 13 years is refused. Only the name is shown on a certificate, and anybody with the number can read that.
- Weekly reminder by e-mail: off until the learner chooses a weekday under My account. cron on the server runs `php ~/edu-account/app.php remind` at 17:10, 18:10 and 19:10 Swedish time (the later runs only retry what failed). Nothing is sent when the goal for the last seven days is reached, or when the learner has not visited for 60 days. The link in the e-mail opens `/reminder`, and mail programs can stop it with one click (`List-Unsubscribe`). With `EDU_DATA` set, the command writes the e-mails to files in that folder and sends nothing. Errors end up in `errors.log`.
- `/today` asks five questions from finished lessons. What is missed comes back tomorrow, the rest after 1, 3, 7, 16 and 35 days. That is kept in the browser.
- The logbook in a `do` exercise stays in the browser and can be downloaded from the project page.
- The preview runs the account server as well, with an empty register and no mail: the code is in `dev-mail.json` in a temporary folder.
- `/progress` on `edu` gives the learner a link with everything that is done. The part after `#` is read only in the browser. All the cookies together must stay below about 8,000 characters, or the web server answers 400 on every page. Everything done is now about 800.
- Networking and IT service management are written in one bilingual file each, `content/network.txt` and `content/itsm.txt`, in the same format as `content/more/`. They cover the same subjects as Cisco CCNA and ITIL, but are independent: no copied text, no logos, no exam questions from there, and the pages and the certificate say that they give no such certification. Keep it that way.
- The nine course addresses are "DNS only" in Cloudflare on purpose. The free certificate there does not cover names this deep, so the web host's own certificate is used.
- The code a learner writes runs only in that learner's browser, never on the server.
- Certificates are offered by NordDelta Academy (norddelta.academy): `nord()` in `edu/build.py` writes that as text last in the footer, and the certificate names the academy as issuer (Salman's decision). No logo, at Salman's request. Do not repeat other claims from their website here, such as partners or accreditation, unless they are confirmed.
