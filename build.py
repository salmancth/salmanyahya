"""Builds site/ in Swedish and English.  Run:  python build.py
All text lives in this file as (Swedish, English) pairs."""
import html, json, pathlib
OUT = pathlib.Path(__file__).parent / 'site'
TEL, TELH = '+46761883683', '+46 76 188 36 83'
LI, GH = 'https://www.linkedin.com/in/salman-yahya/', 'https://github.com/salmancth'
L = 0
def t(v): return v[L] if isinstance(v, tuple) else v
def e(v): return html.escape(t(v), quote=False)

MARK = '<svg class="mark" viewBox="0 0 64 64" aria-hidden="true"><path class="s" d="M27 14H10v18h17v18H10"/><g class="arm l"><path class="s" d="M46 31 36 14"/></g><g class="arm r"><path class="s" d="M46 31 57 14"/></g><path class="s" d="M46 31v19"/><circle cx="46" cy="31" r="7.5" fill="#ff5b14"/></svg>'

# ---------- project illustrations ----------
def ladder():
    return '''<svg viewBox="0 0 640 440" aria-hidden="true"><path d="M40 30v380M600 30v380"/>
<path class="w flow" d="M40 110h120M200 110h110M350 110h110M540 110h60"/><path d="M160 80v60M200 80v60M310 80v60M350 80v60"/><circle cx="500" cy="110" r="38"/>
<path d="M40 230h120M200 230h260M540 230h60M160 200v60M200 200v60"/><path class="contact" d="M150 262l60-64"/><g class="live"><path class="w flow" d="M40 230h420M540 230h60"/><circle class="f" cx="500" cy="230" r="24"/></g><circle cx="500" cy="230" r="38"/>
<path d="M90 230v110h70M200 340h60v-110M160 310v60M200 310v60"/><path class="w flow" d="M90 230v110h70M200 340h60v-110"/></svg>'''
def radar():
    pins = ''.join(f'<rect class="f" x="{250+i*46}" y="{y}" width="18" height="{h}"/>' for i in range(8) for y, h in ((70, 62), (308, 62)))
    w = 'M-120 220' + 'q15 -58 30 0t30 0' * 14
    return f'''<svg viewBox="0 0 640 440" aria-hidden="true"><defs><clipPath id="wv"><path d="M30 150h580v140H30z"/></clipPath></defs>
<path d="M210 60h400M210 380h400"/>{pins}<path class="thin" d="M30 260h180M30 180h180" stroke-dasharray="3 12"/><g clip-path="url(#wv)"><path class="o wave" style="stroke-width:7" d="{w}"/></g></svg>'''
def pipeline():
    import random; r = random.Random(7); out = ''
    cols = [('f', 26), ('of', 26), ('f', 26), ('f', 26)]
    for row in range(5):
        y = 70 + row * 70
        raw = ''.join(f'<rect class="{"of" if (k*7+row*3)%5==0 else "f"}" x="{k*24+r.randint(-4,4)}" y="{y-r.randint(6,24)}" width="7" height="{r.randint(14,46)}"/>' for k in range(10))
        # one pattern repeated, so the loop has no seam
        out += '<g clip-path="url(#in)"><g class="seq">' + ''.join(f'<g transform="translate({x} 0)">{raw}</g>' for x in (-240, 0, 240)) + '</g></g>'
        tidy = ''.join(f'<rect class="{"of" if (k+row)%5==0 else "f"}" x="{k*24}" y="{y-16}" width="14" height="32"/>' for k in range(10))
        out += '<g clip-path="url(#ut)"><g class="seq">' + ''.join(f'<g transform="translate({x} 0)">{tidy}</g>' for x in (100, 340, 580)) + '</g></g>'
    return f'''<svg viewBox="0 0 640 440" aria-hidden="true"><defs><clipPath id="in"><path d="M20 0h260v440H20z"/></clipPath><clipPath id="ut"><path d="M360 0h260v440H360z"/></clipPath></defs>{out}<path d="M280 30v380l80-90V120z" fill="var(--ink)"/></svg>'''
def sewing():
    st = 'M-120 300' + 'h34m22 0' * 16
    return f'''<svg viewBox="0 0 640 440" aria-hidden="true"><defs><clipPath id="cl"><path d="M20 280h600v40H20z"/></clipPath></defs><path d="M20 340h600"/><path class="thin" d="M20 270h600M20 330h600"/><g clip-path="url(#cl)"><g class="cloth"><path class="o" style="stroke-width:8" d="{st}"/></g></g>
<path d="M250 210v55M390 210v55M250 262h50M340 262h50"/><g class="needle"><path d="M320 60v170" style="stroke-width:12"/><path d="M320 230v36"/><circle class="of" cx="320" cy="92" r="13"/></g><path d="M230 60v150h180V60" />
<path class="thin" d="M320 60C320 10 470 0 520 60S560 190 480 170"/></svg>'''
ART = dict(ladder=(ladder, 'orange'), radar=(radar, 'ink'), pipe=(pipeline, 'white'), sew=(sewing, 'steel'))

# ---------- content ----------
P = [
 dict(y='2026', art='sew', h=('Automation som avlastar textilarbetaren', 'Automation that supports the garment worker'), org=('Examensarbete, Högskolan Väst', 'Degree project, University West'),
  d=('Hur kan enkla, billiga automationslösningar avlasta textilarbetare i Bangladesh i stället för att ersätta dem? Arbetet undersöker hur sådana lösningar utformas, införs och utvärderas. Handledare: professor Anders Appelgren.',
     'How can simple, low-cost automation support garment workers in Bangladesh? The work looks at how such solutions are designed, introduced and evaluated. Supervisor: Professor Anders Appelgren.'),
  s=('Enkla, billiga lösningar för textilindustrin i Bangladesh, utformade kring människan.', 'Simple, low-cost automation that supports garment workers in Bangladesh.'),
  k=('Robotsimulering, automationssystem, mekatronik', 'Robot simulation, automation systems, mechatronics')),
 dict(y='2025', art='ladder', h=('Styrsystem med WAGO PLC', 'Control system on WAGO PLC'), org='Academic Work AB',
  d=('Automationslösning programmerad i Codesys, från elschema i ElCad till driftsättning hos kund. SCADA i AVEVA och inbyggda C#-applikationer ovanpå styrsystemet.',
     'Automation programmed in Codesys, from electrical schematics in ElCad to commissioning at the customer’s site. SCADA in AVEVA and embedded C# applications on top of the control system.'),
  s=('Från elschema till driftsättning hos kund, med SCADA i AVEVA och egna C#-applikationer.', 'From electrical schematics to on-site commissioning, with SCADA in AVEVA and custom C# applications.'),
  k='WAGO, Codesys, AVEVA, C#, ElCad'),
 dict(y='2025', h=('HMI-paneler i webbläsaren', 'HMI panels in the browser'), org='Academic Work AB', d=('Webbaserade paneler som visar processdata i realtid. Operatören kan övervaka och styra processen från olika enheter.', 'Web-based panels showing process data in real time. Operators can monitor and control the process from different devices.'), k=('HMI, SCADA, webbutveckling', 'HMI, SCADA, web development')),
 dict(y='2025', h=('CI/CD för automationsprojekt', 'CI/CD for automation projects'), org='Academic Work AB', d=('Automatiserad build, test och driftsättning med Docker. Tiden för driftsättning minskade med över 50 %.', 'Automated build, test and deployment with Docker. Deployment time dropped by more than 50%.'), k='CI/CD, Docker, Git'),
 dict(y='2025', h=('Internt hanteringssystem', 'Internal management system'), org='Academic Work AB', d=('Backend och frontend i C#/.NET med Blazor och SQL, kopplat till befintliga system via API.', 'Backend and frontend in C#/.NET with Blazor and SQL, connected to existing systems through APIs.'), k='C#, .NET, Blazor, SQL'),
 dict(y='2024–2025', h=('Robotsimulering för produktion', 'Robot simulation for production'), org=('Högskolan Väst', 'University West'), d=('Modellering och simulering av industrirobotar: programmering, banplanering och systemintegration.', 'Modelling and simulation of industrial robots: programming, path planning and system integration.'), k=('Robotsimulering, banplanering', 'Robot simulation, path planning')),
 dict(y='2023–2024', h=('Automatiserad systemadministration', 'Automated system administration'), org='Toyota Material Handling', d=('Återanvändbara PowerShell-moduler för licenser, användare i Active Directory och systemövervakning.', 'Reusable PowerShell modules for licences, Active Directory users and system monitoring.'), k='PowerShell, Active Directory, Microsoft 365'),
 dict(y='2023', art='radar', h=('Vågledare för bilradar vid 77 GHz', 'Waveguide for 77 GHz car radar'), org=('Examensarbete, Chalmers och Gapwaves AB', 'Master’s thesis, Chalmers and Gapwaves AB'),
  d=('Övergång från mikrostrip till gapvågledare, konstruerad, simulerad och optimerad i CST Studio Suite. Handledare: professor Jian Yang.', 'A transition from microstrip to gap waveguide, designed, simulated and optimised in CST Studio Suite. Supervisor: Professor Jian Yang.'),
  s=('Övergång från mikrostrip till gapvågledare, simulerad i CST Studio Suite.', 'A transition from microstrip to gap waveguide, simulated in CST Studio Suite.'),
  k=('RF-design, EM-simulering, CST Studio Suite', 'RF design, EM simulation, CST Studio Suite')),
 dict(y='2022–2023', art='pipe', h=('Bioinformatisk pipeline', 'Bioinformatics pipeline'), org=('Chalmers tekniska högskola', 'Chalmers University of Technology'),
  d=('Plattform för att bearbeta och analysera stora dataset, byggd tillsammans med forskare. Backend i C# och Blazor, gränssnitt i JavaScript och PHP, automatiserad driftsättning på AWS.', 'A platform for processing and analysing large datasets, built together with researchers. Backend in C# and Blazor, interfaces in JavaScript and PHP, automated deployment on AWS.'),
  s=('Bearbetar och analyserar stora dataset. Byggd med forskare, driftsatt på AWS.', 'Processes and analyses large datasets. Built with researchers, deployed on AWS.'), k='C#, Blazor, JavaScript, AWS'),
 dict(y='2016–2020', h=('IT-infrastruktur och molnflytt', 'IT infrastructure and cloud migration'), org=('Eget konsultarbete', 'Freelance consulting'), d=('Flytt av lokala system till Azure och AWS, med nätverk, säkerhet och egna automatiseringar i Python och JavaScript.', 'Moving local systems to Azure and AWS, with networking, security and custom automation in Python and JavaScript.'), k='Azure, AWS, Python, JavaScript'),
]
JOBS = [  # start, end as decimal years for the timing diagram
 (2016+1/12, 2020+2/12, ('Egen IT-konsult', 'Freelance IT consultant'), ('feb 2016 – feb 2020', 'Feb 2016 – Feb 2020')),
 (2021, 2024, ('Chalmers, masterstudier', 'Chalmers, master’s studies'), '2021–2023'),
 (2022, 2023, ('Lexicon, C#.NET', 'Lexicon, C#.NET'), '2022'),
 (2022.5, 2024, ('Chalmers, fullstackutvecklare', 'Chalmers, full-stack developer'), ('jul 2022 – dec 2023', 'Jul 2022 – Dec 2023')),
 (2023, 2023+5/12, ('Gapwaves, examensarbete', 'Gapwaves, thesis'), ('jan – maj 2023', 'Jan – May 2023')),
 (2023+2/12, 2024+9/12, ('Toyota Material Handling', 'Toyota Material Handling'), ('mar 2023 – sep 2024', 'Mar 2023 – Sep 2024')),
 (2024, 2027, ('Högskolan Väst, robotik', 'University West, robotics'), '2024–2026'),
 (2025, 2025+5/12, ('Academic Work, automation', 'Academic Work, automation'), ('jan – maj 2025', 'Jan – May 2025')),
 (2025+4/12, 2027, ('OneNetwork Tech, IT och automation', 'OneNetwork Tech, IT and automation'), ('maj 2025 – dec 2026', 'May 2025 – Dec 2026')),
]
ROLES = [
 (('maj 2025 – dec 2026', 'May 2025 – Dec 2026'), ('IT- och automationsspecialist', 'IT and automation specialist'), ('OneNetwork Tech, Göteborg', 'OneNetwork Tech, Gothenburg'),
  [('Utvecklade och hanterade Windows Server- och Linux-plattformar i komplexa kundmiljöer', 'Developed and managed Windows Server and Linux platforms in complex customer environments'), ('Automatiserade drift, driftsättning och livscykelhantering med PowerShell, Python och Bash', 'Automated operations, deployment and lifecycle management with PowerShell, Python and Bash'), ('Implementerade infrastruktur som kod (IaC) med Terraform och versionshantering i Git', 'Implemented infrastructure as code (IaC) with Terraform and version control in Git'), ('Byggde självbetjäningslösningar och återanvändbara tekniska komponenter för interna team', 'Built self-service solutions and reusable technical components for internal teams'), ('Säkrade stabil, skalbar och säker drift i hybrid- och molnmiljöer, med kapacitetsplanering, modernisering och säkerhetsförbättringar', 'Ensured stable, scalable and secure operation in hybrid and cloud environments, with capacity planning, modernisation and security improvements'), ('Installerade, konfigurerade och administrerade backuplösningar', 'Installed, configured and administered backup solutions'), ('Ledde nya kundprojekt från första koncept till leverans, som primär kundkontakt', 'Led new customer projects from first concept to delivery, as the primary customer contact'), ('Definierade krav, utvecklade lösningar och tog fram utvecklingsplaner direkt med kunderna', 'Defined requirements, developed solutions and drew up development plans directly with customers'), ('Hanterade utveckling och driftsättning av nya applikationer, med fokus på tidiga och lyckade lanseringar', 'Managed development and deployment of new applications, with a focus on early and successful launches'), ('Dokumenterade tekniska val, processer och plattformsarkitektur', 'Documented technical decisions, processes and platform architecture')]),
 (('jan – maj 2025', 'Jan – May 2025'), ('Automationsingenjör och mjukvaruutvecklare', 'Automation engineer and software developer'), ('Academic Work AB, Göteborg. Konsult.', 'Academic Work AB, Gothenburg. Consultant.'),
  [('Programmerade WAGO PLC i Codesys för industriella tillämpningar', 'Programmed WAGO PLCs in Codesys for industrial applications'), ('Designade och integrerade SCADA i AVEVA', 'Designed and integrated SCADA in AVEVA'), ('Utvecklade inbyggda C#-applikationer och webbaserade HMI-paneler', 'Developed embedded C# applications and web-based HMI panels'), ('Tog fram elscheman och teknisk dokumentation', 'Produced electrical schematics and technical documentation'), ('Installerade, testade och driftsatte på plats hos kund', 'Installed, tested and commissioned on site')]),
 (('mar 2023 – sep 2024', 'Mar 2023 – Sep 2024'), ('Supportingenjör', 'Support engineer'), ('Toyota Material Handling, Göteborg. Konsult via Tech Talent.', 'Toyota Material Handling, Gothenburg. Consultant via Tech Talent.'),
  [('Automatiserade supportflöden och administration i PowerShell', 'Automated support workflows and administration in PowerShell'), ('Administrerade Windows Server, nätverk, Microsoft 365 och Entra', 'Administered Windows Server, networks, Microsoft 365 and Entra'), ('Införde Docker, VM och WSL i utvecklingsmiljöer', 'Introduced Docker, VMs and WSL in development environments'), ('Skötte licenser, hårdvara och leverantörskontakter', 'Managed licences, hardware and vendor contacts')]),
 (('jul 2022 – dec 2023', 'Jul 2022 – Dec 2023'), ('Fullstackutvecklare', 'Full-stack developer'), ('Chalmers tekniska högskola, Göteborg', 'Chalmers University of Technology, Gothenburg'),
  [('Utvecklade en bioinformatisk pipeline för stora dataset', 'Developed a bioinformatics pipeline for large datasets'), ('Byggde backend i C# och Blazor, gränssnitt i JavaScript och PHP', 'Built the backend in C# and Blazor, interfaces in JavaScript and PHP'), ('Driftsatte på AWS med automatiserad deployment', 'Deployed on AWS with automated deployment')]),
 (('jan – maj 2023', 'Jan – May 2023'), ('Examensarbete, RF och sensorsystem', 'Master’s thesis, RF and sensor systems'), ('Gapwaves AB, Göteborg', 'Gapwaves AB, Gothenburg'),
  [('Designade och simulerade en vågledarövergång för 77 GHz bilradar', 'Designed and simulated a waveguide transition for 77 GHz car radar'), ('Optimerade komponenter i CST Studio Suite', 'Optimised components in CST Studio Suite')]),
 (('feb 2016 – feb 2020', 'Feb 2016 – Feb 2020'), ('IT- och nätverkskonsult', 'IT and network consultant'), ('Eget konsultarbete, Göteborg', 'Freelance, Gothenburg'),
  [('Levererade IT-infrastruktur med fokus på moln och säkerhet', 'Delivered IT infrastructure focused on cloud and security'), ('Flyttade system till Azure och AWS', 'Moved systems to Azure and AWS'), ('Gav teknisk rådgivning till små och medelstora företag', 'Advised small and medium-sized businesses')]),
]
EDU = [
 ('2024–2026', ('Magisterprogram i robotik och automation', 'Master’s programme in robotics and automation'), ('Högskolan Väst, Trollhättan', 'University West, Trollhättan'), ('Industrirobotar, robotsimulering, automationssystem, mekatronik och robotkörkort.', 'Industrial robots, robot simulation, automation systems, mechatronics and robot licence.')),
 ('2024–2025', ('Inbyggda system', 'Embedded systems'), ('Teknisk högskola', 'Technical university'), ('ARM Cortex-M, RTOS, kommunikationsprotokoll och integration av hårdvara och mjukvara.', 'ARM Cortex-M, RTOS, communication protocols, and hardware and software integration.')),
 ('2021–2023', ('Masterstudier i kommunikationsteknik', 'Master’s studies in communication engineering'), ('Chalmers, Göteborg. Ett år genomfört.', 'Chalmers, Gothenburg. One year completed.'), ('Antennteknik, radarsystem, millimetervågor och trådlösa nät.', 'Antenna technology, radar systems, millimetre waves and wireless networks.')),
 ('2022', ('Fullstackutvecklare, C#.NET', 'Full-stack developer, C#.NET'), ('Lexicon, Göteborg', 'Lexicon, Gothenburg'), 'C#, ASP.NET Core, Blazor, React, SQL Server, Azure.'),
 ('2006–2010', ('Kandidatexamen i el och elektronik', 'Bachelor’s degree in electrical and electronic engineering'), 'International University CTG', ('Elkraft, reglerteknik, digital elektronik, mikroprocessorer och telekommunikation.', 'Electrical power, control engineering, digital electronics, microprocessors and telecommunications.')),
]
SK = [
 (('Automation', 'Automation'), ('Siemens TIA Portal, WAGO, Codesys, SCADA och HMI i AVEVA', 'Siemens TIA Portal, WAGO, Codesys, SCADA and HMI in AVEVA')),
 (('Robotik', 'Robotics'), ('Industrirobotar, robotprogrammering, robotsimulering, mekatronik', 'Industrial robots, robot programming, robot simulation, mechatronics')),
 (('Mjukvara', 'Software'), ('C#, .NET, Blazor, Python, JavaScript, PHP, SQL, PowerShell, API-utveckling', 'C#, .NET, Blazor, Python, JavaScript, PHP, SQL, PowerShell, API development')),
 (('Moln och drift', 'Cloud and operations'), ('Azure, AWS, Docker, Terraform, Git, CI/CD, Windows Server, virtualisering, backup', 'Azure, AWS, Docker, Terraform, Git, CI/CD, Windows Server, virtualisation, backup')),
 (('Cybersäkerhet', 'Cybersecurity'), ('Brandväggar, NIS2, ISO 27001, säkerhet i nätverk och moln, konton och behörigheter i Microsoft Entra', 'Firewalls, NIS2, ISO 27001, network and cloud security, accounts and access in Microsoft Entra')),
 (('El och elektronik', 'Electrical and electronics'), ('Elkonstruktion, ElCad, MATLAB, Simulink, kretsteori, kraftelektronik', 'Electrical design, ElCad, MATLAB, Simulink, circuit theory, power electronics')),
 (('RF och sensorer', 'RF and sensors'), ('CST Studio Suite, antenndesign, mikrovågsteknik, EM-simulering', 'CST Studio Suite, antenna design, microwave engineering, EM simulation')),
 (('Språk', 'Languages'), ('Svenska och engelska flytande. Bengali är modersmål.', 'Fluent Swedish and English. Bengali is my native language.')),
]
NAV = [('robot', 'robot', ('Robotlabb', 'Robot lab')), ('projekt', 'projects', ('Projekt', 'Projects')), ('erfarenhet', 'experience', ('Erfarenhet', 'Experience')), ('kontakt', 'contact', ('Kontakt', 'Contact'))]
def url(sv, en, lang=None): return ('/' + sv) if (L if lang is None else lang) == 0 else '/en/' + en

def art(k): return f'<div class="art" aria-hidden="true">{ART[k][0]()}</div>'
def td(foot=''):
    rows = ''
    for a, b, n, p in JOBS:
        x, y = (a - 2016) / 11 * 1000, (b - 2016) / 11 * 1000
        end = f'V36H1000' if y < 1000 else ''
        rows += f'<li class="td-row" data-a="{a:.3f}" data-b="{b:.3f}"><div><strong>{e(n)}</strong><span>{e(p)}</span></div><svg class="sigs" viewBox="0 0 1000 40" preserveAspectRatio="none" aria-hidden="true"><path class="hi" d="M{x:.1f} 36V5H{y:.1f}V36Z"/><path d="M0 36H{x:.1f}V5H{y:.1f}{end}"/></svg></li>'
    yrs = ''.join(f'<span>{y}</span>' for y in range(2016, 2027))
    m = t(('jan,feb,mar,apr,maj,jun,jul,aug,sep,okt,nov,dec', 'Jan,Feb,Mar,Apr,May,Jun,Jul,Aug,Sep,Oct,Nov,Dec'))
    return f'<div class="td" data-months="{m}"><div class="td-axis" aria-hidden="true"><span></span><div class="years">{yrs}</div></div><div class="td-body"><ol>{rows}</ol><div class="scan" aria-hidden="true"><i></i><b></b></div></div></div>{foot}'

# Names on the robot's blocks, bottom to top. Colours are in js/robot.js; new names need new pictures in images/robot-*.webp.
BLOCKS = ['PLC', ('Robotik', 'Robotics'), 'SCADA', 'Linux', ('Cybersäkerhet', 'Cybersecurity'), ('Moln', 'Cloud')]
ROBOT = lambda: f'''<div class="stage" data-blocks="{html.escape(json.dumps([t(b) for b in BLOCKS], ensure_ascii=False))}"><button class="pause" type="button" hidden data-pause="{e(('Pausa robotarmen', 'Pause the robot arm'))}" data-play="{e(('Starta robotarmen', 'Start the robot arm'))}" aria-label="{e(('Pausa robotarmen', 'Pause the robot arm'))}"><svg viewBox="0 0 18 18" fill="currentColor" aria-hidden="true"><path class="pa" d="M3 2h4v14H3zM11 2h4v14h-4z"/><path class="pl" d="M4 1.5v15L16 9z"/></svg></button>
<img src="/images/robot-{t(('sv','en'))}.webp" width="1600" height="1320" alt="{e(('En robotarm staplar sex block: PLC, robotik, SCADA, Linux, cybersäkerhet och moln', 'A robot arm stacks six blocks: PLC, robotics, SCADA, Linux, cybersecurity and cloud'))}"></div>'''

# The address never appears in the page source: js/site.js decodes it when a person clicks.
# To change it:  ''.join(f'{ord(c) ^ 42:02x}' for c in reversed('name@example.com')), here and in site/api/contact.php
MAILX = '47454904414545465e5f456a494559044b53424b5304444b47464b59'
def mail(): return f'''<span class="mail" aria-live="polite"><button type="button" class="go" data-m="{MAILX}">{e(('Visa e-postadress', 'Show email address'))}</button></span>'''
def cta(): return f'''<section class="cta sec on-orange"><div class="wrap"><h2>{e(('Har ni en maskin som borde prata med molnet?', 'Got a machine that should be talking to the cloud?'))}</h2><div class="acts"><a class="btn" href="{url('kontakt','contact')}">{e(('Kontakta mig', 'Contact me'))}</a>{mail()}</div></div></section>'''

# Troubleshooting demo. Each line: kind (c = command, o = output), text, step it belongs to.
FIX_STEPS = [(('Symptom', 'Symptom'), ('Molnet får ingen data', 'No data reaches the cloud')), (('Orsak', 'Cause'), ('Disken på servern är full', 'The server disk is full')),
             (('Åtgärd', 'Fix'), ('Rensa gamla loggar, starta om tjänsten', 'Clear old logs, restart the service')), (('Kontroll', 'Check'), ('Tjänsten är igång och data flödar', 'The service is up and data flows'))]
FIX_LOG = [('c', 'systemctl is-active datalogger', 0), ('o', 'failed', 0), ('c', 'journalctl -u datalogger -g error -o cat', 1), ('o', 'write error: No space left on device', 1),
           ('c', 'df -h /var', 1), ('o', '/dev/sda2  40G  40G  0  100%  /var', 1), ('c', 'sudo journalctl --vacuum-size=500M', 2), ('o', 'Vacuuming done, freed 3.5G of archived journals', 2),
           ('c', 'sudo systemctl restart datalogger', 2), ('c', 'systemctl is-active datalogger', 3), ('o', 'active', 3)]
def fix():
    nodes = [('Sensor', 'Sensor'), ('PLC', 'PLC'), ('Linux', 'Linux'), ('Moln', 'Cloud')]
    chain = '<i class="lnk"></i>'.join(f'<b class="nd">{e(n)}</b>' for n in nodes)
    steps = ''.join(f'<li><strong>{e(a)}</strong><span>{e(b)}</span></li>' for a, b in FIX_STEPS)
    log = ''.join(f'<span class="ln {k}" data-s="{s}">{html.escape(x)}</span>' for k, x, s in FIX_LOG)
    return f'''<div class="fix" data-pause="{e(('Pausa', 'Pause'))}" data-play="{e(('Fortsätt', 'Continue'))}" data-again="{e(('Kör igen', 'Run again'))}"><div class="chain" aria-hidden="true">{chain}</div>
<ol class="steps">{steps}</ol><div class="term"><div class="log" aria-hidden="true">{log}</div><button type="button" class="again" hidden></button></div></div>'''

def home():
    caps = [(('Styra', 'Control'), ('<b>PLC och robotik.</b> Styrsystem i Siemens TIA Portal, WAGO och Codesys, från elschema till driftsättning på plats.', '<b>PLC and robotics.</b> Control systems in Siemens TIA Portal, WAGO and Codesys, from schematics to on-site commissioning.')),
            (('Övervaka', 'Monitor'), ('<b>SCADA och HMI.</b> Processdata i AVEVA och i webbläsaren, så att operatören ser vad som händer medan det händer.', '<b>SCADA and HMI.</b> Process data in AVEVA and in the browser, so operators see what is happening as it happens.')),
            (('Koppla', 'Connect'), ('<b>Moln och mjukvara.</b> C#, .NET, Python och API:er som för data från fabriksgolvet till Azure eller AWS.', '<b>Cloud and software.</b> C#, .NET, Python and APIs that carry data from the factory floor to Azure or AWS.'))]
    panels = ''.join(f'<article class="panel p-{ART[p["art"]][1]}">{art(p["art"])}<div class="txt"><h3>{e(p["h"])}</h3><p class="lead">{e(p["s"])}</p><p>{e(p["org"])}, {p["y"]}</p></div></article>' for p in (P[1], P[7], P[8], P[0]))
    return f'''<section class="hero"><div class="wrap"><div class="hero-t"><h1>{e(('Jag får maskiner och moln att arbeta ihop.', 'I make machines and cloud work together.'))}</h1>
<p class="lead">{e(('Salman Yahya, automations- och molnsystemarkitekt i Göteborg. Jag bygger hela vägen från PLC, SCADA och robotik till Linux, cybersäkerhet och moln.', 'Salman Yahya, automation and cloud systems architect in Gothenburg. I build the whole way from PLC, SCADA and robotics to Linux, cybersecurity and cloud.'))}</p>
<div class="acts"><a class="btn" href="{url('kontakt','contact')}">{e(('Kontakta mig', 'Contact me'))}</a><a class="go" href="{url('projekt','projects')}">{e(('Se projekten', 'See the projects'))}</a><a class="go" href="{url('robot','robot')}">{e(('Kör roboten själv', 'Drive the robot yourself'))}</a></div></div>{ROBOT()}</div></section>
<section class="sec"><div class="wrap"><h2 class="cap-h">{e(('Från sensorn på golvet till tjänsten i molnet', 'From the sensor on the floor to the service in the cloud'))}</h2><div class="caps">{''.join(f'<div class="cap"><h3 class="verb">{e(v)}</h3><p class="lead">{t(d)}</p></div>' for v, d in caps)}</div></div></section>
<section class="dark sec"><div class="wrap"><div class="cap bare"><h3 class="verb">{e(('Felsöka', 'Debug'))}</h3><p class="lead">{t(('<b>Linux och felsökning.</b> Jag läser loggarna, ringar in felet och kontrollerar att allt fungerar igen. Så här kan det se ut.', '<b>Linux and troubleshooting.</b> I read the logs, narrow down the fault and check that everything works again. Here is an example.'))}</p></div>{fix()}</div></section>
<div style="height:var(--sec)"></div>
<section><div class="wrap work-h"><h2>{e(('Utvalda projekt', 'Selected projects'))}</h2><a class="go" href="{url('projekt','projects')}">{e(('Alla projekt', 'All projects'))}</a></div>{panels}</section>
<section class="dark sec" style="position:relative"><div class="wrap"><h2>{e(('Tio år på en tidslinje', 'Ten years on one timeline'))}</h2><p class="lead muted" style="margin-top:1.4rem">{e(('Ritad som ett tidsdiagram för en PLC. Hög signal betyder att något pågår, och ofta är flera höga samtidigt.', 'Drawn like a PLC timing diagram. A high signal means something is running, and often several are high at once.'))}</p>{td(f'<p class="td-foot"><a class="go" href="{url("erfarenhet","experience")}">{e(("Roller, utbildning och kompetenser", "Roles, education and skills"))}</a></p>')}</div></section>
<section class="sec"><div class="wrap about"><img class="rv" src="/images/salman-yahya.webp" width="900" height="931" loading="lazy" alt="Salman Yahya"><div><h2>{e(('En ingenjör för båda världarna', 'One engineer for both worlds'))}</h2>
<p class="lead">{e(('Styrsystem och IT byggs ofta av olika team som sällan pratar med varandra. Jag har arbetat på båda sidor.', 'Control systems and IT are often built by different teams that rarely talk to each other. I have worked on both sides.'))}</p>
<p>{e(('Grunden är el och elektronik. Därifrån har jag gått via nätverk, radar och fullstackutveckling till robotik och automation. Därför kan jag följa ett system från elschema och styrkod till test, dokumentation och drift.', 'My foundation is electrical engineering. From there I moved through networks, radar and full-stack development to robotics and automation. That lets me follow a system from schematics and control code to testing, documentation and operation.'))}</p></div></div></section>{cta()}'''

def projects():
    r = ''
    for p in P:
        a = f'<div class="art p-{ART[p["art"]][1]}" aria-hidden="true">{ART[p["art"]][0]()}</div>' if 'art' in p else ''
        r += f'<article class="row"><p class="yr">{p["y"]}</p><div><h2>{e(p["h"])}</h2><p class="org">{e(p["org"])}</p></div><div>{a}<p>{e(p["d"])}</p><p class="tech">{e(p["k"])}</p></div></article>'
    return f'''<div class="wrap"><header class="phead"><h1>{e(('Projekt från fabriksgolv, labb och moln', 'Projects from factory floor, lab and cloud'))}</h1></header>{r}</div><div style="height:var(--sec)"></div>{cta()}'''

def experience():
    roles = ''.join(f'<article class="row"><p class="yr">{e(y)}</p><div><h3>{e(n)}</h3><p class="org">{e(o)}</p></div>{'<ul class="ticks">' + "".join(f"<li>{e(b)}</li>" for b in bs) + "</ul>" if bs else ""}</article>' for y, n, o, bs in ROLES)
    edu = ''.join(f'<article class="row"><p class="yr">{y}</p><div><h3>{e(n)}</h3><p class="org">{e(o)}</p></div><p>{e(d)}</p></article>' for y, n, o, d in EDU)
    sk = ''.join(f'<div><h3>{e(n)}</h3><p>{e(d)}</p></div>' for n, d in SK)
    return f'''<div class="dark"><div class="wrap"><header class="phead" style="padding-bottom:0"><h1>{e(('Erfarenhet från båda sidor', 'Experience from both sides'))}</h1><p class="lead muted">{e(('El, nätverk, radar, mjukvara och automation, ofta parallellt.', 'Electrical, networks, radar, software and automation, often in parallel.'))}</p></header>{td()}<div style="height:calc(var(--sec) + 1rem)"></div></div></div>
<section class="sec"><div class="wrap"><h2 class="sub">{e(('Roller', 'Roles'))}</h2>{roles}</div></section>
<section class="wrap" id="{t(('utbildning','education'))}"><h2 class="sub">{e(('Utbildning', 'Education'))}</h2>{edu}</section>
<section class="sec" id="{t(('kompetenser','skills'))}"><div class="wrap"><h2 class="sub">{e(('Kompetenser', 'Skills'))}</h2><div class="skills">{sk}</div></div></section>
<section class="dark sec" id="linux"><div class="wrap"><h2>{e(('Linux och felsökning', 'Linux and troubleshooting'))}</h2><p class="lead muted" style="margin-top:1.4rem">{e(('Ubuntu, Bash-skript, Nginx, loggar och tjänster, nätverk, Docker och WSL. Jag börjar med symptomet, letar upp orsaken och kontrollerar resultatet.', 'Ubuntu, Bash scripts, Nginx, logs and services, networks, Docker and WSL. I start with the symptom, find the cause and check the result.'))}</p>{fix()}</div></section>{cta()}'''

def contact():
    d = dict(sending=('Skickar…', 'Sending…'), ok=('Tack! Ditt meddelande är skickat.', 'Thank you! Your message has been sent.'), fail=('Meddelandet kunde inte skickas. Mejla mig i stället på %.', 'The message could not be sent. Please email me at % instead.'))
    data = ' '.join(f'data-{k}="{e(v)}"' for k, v in d.items())
    def f(i, lab, err, typ='text', ac=''): 
        a = f'id="{i}" name="{i}" required aria-describedby="{i}-e"'
        x = f'<textarea {a}></textarea>' if typ == 'area' else f'<input type="{typ}" {a}{f" autocomplete={ac}" if ac else ""}>'
        return f'<div><label for="{i}">{e(lab)}</label>{x}<p class="err" id="{i}-e">{e(err)}</p></div>'
    return f'''<div class="wrap"><header class="phead"><h1>{e(('Berätta vad ni vill få att fungera', 'Tell me what you want to get working'))}</h1><p class="lead">{e(('Jag är öppen för konsultuppdrag, projektsamarbeten, teknisk rådgivning och roller inom automation och molnarkitektur. Jag svarar oftast inom 24 timmar på vardagar.', 'I am open to consulting, project collaborations, technical advice and roles in automation and cloud architecture. I usually reply within 24 hours on weekdays.'))}</p></header>
<div class="contact"><dl><dt>{e(('E-post', 'Email'))}</dt><dd>{mail()}</dd><dt>{e(('Telefon', 'Phone'))}</dt><dd><a href="tel:{TEL}">{TELH}</a></dd><dt>LinkedIn</dt><dd><a href="{LI}">salman-yahya</a></dd><dt>{e(('Plats', 'Location'))}</dt><dd>{e(('Västra Frölunda, Göteborg', 'Västra Frölunda, Gothenburg'))}</dd></dl>
<form id="contact" novalidate {data}>{f('name', ('Namn', 'Name'), ('Skriv ditt namn.', 'Enter your name.'), ac='name')}{f('email', ('E-post', 'Email'), ('Skriv en giltig e-postadress, till exempel namn@foretag.se.', 'Enter a valid email address, for example name@company.com.'), 'email', 'email')}{f('subject', ('Ämne', 'Subject'), ('Skriv ett ämne.', 'Enter a subject.'))}{f('message', ('Meddelande', 'Message'), ('Skriv ett meddelande.', 'Write a message.'), 'area')}<div><button class="btn" type="submit">{e(('Skicka meddelande', 'Send message'))}</button></div><p class="note" role="status"></p></form></div></div>'''

# Robot lab: example programs. js/rapid.js reads the language, js/play.js moves the robot.
def rt(n, x, y, z): return f'  CONST robtarget {n}:=[[{x},{y},{z}],[0,0,1,0],[0,0,0,0],[9E+09,9E+09,9E+09,9E+09,9E+09,9E+09]];\n'
def examples():
    c = lambda sv, en: '! ' + t((sv, en)) + '\n'
    pick = 'MODULE MainModule\n  ' + c('Positioner i mm: [x, y, z]', 'Positions in mm: [x, y, z]') + rt('pHome', 1400, 0, 900) + rt('pPick', 2000, -400, 200) + rt('pPlace', 1200, 0, 200) + '\n  PROC main()\n    MoveJ pHome, v1000, z50, tVacuum;\n\n    ' + c('Hämta block A', 'Pick up block A') + '''    MoveJ Offs(pPick,0,0,300), v1500, z50, tVacuum;
    MoveL pPick, v500, fine, tVacuum;
    Set doVacuum;
    WaitTime 0.3;
    MoveL Offs(pPick,0,0,300), v1000, z50, tVacuum;

    ''' + c('Lämna det på den orange markeringen', 'Put it on the orange mark') + '''    MoveJ Offs(pPlace,0,0,300), v1500, z50, tVacuum;
    MoveL pPlace, v500, fine, tVacuum;
    Reset doVacuum;
    WaitTime 0.3;
    MoveL Offs(pPlace,0,0,300), v1000, z50, tVacuum;
    MoveJ pHome, v1500, fine, tVacuum;
  ENDPROC
ENDMODULE'''
    tower = 'MODULE MainModule\n' + rt('pHome', 1400, 0, 900) + rt('pPick', 2000, -400, 200) + rt('pPlace', 1200, 0, 200) + '''
  PROC main()
    FOR i FROM 0 TO 2 DO
      TPWrite "Block " \\Num:=i+1;
      ''' + c('Blocken står 400 mm isär och är 200 mm höga', 'The blocks stand 400 mm apart and are 200 mm high') + '''      Grip Offs(pPick,0,i*400,0);
      Release Offs(pPlace,0,0,i*200);
    ENDFOR
    MoveJ pHome, v2000, fine, tVacuum;
  ENDPROC

  PROC Grip(robtarget p)
    MoveJ Offs(p,0,0,500), v2000, z50, tVacuum;
    MoveL p, v800, fine, tVacuum;
    Set doVacuum;
    WaitDI diVacuumOK, 1;
    MoveL Offs(p,0,0,650), v1500, z50, tVacuum;
  ENDPROC

  PROC Release(robtarget p)
    MoveJ Offs(p,0,0,300), v2000, z50, tVacuum;
    MoveL p, v800, fine, tVacuum;
    Reset doVacuum;
    WaitTime 0.2;
    MoveL Offs(p,0,0,300), v1500, z50, tVacuum;
  ENDPROC
ENDMODULE'''
    path = 'MODULE MainModule\n' + rt('p10', 1200, -500, 700) + rt('p20', 1800, -500, 700) + rt('p30', 2000, 0, 700) + rt('p40', 1800, 500, 700) + rt('p50', 1200, 500, 700) + '\n  PROC main()\n    ' + c('MoveJ: robotens egen, snabbaste väg', "MoveJ: the robot's own, quickest way") + '    MoveJ p10, v1000, fine, tVacuum;\n    ' + c('MoveL: rak linje', 'MoveL: straight line') + '    MoveL p20, v600, fine, tVacuum;\n    ' + c('MoveC: båge genom p30 till p40', 'MoveC: arc through p30 to p40') + '    MoveC p30, p40, v600, fine, tVacuum;\n    ' + c('z100 rundar hörnet, fine stannar i punkten', 'z100 rounds the corner, fine stops at the point') + '''    MoveL p50, v600, z100, tVacuum;
    MoveL p10, v600, fine, tVacuum;
  ENDPROC
ENDMODULE'''
    empty = 'MODULE MainModule\n\n  PROC main()\n    ' + c('Skriv här, eller kör roboten för hand', 'Write here, or move the robot by hand') + '  ENDPROC\nENDMODULE'
    return [pick, tower, path, empty]
def lab():
    b = lambda j, sv, en, d: f'<button type="button" class="k{j[0]}{"p" if j[1] == "+" else "m"}" data-j="{j}" aria-label="{e((sv, en))}"><svg viewBox="0 0 20 20" aria-hidden="true"><path d="{d}"/></svg><span>{j[0].upper()}{"+" if j[1] == "+" else "−"}</span></button>'
    UP, DN, LE, RI = 'M10 16V4M5 9l5-5 5 5', 'M10 4v12M5 11l5 5 5-5', 'M16 10H4M9 5l-5 5 5 5', 'M4 10h12M11 5l5 5-5 5'
    opts = ''.join(f'<option value="{i}">{e(o)}</option>' for i, o in enumerate((('Hämta och lämna ett block', 'Pick and place a block'), ('Bygg ett torn med FOR', 'Build a tower with FOR'), ('Linjer och bågar', 'Lines and arcs'), ('Tomt program', 'Empty program'))))
    ref = (('MoveJ', ('Tar robotens snabbaste väg till en punkt.', 'Takes the quickest way for the robot to a point.')), ('MoveL', ('Går i rak linje till en punkt.', 'Moves in a straight line to a point.')), ('MoveC', ('Går i en båge genom en punkt till nästa.', 'Moves in an arc through one point to the next.')), ('Offs(p,x,y,z)', ('En punkt förskjuten i millimeter.', 'A point shifted by millimetres.')),
           ('Set, Reset', ('Slår på och av vakuumet, doVacuum.', 'Turn the vacuum, doVacuum, on and off.')), ('WaitTime, WaitDI', ('Väntar en tid eller på en signal.', 'Wait for a time or for a signal.')), ('v500, z50, fine', ('Fart i mm/s och hur nära punkten roboten ska gå.', 'Speed in mm/s and how close to the point to go.')), ('FOR, WHILE, IF, PROC', ('Slingor, villkor och egna rutiner.', 'Loops, conditions and your own routines.')))
    return f'''<section class="lab-top wrap"><h1>{e(('Kör roboten själv', 'Drive the robot yourself'))}</h1><p class="lead">{e(('Skriv ett program i RAPID, ABB-robotarnas språk, och kör det. Eller dra i gripdonet, så skrivs koden åt dig.', 'Write a program in RAPID, the language of ABB robots, and run it. Or drag the gripper and the code is written for you.'))}</p></section>
<section class="lab wrap" aria-label="{e(('Robotlabb', 'Robot lab'))}"><div class="stage" data-play data-blocks='["A","B","C"]'><p class="none">{e(('Din webbläsare kan inte visa 3D-bilden. Programmet går ändå att köra, och positionen visas i siffror.', 'Your browser cannot show the 3D picture. The program still runs, and the position is shown in numbers.'))}</p><div class="pts" aria-hidden="true"></div><i class="lift" aria-hidden="true"><svg viewBox="0 0 20 20"><path d="M10 2v16M6 6l4-4 4 4M6 14l4 4 4-4"/></svg></i><p class="pos"></p></div>
<div class="hand"><div class="pad" role="group" aria-label="{e(('Kör för hand, i millimeter', 'Move by hand, in millimetres'))}">{b('y-', 'Bakåt i bilden, Y minus', 'Away from you, Y minus', UP)}{b('x+', 'Åt vänster, X plus', 'Left, X plus', LE)}{b('x-', 'Åt höger, X minus', 'Right, X minus', RI)}{b('y+', 'Mot dig, Y plus', 'Towards you, Y plus', DN)}{b('z+', 'Upp, Z plus', 'Up, Z plus', UP)}{b('z-', 'Ner, Z minus', 'Down, Z minus', DN)}</div>
<div class="tools"><button type="button" class="vac" aria-pressed="false">{e(('Vakuum', 'Vacuum'))}</button><button type="button" class="back" disabled>{e(('Ångra steg', 'Undo step'))}</button><p>{e(('Uppgift: stapla A, B och C på den orange markeringen.', 'Task: stack A, B and C on the orange mark.'))}</p></div></div>
<div class="prog"><div class="bar"><label class="sr" for="pick">{e(('Exempelprogram', 'Example program'))}</label><select id="pick" class="pick" autocomplete="off">{opts}</select><label class="spd"><span>{e(('Fart', 'Speed'))}</span><input class="speed" type="range" min="25" max="200" step="25" value="100" autocomplete="off"><output>100 %</output></label></div>
<div class="ed"><div class="nums" aria-hidden="true"></div><div class="code"><pre aria-hidden="true"><code></code></pre><textarea aria-label="{e(('RAPID-kod', 'RAPID code'))}" spellcheck="false" autocapitalize="off" autocomplete="off" autocorrect="off" wrap="off"></textarea></div></div>
<div class="say" role="log" aria-label="{e(('Meddelanden från roboten', 'Messages from the robot'))}" tabindex="0"></div>
<div class="bar"><button type="button" class="run" data-go="{e(('Kör', 'Run'))}" data-stop="{e(('Pausa', 'Pause'))}" data-on="{e(('Fortsätt', 'Continue'))}">{e(('Kör', 'Run'))}</button><button type="button" class="step">{e(('Stega', 'Step'))}</button><button type="button" class="zero">{e(('Återställ', 'Reset'))}</button></div></div>
<script type="application/json" class="examples">{json.dumps(examples(), ensure_ascii=False).replace('<', chr(92) + 'u003c')}</script><noscript><p>{e(('Robotlabbet behöver JavaScript.', 'The robot lab needs JavaScript.'))}</p></noscript></section>
<section class="sec wrap"><h2 class="sub">{e(('Det här förstår roboten', 'What the robot understands'))}</h2><dl class="ref">{''.join(f'<div><dt>{e(a)}</dt><dd>{e(d)}</dd></div>' for a, d in ref)}</dl><p class="muted tm">{e(('Labbet är en förenklad simulator som jag har byggt själv. Den är inte kopplad till ABB, och kod till en riktig robot ska testas i RobotStudio först.', 'The lab is a simplified simulator that I built myself. It is not connected to ABB, and code for a real robot should be tested in RobotStudio first.'))}</p></section>{cta()}'''

PAGES = [
 ('robot', 'robot', '', lab, ('Robotlabb: programmera en robotarm i RAPID | Salman Yahya', 'Robot lab: program a robot arm in RAPID | Salman Yahya'), ('Skriv RAPID-kod och kör en robotarm i 3D direkt i webbläsaren, eller styr den för hand och se koden skrivas.', 'Write RAPID code and run a robot arm in 3D in your browser, or move it by hand and watch the code being written.')),
 ('', '', 'index', home, ('Salman Yahya | Automation och molnsystem i Göteborg', 'Salman Yahya | Automation and cloud systems in Gothenburg'), ('Automations- och molnsystemarkitekt i Göteborg. PLC, SCADA och robotik som arbetar ihop med Linux, cybersäkerhet och moln.', 'Automation and cloud systems architect in Gothenburg. PLC, SCADA and robotics working together with Linux, cybersecurity and cloud.')),
 ('projekt', 'projects', None, projects, ('Projekt | Salman Yahya', 'Projects | Salman Yahya'), ('Projekt inom PLC, SCADA, radar, robotik och fullstackutveckling.', 'Projects in PLC, SCADA, radar, robotics and full-stack development.')),
 ('erfarenhet', 'experience', None, experience, ('Erfarenhet, utbildning och kompetenser | Salman Yahya', 'Experience, education and skills | Salman Yahya'), ('Roller, utbildning och kompetenser inom automation, mjukvara och RF.', 'Roles, education and skills in automation, software and RF.')),
 ('kontakt', 'contact', None, contact, ('Kontakt | Salman Yahya', 'Contact | Salman Yahya'), ('Kontakta Salman Yahya om konsultuppdrag inom automation och moln.', 'Contact Salman Yahya about consulting in automation and cloud.')),
]
def page(sv, en, body, title, desc):
    base = 'https://salmanyahya.com'; me = url(sv, en); other = url(sv, en, 1 - L)
    nav = ''.join(f'<a href="{url(a, b)}"{" aria-current=page" if a == sv else ""}>{e(n)}</a>' for a, b, n in NAV)
    ld = f'<script type="application/ld+json">{json.dumps({"@context": "https://schema.org", "@type": "Person", "name": "Salman Yahya", "url": base, "jobTitle": t(desc).split(".")[0], "image": base + "/images/salman-yahya.webp", "sameAs": [LI, GH]}, ensure_ascii=False)}</script>' if not sv else ''
    return f'''<!doctype html>
<html lang="{t(('sv', 'en'))}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(title)}</title><meta name="description" content="{e(desc)}">
<link rel="canonical" href="{base}{me}"><link rel="alternate" hreflang="sv" href="{base}{url(sv, en, 0)}"><link rel="alternate" hreflang="en" href="{base}{url(sv, en, 1)}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{base}{me}"><meta property="og:type" content="website"><meta property="og:image" content="{base}/images/share.png"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#e4e9eb"><link rel="icon" href="/images/mark.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/images/icon-180.png">
<script>document.documentElement.classList.add('js')</script>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..700&amp;display=swap">
<link rel="stylesheet" href="/css/site.css?v=5"><script src="/js/site.js?v=5" defer></script>{'<script src="/js/robot.js?v=1" defer></script>' if 'class="stage"' in body else ''}{'<script src="/js/rapid.js?v=1" defer></script><script src="/js/play.js?v=1" defer></script>' if 'data-play' in body else ''}{ld}</head>
<body><a class="skip" href="#main">{e(('Hoppa till innehållet', 'Skip to content'))}</a>
<header class="top"><div class="wrap"><a class="brand" href="{url('', '')}">{MARK}Salman Yahya</a><button class="burger" type="button" aria-expanded="false" aria-controls="nav" data-open="{e(('Meny', 'Menu'))}" data-close="{e(('Stäng', 'Close'))}">{e(('Meny', 'Menu'))}</button><nav class="nav" id="nav" aria-label="{e(('Huvudmeny', 'Main menu'))}">{nav}<a class="lang" href="{other}" lang="{t(('en', 'sv'))}" hreflang="{t(('en', 'sv'))}">{t(('English', 'Svenska'))}</a></nav></div></header>
<main id="main">{body}</main>
<footer class="foot on-orange"><div class="wrap"><p>© 2026 Salman Yahya, {t(('Göteborg', 'Gothenburg'))}</p><a href="{LI}">LinkedIn</a><a href="{GH}">GitHub</a><a href="{other}" lang="{t(('en', 'sv'))}">{t(('English', 'Svenska'))}</a></div></footer></body></html>
'''
for L in (0, 1):
    for sv, en, idx, fn, title, desc in PAGES:
        p = OUT / ('en' if L else '') / f'{idx or (en if L else sv)}.html'
        p.write_text(page(sv, en, fn(), title, desc), encoding='utf-8', newline='\n')
(OUT / 'images/mark.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="-8 -8 80 80"><rect x="-8" y="-8" width="80" height="80" rx="14" fill="#0b2530"/><g fill="none" stroke="#fff" stroke-width="7.500" stroke-linecap="round" stroke-linejoin="round"><path d="M27 14H10v18h17v18H10M46 31 36 14M46 31 57 14M46 31v19"/></g><circle cx="46" cy="31" r="8" fill="#ff5b14"/></svg>', encoding='utf-8')
urls = [url(a, b, l) for a, b, *_ in PAGES for l in (0, 1)]
(OUT / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join(f'<url><loc>https://salmanyahya.com{u}</loc></url>' for u in urls) + '</urlset>', encoding='utf-8')
print('built', len(urls), 'pages')
