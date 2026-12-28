"""The pages of edu.salmanyahya.com: start, study paths, practice and for teachers."""
PATHS = [
 ('young', 'Young explorer', 'You are about 10 to 15 years old, or just curious. Everything is written so that you can read it by yourself.', [('python', 1), ('it', 1), ('robotics', 1), ('cybersecurity', 1)]),
 ('it-technician', 'IT technician', 'You want to help people, look after networks and run IT for a company.', [('it', 1), ('it', 2), ('linux', 1), ('it', 3), ('cybersecurity', 2), ('linux', 2)]),
 ('automation-engineer', 'Automation engineer', 'You want to design, program and commission machines and plants.', [('automation', 1), ('automation', 2), ('it', 2), ('automation', 3), ('robotics', 2), ('cybersecurity', 2), ('automation', 4)]),
 ('robot-programmer', 'Robot programmer', 'You want to get robots to work in a cell, and understand the mathematics behind it.', [('robotics', 1), ('python', 1), ('robotics', 2), ('automation', 2), ('robotics', 3), ('python', 2), ('robotics', 4)]),
 ('cloud-engineer', 'Cloud and DevOps engineer', 'You want to build and run services that others depend on.', [('linux', 1), ('python', 1), ('cloud', 1), ('linux', 2), ('cloud', 2), ('linux', 3), ('cloud', 3), ('cloud', 4)]),
 ('security-specialist', 'Security specialist', 'You want to protect companies and industry, and lead when something happens.', [('it', 2), ('cybersecurity', 1), ('linux', 2), ('cybersecurity', 2), ('python', 2), ('cybersecurity', 3), ('cybersecurity', 4)]),
]
HERO = '''ladder = ["Start", "Foundation",
          "Professional", "Advanced"]

for number, level in enumerate(ladder, 1):
    print("█" * number * 6, level)

print("Change my code and press Run again!")'''

def pages(b):
    C, E, A, HUB = b.C, b.E, b.A, b.HUB; old = [C[k] for k in b.ORDER]
    lessons = sum(x['kind'] == 'lesson' for c in old for x in c['lessons']); projects = sum(x['kind'] == 'project' for c in old for x in c['lessons'])
    code, term = sum('check' in d for _, d in b.Lab.py), len(b.Lab.sh); quiz = sum(len(L['bank']) for c in old for L in c['levels'])
    n = [0]
    def tryit(code, h='Try it now', p=''): n[0] += 1; return f'<div class="prac py"><h2 class="h3">{h}</h2>{f"<p>{p}</p>" if p else ""}<div class="src"><textarea spellcheck="false" autocapitalize="off" autocomplete="off" autocorrect="off" wrap="off" aria-label="Python code">{E(code)}</textarea><pre class="outp" tabindex="0" aria-label="Output" hidden></pre></div><div class="acts"><button type="button" class="btn try">Run</button><button type="button" class="zero">Start over</button></div><p class="res" role="status"></p></div>'
    rows = ''.join(f'<li><a href="{b.host(c["key"])}/">{b.icon(c["key"])}<h3>{E(c["title"])}</h3><p>{E(c["short"])}</p>{b.bar(c, str(sum(x["kind"] == "lesson" for x in c["lessons"])) + " lessons")}</a></li>' for c in old)
    lv = ''.join(f'<li><span class="coil" aria-hidden="true">{"".join("<i class=on></i>" if j <= i else "<i></i>" for j in range(4))}</span><h3>{name}</h3><p><b>{b.WHO[i]}.</b> {t}</p></li>' for i, (name, t) in enumerate(zip(b.LEVELS, (
        'Short lessons in plain words. You get something to work within minutes.', 'The tools and habits that everyone in the field uses every day.', 'Real tasks, real faults and the way of working you meet at a company.', 'Design, responsibility and the choices that have no answer in the back of the book.'))))
    home = f'''<header class="wrap hhero"><div><h1>Learn by doing, from the first step to the expert level</h1><p class="lead">Seven courses in technology, in one place. You read a little, try it at once in the browser and get an answer straight away. No account, nothing to install.</p><div class="acts"><a class="btn" href="#courses">Choose a course</a><a class="go" href="/paths">Help me choose</a></div></div>{tryit(HERO)}</header>
<section class="sec wrap" id="courses"><h2 class="sub">Seven courses</h2><ul class="rungs crs7">{rows}</ul></section>
<section class="dark sec"><div class="wrap"><h2 class="sub">Four levels in every course</h2><ol class="lv4">{lv}</ol><p class="lead lvn">Each level ends with a project for real life and a test with new questions every time. Altogether there are {lessons} lessons, {projects} projects, {code + term} coding and terminal tasks that are checked automatically, and {quiz} questions.</p></div></section>
<section class="sec wrap srch"><h2>Find a lesson</h2><form class="find" role="search"><label for="q">What do you want to learn?</label><input id="q" type="search" autocomplete="off" placeholder="For example subnet, loops or backup"><p class="res" role="status"></p></form><ul class="hits"></ul></section>
<section class="cta on-orange sec"><div class="wrap"><h2>Ten minutes a day is enough to begin</h2><div class="acts"><a class="btn" href="/practice">Do a quick drill</a><a class="go" href="{b.MAIN}/larportal" lang="sv">Kurserna på svenska</a></div></div></section>'''
    def path(p):
        k, name, who, steps = p; ids = []; li = ''; tot = 0
        for c, l in steps:
            L = C[c]['levels'][l - 1]; i = [x['id'] for x in L['lessons']] + [L['tid']]; m = sum(int(x['min']) for x in L['lessons'] if x['kind'] == 'lesson'); tot += m
            li += f'<li><a href="{b.host(c)}/#level-{l}">{b.icon(c)}<span class="nm">{E(C[c]["title"])}: {L["name"]}</span><span class="pbar" data-bar="{c}" data-ids="{".".join(i)}"><b><i></i></b><span data-zero="{len(L["lessons"]) - 1} lessons">{len(L["lessons"]) - 1} lessons</span></span></a></li>'
        return f'<section class="lvl" id="{k}"><div class="lvl-h"><h2>{name}</h2><p>{who}</p><p class="muted">About {round(tot / 60)} hours of lessons, plus the projects.</p></div><ol class="rows psteps">{li}</ol></section>'
    paths = f'''<header class="wrap phead"><h1>Study paths</h1><p class="lead">Not sure where to begin? Follow a path that leads to a role. Take the steps in order, and skip what you already know by passing the test for that level.</p></header><div class="wrap lvls">{''.join(map(path, PATHS))}</div>'''
    ds = ''.join(b.drill(k) for k in b.DRILLS); where = {'binary': ('it', 'binary-and-ip'), 'subnet': ('it', 'subnetting'), 'ports': ('it', 'ports-and-protocols'), 'chmod': ('linux', 'permissions'), 'analog': ('automation', 'signals'), 'ohm': ('automation', 'signals'), 'angle': ('robotics', 'coordinates'), 'uptime': ('cloud', 'reliability-goals')}
    for k, (c, s) in where.items():
        assert any(x['slug'] == s for x in C[c]['lessons']), (c, s); ds = ds.replace(f'id="{k}"><h3>Drill: ', f'id="{k}"><p class="dl"><a href="{b.host(c)}/{s}">Read the lesson</a></p><h3>')
    shell = b.exercise('sh', 'This is a free playground. Try whatever you like. **Start over** gives you a new computer.', '@file /home/student/readme.txt\nWelcome! Try: ls, cat readme.txt, mkdir test\n@file /home/student/data/temps.csv\n08:00;20.5\n09:00;21.0\n10:00;23.5\n@goal Show the average of the temperatures with `awk` :: out 21.6667\n@solution\nawk -F\';\' \'{ s += $2 } END { print s / NR }\' data/temps.csv', 'hub/practice', 'free'); b.Lab.sh.pop()
    prac = f'''<header class="wrap phead"><h1>Practice</h1><p class="lead">Short drills that never run out of questions, and open workshops where you decide.</p></header>
<section class="wrap"><h2 class="sub">Drills</h2><div class="drills">{ds}</div></section>
<section class="sec wrap"><h2 class="sub">Workshops</h2><div class="shops">{tryit("temps = [20.5, 21.0, 23.5]" + chr(10) + "print(sum(temps) / len(temps))", "Python", "Write any program you like. Your code is saved in this browser.")}{shell.replace("<h3>Practice in the terminal</h3>", '<h2 class="h3">Linux terminal</h2>')}</div>
<div class="olist"><a href="{b.MAIN}/en/robot">{b.icon("robotics")}Robot lab: program an arm in RAPID</a><a href="{b.host("automation")}/start-stop-motor">{b.icon("automation")}PLC simulator: start and stop a motor</a><a href="{b.host("automation")}/fault-with-the-meter">{b.icon("automation")}Find the fault with the meter</a></div></section>'''
    rub = [('What is judged', 'On the way', 'Reached', 'Beyond'), ('It works', 'Works with help or in one case', 'Works in all the cases that were asked for', 'Handles faults and unexpected use'), ('Understanding', 'Describes what was done', 'Explains why it works', 'Compares with other solutions and their drawbacks'), ('Way of working', 'Tries things at random', 'Tests one thing at a time and takes notes', 'Plans, tests and improves from feedback'), ('Communication', 'Shows the result', 'Explains so that a classmate can repeat it', 'Adapts the explanation to the listener')]
    tbl = '<div class="tbl" tabindex="0"><table><thead><tr>' + ''.join(f'<th scope="col">{c}</th>' for c in rub[0]) + '</tr></thead><tbody>' + ''.join('<tr>' + f'<th scope="row">{r[0]}</th>' + ''.join(f'<td>{c}</td>' for c in r[1:]) + '</tr>' for r in rub[1:]) + '</tbody></table></div>'
    teach = f'''<header class="wrap phead"><h1>For teachers and mentors</h1><p class="lead">Everything is open and works in an ordinary browser, on a school computer or a phone. Pupils need no account, no e-mail address and no installation.</p></header>
<div class="wrap tch"><section><h2>One lesson in 45 minutes</h2><ol class="li"><li><b>5 minutes:</b> ask a question from everyday life that the lesson answers.</li><li><b>10 minutes:</b> read the text together, and let the pupils guess before you show the example.</li><li><b>20 minutes:</b> everyone does the exercise, in pairs. One writes and one explains, then they change.</li><li><b>10 minutes:</b> the questions at the end. Let someone who answered wrongly tell how they were thinking.</li></ol></section>
<section><h2>Age and level</h2><ul class="li"><li><b>From about 10 years:</b> the level Start in Python, IT, Robotics and Cybersecurity, with an adult nearby.</li><li><b>Upper secondary school:</b> Start and Foundation in all the courses.</li><li><b>Vocational education and work:</b> Professional and Advanced. The projects suit a study group of three or four people.</li></ul></section>
<section><h2>Assess the projects</h2><p>The projects have no answer key. This table helps you to talk about quality.</p>{tbl}</section>
<section><h2>Privacy</h2><p>Progress is saved in a small cookie and in the browser on the pupil’s own device. It is not sent to any register, and nobody can see who has done what. If the browser data is cleared, the progress starts again. Fonts come from Google, and Python is fetched from the public network jsDelivr the first time someone presses Run.</p></section>
<section><h2>Safety</h2><p>The exercises in security are about defence and use invented examples. Remind the pupils that they may only test systems they own or have written permission for. Work on real electricity and real robots requires a qualified supervisor.</p></section>
<section><h2>Something wrong or missing?</h2><p><a href="{b.MAIN}/en/contact">Write to Salman</a> and say which lesson it is about.</p></section></div>'''
    P = b.page; S = ['shell.js', 'drill.js', 'edu.js']
    return {'/': P(HUB, '/', 'Learn technology by doing | Salman Yahya Education', 'Free courses in Python, IT, Linux, automation, robotics, cloud and cybersecurity. From beginner to advanced, with practice in the browser.', home, 'courses', '', ['edu.js']),
            '/paths': P(HUB, '/paths', 'Study paths | Salman Yahya Education', 'Follow a path to a role: IT technician, automation engineer, robot programmer, cloud engineer or security specialist.', paths, 'paths', '', ['edu.js']),
            '/practice': P(HUB, '/practice', 'Practice: drills and workshops | Salman Yahya Education', 'Endless drills in subnetting, binary numbers, ports, file permissions, signals and more. Plus Python and a Linux terminal in the browser.', prac, 'practice', '', S),
            '/teachers': P(HUB, '/teachers', 'For teachers | Salman Yahya Education', 'How to use the courses in class: lesson plan, levels, assessment of projects, privacy and safety.', teach, 'teachers', '', ['edu.js'])}
