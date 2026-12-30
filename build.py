"""Builds site/ in Swedish and English.  Run:  python build.py
All text lives in this file and in courses.py as (Swedish, English) pairs."""
import html, json, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
from courses import COURSES, GROUPS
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
NAV = [('robot', 'robot', ('Robotlabb', 'Robot lab')), ('larportal', 'learn', ('Lärportal', 'Learn')), ('projekt', 'projects', ('Projekt', 'Projects')), ('erfarenhet', 'experience', ('Erfarenhet', 'Experience')), ('kontakt', 'contact', ('Kontakt', 'Contact'))]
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
# Cloudflare Turnstile, public site key. The secret key is only on the server (see site/config/secrets.php).
TURNSTILE = '0x4AAAAAAHBbJk_wTOZc4rC3'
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
<section class="sec"><div class="wrap learn"><div class="work-h"><h2>{e(('Lär dig själv', 'Learn it yourself'))}</h2><a class="go" href="{url('larportal','learn')}">{e(('Till lärportalen', 'To the learning portal'))}</a></div><p class="lead" style="margin:-1rem 0 2.4rem">{e(('Nio gratis kurser med övningar i webbläsaren. Skriv PLC-kod, felsök en server och kör en robot.', 'Nine free courses with practice in the browser. Write PLC code, troubleshoot a server and drive a robot.'))}</p>{rungs(('siemens', 'robotik', 'linux'))}</div></section>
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
    d = dict(sending=('Skickar…', 'Sending…'), human=('Vänta tills robotkontrollen ovanför knappen är klar och skicka sedan igen.', 'Wait until the robot check above the button is done, then send again.'), ok=('Tack! Ditt meddelande är skickat.', 'Thank you! Your message has been sent.'), fail=('Meddelandet kunde inte skickas. Mejla mig i stället på %.', 'The message could not be sent. Please email me at % instead.'))
    data = ' '.join(f'data-{k}="{e(v)}"' for k, v in d.items())
    def f(i, lab, err, typ='text', ac=''): 
        a = f'id="{i}" name="{i}" required aria-describedby="{i}-e"'
        x = f'<textarea {a}></textarea>' if typ == 'area' else f'<input type="{typ}" {a}{f" autocomplete={ac}" if ac else ""}>'
        return f'<div><label for="{i}">{e(lab)}</label>{x}<p class="err" id="{i}-e">{e(err)}</p></div>'
    return f'''<div class="wrap"><header class="phead"><h1>{e(('Berätta vad ni vill få att fungera', 'Tell me what you want to get working'))}</h1><p class="lead">{e(('Jag är öppen för konsultuppdrag, projektsamarbeten, teknisk rådgivning och roller inom automation och molnarkitektur. Jag svarar oftast inom 24 timmar på vardagar.', 'I am open to consulting, project collaborations, technical advice and roles in automation and cloud architecture. I usually reply within 24 hours on weekdays.'))}</p></header>
<div class="contact"><dl><dt>{e(('E-post', 'Email'))}</dt><dd>{mail()}</dd><dt>{e(('Telefon', 'Phone'))}</dt><dd><a href="tel:{TEL}">{TELH}</a></dd><dt>LinkedIn</dt><dd><a href="{LI}">salman-yahya</a></dd><dt>{e(('Plats', 'Location'))}</dt><dd>{e(('Västra Frölunda, Göteborg', 'Västra Frölunda, Gothenburg'))}</dd></dl>
<form id="contact" novalidate {data}>{f('name', ('Namn', 'Name'), ('Skriv ditt namn.', 'Enter your name.'), ac='name')}{f('email', ('E-post', 'Email'), ('Skriv en giltig e-postadress, till exempel namn@foretag.se.', 'Enter a valid email address, for example name@company.com.'), 'email', 'email')}{f('subject', ('Ämne', 'Subject'), ('Skriv ett ämne.', 'Enter a subject.'))}{f('message', ('Meddelande', 'Message'), ('Skriv ett meddelande.', 'Write a message.'), 'area')}<div class="ts" data-key="{TURNSTILE}"></div><div><button class="btn" type="submit">{e(('Skicka meddelande', 'Send message'))}</button></div><p class="note" role="status"></p></form></div></div>'''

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
    fetch = rt('pHome', 1400, 0, 900) + rt('pPick', 2000, -400, 200)
    crash = 'MODULE MainModule\n' + fetch + rt('pPlace', 1200, 0, 200) + '''
  PROC main()
    MoveJ Offs(pPick,0,0,300), v1500, z50, tVacuum;
    MoveL pPick, v500, fine, tVacuum;
    Set doVacuum;
    WaitDI diVacuumOK, 1;

    ''' + c('Här saknas något: vägen går genom block B', 'Something is missing here: the way goes through block B') + '''    MoveL pPlace, v500, fine, tVacuum;
    Reset doVacuum;
    WaitTime 0.3;
    MoveL Offs(pPlace,0,0,300), v1000, z50, tVacuum;
    MoveJ pHome, v1500, fine, tVacuum;
  ENDPROC
ENDMODULE'''
    procs = tower[tower.index('  PROC Grip'):]
    gap = 'MODULE MainModule\n' + rt('pHome', 1400, 0, 900) + rt('pPick', 2000, -800, 200) + rt('pPlace', 1200, 0, 200) + '''
  PROC main()
    VAR num n:=0;
    ''' + c('Fyra platser, men den första är tom', 'Four places, but the first one is empty') + '''    FOR i FROM 0 TO 3 DO
      Grip Offs(pPick,0,i*400,0);
      Release Offs(pPlace,0,0,n*200);
      n := n + 1;
    ENDFOR
    MoveJ pHome, v2000, fine, tVacuum;
  ENDPROC

''' + procs
    pallet = 'MODULE MainModule\n' + fetch + rt('pPallet', 1200, -160, 200) + '''
  PROC main()
    FOR i FROM 0 TO 2 DO
      Grip Offs(pPick,0,i*400,0);
      ''' + c('En lång rad. Ändra till två block per rad', 'One long row. Change to two blocks per row') + '''      Release Offs(pPallet,0,i*320,0);
    ENDFOR
    MoveJ pHome, v2000, fine, tVacuum;
  ENDPROC

''' + procs
    return [pick, tower, path, empty, crash, gap, pallet]
def lab():
    b = lambda j, sv, en, d: f'<button type="button" class="k{j[0]}{"p" if j[1] == "+" else "m"}" data-j="{j}" aria-label="{e((sv, en))}"><svg viewBox="0 0 20 20" aria-hidden="true"><path d="{d}"/></svg><span>{j[0].upper()}{"+" if j[1] == "+" else "−"}</span></button>'
    UP, DN, LE, RI = 'M10 16V4M5 9l5-5 5 5', 'M10 4v12M5 11l5 5 5-5', 'M16 10H4M9 5l-5 5 5 5', 'M4 10h12M11 5l5 5-5 5'
    tasks = {l['do'][1]: l['do'][2] for l in C['robotik']['lessons'] if l['do'] and l['do'][0] == 'robot' and l['do'][1] > 3}   # the course programs show their own task
    opts = ''.join(f'<option value="{i}"' + (f' data-task="{attr(tasks[i])}"' if i in tasks else '') + f'>{e(o)}</option>' for i, o in enumerate((('Hämta och lämna ett block', 'Pick and place a block'), ('Bygg ett torn med FOR', 'Build a tower with FOR'), ('Linjer och bågar', 'Lines and arcs'), ('Tomt program', 'Empty program'), ('Kurs: krocka inte', 'Course: do not collide'), ('Kurs: tom plats', 'Course: empty place'), ('Kurs: packa på pall', 'Course: stack on a pallet'))))
    ref = (('MoveJ', ('Tar robotens snabbaste väg till en punkt.', 'Takes the quickest way for the robot to a point.')), ('MoveL', ('Går i rak linje till en punkt.', 'Moves in a straight line to a point.')), ('MoveC', ('Går i en båge genom en punkt till nästa.', 'Moves in an arc through one point to the next.')), ('Offs(p,x,y,z)', ('En punkt förskjuten i millimeter.', 'A point shifted by millimetres.')),
           ('Set, Reset', ('Slår på och av vakuumet, doVacuum.', 'Turn the vacuum, doVacuum, on and off.')), ('WaitTime, WaitDI', ('Väntar en tid eller på en signal.', 'Wait for a time or for a signal.')), ('v500, z50, fine', ('Fart i mm/s och hur nära punkten roboten ska gå.', 'Speed in mm/s and how close to the point to go.')), ('FOR, WHILE, IF, TEST, PROC', ('Slingor, villkor och egna rutiner.', 'Loops, conditions and your own routines.')))
    return f'''<section class="lab-top wrap"><h1>{e(('Kör roboten själv', 'Drive the robot yourself'))}</h1><p class="lead">{e(('Skriv ett program i RAPID, ABB-robotarnas språk, och kör det. Eller dra i gripdonet, så skrivs koden åt dig.', 'Write a program in RAPID, the language of ABB robots, and run it. Or drag the gripper and the code is written for you.'))}</p></section>
<section class="lab wrap" aria-label="{e(('Robotlabb', 'Robot lab'))}"><div class="stage" data-play data-blocks='["A","B","C"]'><p class="none">{e(('Din webbläsare kan inte visa 3D-bilden. Programmet går ändå att köra, och positionen visas i siffror.', 'Your browser cannot show the 3D picture. The program still runs, and the position is shown in numbers.'))}</p><div class="pts" aria-hidden="true"></div><i class="lift" aria-hidden="true"><svg viewBox="0 0 20 20"><path d="M10 2v16M6 6l4-4 4 4M6 14l4 4 4-4"/></svg></i><p class="pos"></p></div>
<div class="hand"><div class="pad" role="group" aria-label="{e(('Kör för hand, i millimeter', 'Move by hand, in millimetres'))}">{b('y-', 'Bakåt i bilden, Y minus', 'Away from you, Y minus', UP)}{b('x+', 'Åt vänster, X plus', 'Left, X plus', LE)}{b('x-', 'Åt höger, X minus', 'Right, X minus', RI)}{b('y+', 'Mot dig, Y plus', 'Towards you, Y plus', DN)}{b('z+', 'Upp, Z plus', 'Up, Z plus', UP)}{b('z-', 'Ner, Z minus', 'Down, Z minus', DN)}</div>
<div class="tools"><button type="button" class="vac" aria-pressed="false">{e(('Vakuum', 'Vacuum'))}</button><button type="button" class="back" disabled>{e(('Ångra steg', 'Undo step'))}</button><p class="todo">{e(('Uppgift: stapla A, B och C på den orange markeringen.', 'Task: stack A, B and C on the orange mark.'))}</p></div></div>
<div class="prog"><div class="bar"><label class="sr" for="pick">{e(('Exempelprogram', 'Example program'))}</label><select id="pick" class="pick" autocomplete="off">{opts}</select><label class="spd"><span>{e(('Fart', 'Speed'))}</span><input class="speed" type="range" min="25" max="200" step="25" value="100" autocomplete="off"><output>100 %</output></label></div>
<div class="ed"><div class="nums" aria-hidden="true"></div><div class="code"><pre aria-hidden="true"><code></code></pre><textarea aria-label="{e(('RAPID-kod', 'RAPID code'))}" spellcheck="false" autocapitalize="off" autocomplete="off" autocorrect="off" wrap="off"></textarea></div></div>
<div class="say" role="log" aria-label="{e(('Meddelanden från roboten', 'Messages from the robot'))}" tabindex="0"></div>
<div class="bar"><button type="button" class="run" data-go="{e(('Kör', 'Run'))}" data-stop="{e(('Pausa', 'Pause'))}" data-on="{e(('Fortsätt', 'Continue'))}">{e(('Kör', 'Run'))}</button><button type="button" class="step">{e(('Stega', 'Step'))}</button><button type="button" class="zero">{e(('Återställ', 'Reset'))}</button></div></div>
<script type="application/json" class="examples">{json.dumps(examples(), ensure_ascii=False).replace('<', chr(92) + 'u003c')}</script><noscript><p>{e(('Robotlabbet behöver JavaScript.', 'The robot lab needs JavaScript.'))}</p></noscript></section>
<section class="sec wrap"><h2 class="sub">{e(('Det här förstår roboten', 'What the robot understands'))}</h2><dl class="ref">{''.join(f'<div><dt>{e(a)}</dt><dd>{e(d)}</dd></div>' for a, d in ref)}</dl><p class="muted tm">{e(('Labbet är en förenklad simulator som jag har byggt själv. Den är inte kopplad till ABB, och kod till en riktig robot ska testas i RobotStudio först.', 'The lab is a simplified simulator that I built myself. It is not connected to ABB, and code for a real robot should be tested in RobotStudio first.'))}</p></section>{cta()}'''

# Learning portal. The course text is in courses.py, the practice in js/learn.js.
C = {c['key']: c for c in COURSES}
ORDER = [k for _, ks in GROUPS for k in ks]
def attr(v): return html.escape(t(v), quote=True)
TASKS = {  # what the visitor sees: declaration, starting code, task, panel. The rules and tests are in js/learn.js
 'latch': ('VAR\n    xStart  : BOOL;   // {}\n    xStopOk : BOOL;   // {}\n    xMotor  : BOOL;   // {}\nEND_VAR', (('startknapp', 'start button'), ('stoppknapp, TRUE när ingen trycker', 'stop button, TRUE when not pressed'), ('motor', 'motor')), 'xMotor := xStart;\n',
           ('Nu går motorn bara så länge du håller in start. Ändra raden så att den fortsätter när du släpper, och stannar när någon trycker på stopp.', 'Now the motor only runs while you hold start. Change the line so that it keeps going when you let go, and stops when somebody presses stop.'),
           [('push', 'xStart', ('Start', 'Start')), ('nc', 'xStopOk', ('Stopp', 'Stop')), ('out', 'xMotor', ('Motor', 'Motor'))]),
 'delay': ('VAR\n    bStart    AT %I* : BOOL;\n    bHorn     AT %Q* : BOOL;   // {}\n    bConveyor AT %Q* : BOOL;   // {}\n    fbDelay   : TON;\nEND_VAR', (('signalhorn', 'horn'), ('transportband', 'conveyor')), 'fbDelay(IN := bStart, PT := T#0S);\n\nbHorn     := FALSE;\nbConveyor := fbDelay.Q;\n',
           ('Bandet startar direkt. Låt det vänta i två sekunder, och låt signalhornet ljuda under tiden.', 'The conveyor starts at once. Make it wait for two seconds, and sound the horn in the meantime.'),
           [('switch', 'bStart', ('Start', 'Start')), ('val', 'fbDelay.ET', ('Tid', 'Time')), ('out', 'bHorn', ('Signalhorn', 'Horn')), ('out', 'bConveyor', ('Band', 'Conveyor'))]),
 'count': ('VAR\n    BoxSensor : Bool;   // {}\n    Reset     : Bool;\n    Full      : Bool;   // {}\n    fbCount   : CTU;\nEND_VAR', (('givare vid bandet', 'sensor at the conveyor'), ('lampa: pallen är full', 'lamp: the pallet is full')), '#fbCount(CU := #BoxSensor,\n         R  := #Reset,\n         PV := 5);\n\n#Full := FALSE;\n',
           ('Räknaren räknar redan. Tänd lampan när fem lådor har passerat, och släck den med Reset.', 'The counter already counts. Light the lamp when five boxes have passed, and switch it off with Reset.'),
           [('push', 'BoxSensor', ('Låda', 'Box')), ('push', 'Reset', ('Reset', 'Reset')), ('val', 'fbCount.CV', ('Antal', 'Count')), ('out', 'Full', ('Full', 'Full'))]),
 'toggle': ('VAR\n    Button : Bool;   // {}\n    Lamp   : Bool;\n    fbEdge : R_TRIG;\nEND_VAR', (('tryckknapp', 'push button'),), '#fbEdge(CLK := #Button);\n\nIF #Button THEN\n    #Lamp := NOT #Lamp;\nEND_IF;\n',
            ('Lampan flimrar medan knappen är intryckt. Byt villkoret så att den bara ändras en gång per tryck.', 'The lamp flickers while the button is held. Change the condition so that it only changes once per press.'),
            [('push', 'Button', ('Tryck', 'Press')), ('out', 'Lamp', ('Lampa', 'Lamp'))]),
 'scale': ('VAR\n    Raw   : Int;    // {}\n    Temp  : Real;   // {}\n    Fault : Bool;   // {}\nEND_VAR', (('råvärde från ingången', 'raw value from the input'), ('0 till 100 grader', '0 to 100 degrees'), ('för låg ström', 'current too low')), '#Temp := #Raw;\n\n#Fault := FALSE;\n',
           ('Räkna om råvärdet till grader, och larma när det är under -691. Dra i reglaget och se vad som händer.', 'Convert the raw value to degrees, and raise a fault when it is below -691. Move the slider and see what happens.'),
           [('range', 'Raw', ('Råvärde', 'Raw value')), ('unit', 'Temp', ('Temperatur', 'Temperature'), '°C'), ('out', 'Fault', ('Fel', 'Fault'))]),
 'blink': ('VAR\n    bAlarm  AT %I* : BOOL;\n    bLamp   AT %Q* : BOOL;\n    fbBlink : TON;\nEND_VAR', (), 'fbBlink(IN := bAlarm, PT := T#500MS);\n\nbLamp := fbBlink.Q;\n',
           ('Lampan tänds och förblir tänd. Låt den byta läge varje halv sekund så länge larmet är aktivt, och slockna när larmet är borta.', 'The lamp lights and stays on. Make it change every half second while the alarm is active, and go out when the alarm is gone.'),
           [('switch', 'bAlarm', ('Larm', 'Alarm')), ('val', 'fbBlink.ET', ('Tid', 'Time')), ('out', 'bLamp', ('Lampa', 'Lamp'))]),
 'fan': ('VAR\n    xMachine : BOOL;   // {}\n    xFan     : BOOL;   // {}\n    fbAfter  : TOF;\nEND_VAR', (('maskinen går', 'the machine is running'), ('kylfläkt', 'cooling fan')), 'xFan := xMachine;\n',
         ('Fläkten stannar samtidigt som maskinen. Anropa fbAfter och låt fläkten gå tre sekunder till.', 'The fan stops together with the machine. Call fbAfter and let the fan run for three more seconds.'),
         [('switch', 'xMachine', ('Maskin', 'Machine')), ('val', 'fbAfter.ET', ('Tid', 'Time')), ('out', 'xFan', ('Fläkt', 'Fan'))]),
 'pumps': ('VAR\n    xDemand        : BOOL;     // {}\n    xPump1, xPump2 : BOOL;\n    xSecond        : BOOL;     // {}\n    fbStart        : R_TRIG;\nEND_VAR', (('vatten behövs', 'water is needed'), ('det är pump 2:s tur', "it is pump 2's turn")), 'fbStart(CLK := xDemand);\n\nxPump1 := xDemand;\nxPump2 := FALSE;\n',
           ('Pump 1 gör allt arbete. Låt pumparna turas om, så att den andra startar nästa gång det finns behov. De får aldrig gå samtidigt.', 'Pump 1 does all the work. Let the pumps take turns, so that the other one starts the next time there is demand. They must never run at once.'),
           [('switch', 'xDemand', ('Behov', 'Demand')), ('out', 'xPump1', ('Pump 1', 'Pump 1')), ('out', 'xPump2', ('Pump 2', 'Pump 2'))]),
 'ack': ('VAR\n    xTrip, xAck  : BOOL;\n    xLamp, xHorn : BOOL;\n    xUnseen      : BOOL;  // {}\n    fbNew        : R_TRIG;\nEND_VAR', (('ej kvitterat', 'not acknowledged'),), 'fbNew(CLK := xTrip);\n\nxLamp := xTrip;\nxHorn := xTrip;\n',
         ('Larmet försvinner med felet, och går inte att kvittera. Låt lampan lysa så länge felet finns eller larmet är okvitterat, och låt Kvittera tysta hornet.', 'The alarm disappears with the fault, and cannot be acknowledged. Keep the lamp on while the fault exists or the alarm is unacknowledged, and let Acknowledge silence the horn.'),
         [('switch', 'xTrip', ('Fel på pumpen', 'Pump fault')), ('push', 'xAck', ('Kvittera', 'Acknowledge')), ('out', 'xLamp', ('Lampa', 'Lamp')), ('out', 'xHorn', ('Horn', 'Horn'))]),
 'log': ('VAR\n    fValue  : REAL;   // {}\n    fStored : REAL;   // {}\n    nStored : INT;    // {}\nEND_VAR', (('temperatur nu', 'temperature now'), ('senast sparat', 'last stored'), ('antal sparade', 'number stored')), 'fStored := fValue;\nnStored := nStored + 1;\n',
         ('Programmet sparar i varje varv. Ändra det så att det bara sparar när värdet har ändrats mer än 2 grader, uppåt eller nedåt.', 'The program stores in every cycle. Change it so that it only stores when the value has changed by more than 2 degrees, up or down.'),
         [('range', 'fValue', ('Temperatur', 'Temperature'), 0, 100), ('unit', 'fStored', ('Sparat', 'Stored'), '°C'), ('val', 'nStored', ('Antal', 'Count'))]),
 'cell': ('VAR\n    xRun      : BOOL;\n    xPart     : BOOL;   // {}\n    xClear    : BOOL;   // {}\n    xConveyor : BOOL;\n    xPick     : BOOL;   // {}\nEND_VAR', (('detalj framme', 'part in place'), ('roboten är ur vägen', 'robot out of the way'), ('till roboten: hämta', 'to the robot: pick')), 'xConveyor := xRun AND NOT xPart;\nxPick     := xPart;\n',
          ('Bandet startar så fort detaljen är lyft, medan armen fortfarande är kvar. Rätta villkoret.', 'The conveyor starts as soon as the part is lifted, while the arm is still there. Correct the condition.'),
          [('switch', 'xRun', ('Kör', 'Run')), ('out', 'xConveyor', ('Band', 'Conveyor')), ('out', 'xPart', ('Detalj', 'Part')), ('out', 'xPick', ('Hämta', 'Pick')), ('out', 'xClear', ('Ur vägen', 'Clear'))]),
 'drill': ('VAR\n    bStart, bClamped, bDepth : BOOL;   // {}\n    bClamp, bDrill           : BOOL;   // {}\n    nState                   : INT;\nEND_VAR', (('ingångar', 'inputs'), ('utgångar', 'outputs')), ('CASE nState OF\n    0:   // vänta på start\n        IF bStart THEN nState := 10; END_IF\n    10:  // spänn fast\n        bClamp := TRUE;\n        nState := 20;\n    20:  // borra\n        bDrill := TRUE;\n    30:  // släpp\n        bClamp := FALSE;\n        IF NOT bClamped THEN nState := 0; END_IF\nEND_CASE\n', 'CASE nState OF\n    0:   // wait for start\n        IF bStart THEN nState := 10; END_IF\n    10:  // clamp\n        bClamp := TRUE;\n        nState := 20;\n    20:  // drill\n        bDrill := TRUE;\n    30:  // release\n        bClamp := FALSE;\n        IF NOT bClamped THEN nState := 0; END_IF\nEND_CASE\n'),
           ('Programmet har två fel. Borren startar innan detaljen sitter fast, och den slutar aldrig. Rätta tillstånd 10 och 20.', 'The program has two faults. The drill starts before the part is held, and it never stops. Correct states 10 and 20.'),
           [('push', 'bStart', ('Start', 'Start')), ('val', 'nState', ('Tillstånd', 'State')), ('out', 'bClamp', ('Spänn', 'Clamp')), ('out', 'bClamped', ('Fastspänd', 'Clamped')), ('out', 'bDrill', ('Borr', 'Drill')), ('out', 'bDepth', ('Rätt djup', 'At depth'))]),
 'tank': ('VAR\n    fLevel : REAL;   // {}\n    xPump  : BOOL;   // {}\n    xAlarm : BOOL;   // {}\nEND_VAR', (('nivå, 0 till 100 procent', 'level, 0 to 100 percent'), ('pumpen fyller tanken', 'the pump fills the tank'), ('hög nivå', 'high level')), 'IF fLevel < 50.0 THEN\n    xPump := TRUE;\nELSE\n    xPump := FALSE;\nEND_IF;\n\nxAlarm := FALSE;\n',
          ('Pumpen slår av och på runt 50 procent. Låt den starta under 30 och stanna över 80, och larma över 90. Tanken töms hela tiden. Häll i mer för att prova larmet.', 'The pump switches on and off around 50 percent. Make it start below 30 and stop above 80, and raise an alarm above 90. The tank drains all the time. Pour in more to test the alarm.'),
          [('tank', '', ''), ('push', 'pour', ('Häll i', 'Pour in')), ('unit', 'fLevel', ('Nivå', 'Level'), '%'), ('out', 'xPump', ('Pump', 'Pump')), ('out', 'xAlarm', ('Larm', 'Alarm'))]),
}
def tint(c): return re.sub(r'(^\s*(?://|#(?![\w"])(?!!)).*$|(?<=\s)//.*$|(?<=\s)# .*$)', r'<i>\1</i>', html.escape(c, quote=False), flags=re.M)
def practice(d, cid):
    k = d[0]
    if k == 'robot': return f'<div class="prac go-lab"><h3>{e(("Prova i Robotlabbet", "Try it in the Robot lab"))}</h3><p>{e(d[2])}</p><a class="btn" href="{url("robot", "robot")}#{d[1]}">{e(("Öppna Robotlabbet", "Open the Robot lab"))}</a></div>'
    if k == 'sort':
        rows = ''.join(f'<fieldset data-a="{a}"><legend>{e(n)}</legend>' + ''.join(f'<label><input type="radio" name="{cid}-{i}" value="{j}"><span>{e(o)}</span></label>' for j, o in enumerate(d[1])) + '</fieldset>' for i, (n, a) in enumerate(d[2]))
        return f'<div class="prac sort"><h3>{e(("Övning", "Practice"))}</h3>{rows}<button type="button" class="btn try">{e(("Rätta", "Check"))}</button><p class="res" role="status"></p></div>'
    if k == 'term':
        gs = ''.join(f'<li>{e(g[2])}<span class="sr"></span></li>' for g in d[1])
        return f'<div class="prac tty" data-goals="{html.escape(json.dumps([g[:2] for g in d[1]]))}"><h3>{e(("Övning i terminalen", "Practice in the terminal"))}</h3><ul class="goals">{gs}</ul><div class="scr" role="log" tabindex="0" aria-label="{attr(("Terminalens svar", "Terminal output"))}"></div><form><label for="{cid}" class="ps"></label><input id="{cid}" type="text" aria-label="{attr(("Kommando", "Command"))}" autocomplete="off" autocapitalize="off" autocorrect="off" spellcheck="false" enterkeyhint="send"><button type="submit">{e(("Kör", "Run"))}</button></form><button type="button" class="zero">{e(("Börja om", "Start over"))}</button></div>'
    if k == 'circuit':
        w = lambda c, p: f'<path class="w {c}" d="{p}"/>'
        svg = w('a', 'M40 60H120') + '<path class="w brk" d="M60 48 76 72M76 48 60 72"/>' + w('a s0f', 'M120 60H150') + '<path class="c0" d="M120 60H164M164 48V60"/>' + w('b', 'M164 60H240') + w('b', 'M240 60H290') + '<path class="c1" d="M290 60 332 38"/>' + w('k1', 'M334 60H400') + w('b', 'M250 60V160H290') + '<path class="ck" d="M290 160 332 138"/>' + w('k1', 'M334 160H380V60') + w('k1', 'M400 60H470') + '<rect class="coil" x="470" y="34" width="70" height="52"/>' + w('k1', 'M540 60H640')
        txt = ''.join(f'<text x="{x}" y="{y}">{n}</text>' for x, y, n in ((18, 32, '+24 V'), (128, 32, '-S0'), (298, 24, '-S1'), (298, 124, '-K1'), (505, 66, '-K1'), (622, 32, '0 V')))
        return f'<div class="prac relay"><h3>{e(("Övning: styr kretsen", "Practice: operate the circuit"))}</h3><p>{e(("Håll in Start, släpp och tryck sedan på Stopp. Bryt till sist ledaren medan motorn går.", "Hold Start, let go and then press Stop. Finally break the wire while the motor is running."))}</p><div class="cir"><svg viewBox="0 0 680 190" role="img" aria-label="{attr(("Schema: stoppknapp S0 i serie med startknapp S1 och spolen K1. Hjälpkontakten K1 är parallell med S1.", "Schematic: stop button S0 in series with start button S1 and coil K1. The auxiliary contact K1 is in parallel with S1."))}">{svg}{txt}</svg><div class="mot"><svg viewBox="0 0 100 100" aria-hidden="true"><circle cx="50" cy="50" r="44"/><path d="M50 50V14M50 50 81 68M50 50 19 68"/></svg><b>-M1</b></div></div><div class="io"><button type="button" data-b="start">Start</button><button type="button" data-b="stop">{e(("Stopp", "Stop"))}</button><button type="button" data-b="cut" aria-pressed="false">{e(("Bryt ledaren", "Break the wire"))}</button></div><p class="res" role="status"></p></div>'
    H = lambda sv, en: f'<h3>{e((sv, en))}</h3>'
    if k == 'calc':
        rows = ''.join(f'<label for="{cid}-{i}">{e(n)}</label><input id="{cid}-{i}" type="text" inputmode="decimal" autocomplete="off" data-a="{a}" data-t="{tol}"><span>{e(u) if isinstance(u, tuple) else u}</span>' for i, (n, a, tol, u) in enumerate(d[1]))
        return f'<form class="prac calc" novalidate>{H("Övning: räkna själv", "Practice: work it out")}<div class="sums">{rows}</div><button type="submit" class="btn">{e(("Rätta", "Check"))}</button><p class="res" role="status"></p></form>'
    if k == 'reverse':
        w = lambda c, p: f'<path class="w {c}" d="{p}"/>'
        def rung(y, n, o): return w('b', f'M120 {y}H150') + f'<path class="sw{n}" d="M150 {y} 192 {y - 22}"/>' + w(f'p{n}', f'M194 {y}H235') + w('b', f'M134 {y}V{y + 50}H150') + f'<path class="ax{n}" d="M150 {y + 50} 192 {y + 28}"/>' + w(f'p{n}', f'M194 {y + 50}H215V{y}') + f'<path class="nc{n}" d="M235 {y}H279M279 {y - 12}V{y}"/>' + w(f'p{n} by', f'M235 {y}H279') + w(f'c{n}', f'M279 {y}H330') + f'<rect class="cl{n}" x="330" y="{y - 26}" width="74" height="52"/>' + w(f'c{n}', f'M404 {y}H505')
        svg = w('a', 'M10 60H50') + '<path class="c0" d="M50 60H94M94 48V60"/>' + w('b', 'M94 60H120V216') + rung(60, 1, 2) + rung(216, 2, 1)
        txt = ''.join(f'<text x="{x}" y="{y}">{n}</text>' for x, y, n in ((4, 30, '+24 V'), (62, 92, '-S0'), (150, 26, '-S1'), (150, 140, '-K1'), (238, 36, '-K2'), (346, 67, '-K1'), (462, 36, '0 V'), (150, 182, '-S2'), (150, 296, '-K2'), (238, 192, '-K1'), (346, 223, '-K2')))
        return f'<div class="prac rev">{H("Övning: kör motorn", "Practice: run the motor")}<p>{e(("Kör fram, och tryck sedan Back utan att stoppa. Ta därefter bort förreglingen och prova samma sak igen.", "Run forward, then press Reverse without stopping. After that, remove the interlock and try the same thing again."))}</p><div class="cir"><svg viewBox="0 0 520 306" role="img" aria-label="{attr(("Schema: S1 och K1 för fram, S2 och K2 för back. En brytande kontakt från den andra kontaktorn sitter före varje spole.", "Schematic: S1 and K1 for forward, S2 and K2 for reverse. A normally closed contact from the other contactor sits before each coil."))}">{svg}{txt}</svg><div class="mot"><svg viewBox="0 0 100 100" aria-hidden="true"><circle cx="50" cy="50" r="44"/><path d="M50 50V14M50 50 81 68M50 50 19 68"/></svg><b>-M1</b></div></div><div class="io"><button type="button" data-b="fwd">{e(("Fram", "Forward"))}</button><button type="button" data-b="back">{e(("Back", "Reverse"))}</button><button type="button" data-b="stop">{e(("Stopp", "Stop"))}</button><button type="button" data-b="lock" aria-pressed="false">{e(("Ta bort förreglingen", "Remove the interlock"))}</button><button type="button" data-b="reset" disabled>{e(("Byt säkring", "Replace the fuse"))}</button></div><p class="res" role="status"></p></div>'
    if k == 'meter':
        P = ('-F2', '-S0', '-S1', '-F1', '-K1'); names = (('säkringen -F2', 'the fuse -F2'), ('stoppknappen -S0', 'the stop button -S0'), ('startknappen -S1', 'the start button -S1'), ('motorskyddet -F1', 'the motor protection -F1'), ('spolen -K1', 'the coil -K1'), ('ledaren till 0 V', 'the wire to 0 V'))
        svg = '<path d="M14 50V80H546V50"/>' + ''.join(f'<rect x="{40 + i * 100}" y="55" width="60" height="50"/><text x="{70 + i * 100}" y="87">{n}</text>' for i, n in enumerate(P)) + ''.join(f'<circle class="dot" data-d="{i}" cx="{20 + i * 100}" cy="80" r="9"/><text x="{20 + i * 100}" y="124">{i + 1}</text>' for i in range(6)) + '<text x="34" y="36">+24 V</text><text x="530" y="36">0 V</text>'
        return f'<div class="prac meter">{H("Övning: hitta avbrottet", "Practice: find the break")}<p>{e(("Start hålls in, så allt borde vara slutet. Mät i punkterna 1 till 6 mot 0 V. Peka sedan ut det som är trasigt.", "Start is held in, so everything should be closed. Measure at points 1 to 6 against 0 V. Then point out what is broken."))}</p><svg class="line" viewBox="0 0 560 136" role="img" aria-label="{attr(("Krets i serie: +24 V, punkt 1, säkring F2, punkt 2, stoppknapp S0, punkt 3, startknapp S1, punkt 4, motorskydd F1, punkt 5, spole K1, punkt 6 och ledaren till 0 V.", "Series circuit: +24 V, point 1, fuse F2, point 2, stop button S0, point 3, start button S1, point 4, motor protection F1, point 5, coil K1, point 6 and the wire to 0 V."))}">{svg}</svg><div class="probe" role="group" aria-label="{attr(("Mät i punkt", "Measure at point"))}"><p class="volt" role="status"><b>– V</b></p>' + ''.join(f'<button type="button" data-p="{i}" aria-label="{attr((f"Mät i punkt {i + 1}", f"Measure at point {i + 1}"))}">{i + 1}</button>' for i in range(6)) + f'</div><p class="qn">{e(("Vad är trasigt?", "What is broken?"))}</p><div class="parts">' + ''.join(f'<button type="button" data-part="{i}">{e(n)}</button>' for i, n in enumerate(names)) + f'</div><p class="res" role="status"></p><button type="button" class="zero">{e(("Nytt fel", "New fault"))}</button></div>'
    decl, notes, start, task, panel = TASKS[d[1]]; b = ''; start = t(start)
    for kind, n, lab, *unit in panel:
        if kind == 'push': b += f'<button type="button" data-in="{n}">{e(lab)}</button>'
        elif kind == 'nc': b += f'<button type="button" data-in="{n}" data-nc>{e(lab)}</button>'
        elif kind == 'switch': b += f'<button type="button" data-in="{n}" aria-pressed="false">{e(lab)}</button>'
        elif kind == 'val': b += f'<p class="val" data-val="{n}">{e(lab)} <b>0</b></p>'
        elif kind == 'unit': b += f'<p class="val" data-val="{n}" data-unit="{unit[0]}">{e(lab)} <b>0</b></p>'
        elif kind == 'range': b += f'<label class="rng">{e(lab)}<input type="range" data-rng="{n}" min="{unit[0] if unit else -2000}" max="{unit[1] if unit else 27648}" step="1" autocomplete="off"><b>0</b></label>'
        elif kind == 'out': b += f'<p class="lamp" data-out="{n}"><i></i>{e(lab)} <b>FALSE</b></p>'
        else: b += '<div class="tank" aria-hidden="true"><i></i><u style="bottom:90%"></u><u style="bottom:80%"></u><u style="bottom:30%"></u></div>'
    return f'<div class="prac plc" data-task="{d[1]}"><h3>{e(("Övning: ändra koden", "Practice: change the code"))}</h3><p>{e(task)}</p><div class="duo"><div class="src"><pre>{tint(decl.format(*(t(n) for n in notes)))}</pre><textarea rows="{start.count(chr(10)) + 4}" spellcheck="false" autocapitalize="off" autocomplete="off" autocorrect="off" wrap="off" aria-label="{attr(("Programmet", "The program"))}">{e(start)}</textarea></div><div class="io">{b}</div></div><div class="acts"><button type="button" class="btn try">{e(("Prova programmet", "Test the program"))}</button><button type="button" class="zero">{e(("Börja om", "Start over"))}</button></div><p class="res" role="status"></p></div>'
def rungs(keys): return '<ol class="rungs">' + ''.join(f'<li><a href="{url(*C[k]["slug"])}" data-course="{k}" data-n="{len(C[k]["lessons"])}"><h3>{e(C[k]["title"])}</h3><p>{e(C[k]["short"])}</p><span class="coil" aria-hidden="true">{"<i></i>" * len(C[k]["lessons"])}</span><span class="cnt">{len(C[k]["lessons"])} {e(("lektioner", "lessons"))}</span></a></li>' for k in keys) + '</ol>'
def nord(): return f'''<p class="collab"><span>{e(('Kurserna ges i samarbete med', 'The courses are offered in collaboration with'))}</span><a href="https://norddelta.academy/"><img src="/images/norddelta.webp?v=1" width="720" height="349" alt="NordDelta Academy"></a></p>'''
def portal():
    gs = ''.join(f'<section class="grp"><h2>{e(n)}</h2>{rungs(ks)}</section>' for n, ks in GROUPS)
    return f'''<header class="wrap phead"><h1>{e(('Lär dig det som får fabriken att gå', 'Learn what keeps the factory running'))}</h1><p class="lead">{e(('Nio korta kurser, från elschemat till molnet. Du läser lite, provar själv och svarar på en fråga. Allt är gratis och fungerar i webbläsaren.', 'Nine short courses, from the schematic to the cloud. You read a little, try it yourself and answer a question. Everything is free and works in the browser.'))}</p></header>
<div class="wrap learn">{gs}{bigger()}<p class="muted keep">{e(('Ny inom området? Börja uppifrån. Dina framsteg sparas bara i din egen webbläsare.', 'New to the field? Start from the top. Your progress is kept only in your own browser.'))}</p></div>{ask_me()}'''
def bigger(): return f'''<section class="grp"><h2>{e(('Vill du gå hela vägen?', 'Want to go all the way?'))}</h2><p class="lead">{e(('På min utbildningsportal finns sju längre kurser, från nybörjare till avancerad: IT, Python, Linux, automation, robotik, moln och cybersäkerhet. Där kör du riktig Python och övar i en terminal, med projekt och prov på varje nivå.', 'My education portal has seven longer courses, from beginner to advanced: IT, Python, Linux, automation, robotics, cloud and cybersecurity. You run real Python and practise in a terminal, with projects and a test at every level.'))}</p><p style="margin-top:1.6rem"><a class="btn" href="https://edu.salmanyahya.com/{e(('sv/', ''))}">{e(('Öppna utbildningsportalen', 'Open the education portal'))}</a></p></section>'''
def ask_me(): return f'''<section class="cta sec on-orange"><div class="wrap"><h2>{e(('Fastnat, eller saknar du en kurs?', 'Stuck, or missing a course?'))}</h2><div class="acts"><a class="btn" href="{url('kontakt','contact')}">{e(('Fråga mig', 'Ask me'))}</a>{mail()}</div></div></section>'''
def course(k):
    def body():
        c = C[k]; ls = ''; n = len(c['lessons']); nxt = ORDER[(ORDER.index(k) + 1) % len(ORDER)]
        for i, l in enumerate(c['lessons']):
            q = l['ask']; m = len(q['options']); turn = (i * 2 + ORDER.index(k)) % m; order = [(j + turn) % m for j in range(m)]
            ls += f'<section class="les" id="{i + 1}"><h2>{e(l["h"])}</h2>' + ''.join(f'<p>{t(p)}</p>' for p in l['text']) + (f'<pre class="snip" tabindex="0">{tint(t(l["code"]))}</pre>' if l['code'] else '') + (practice(l['do'], f'{k}{i}') if l['do'] else '')
            ls += f'<div class="ask" role="group" aria-label="{attr(("Fråga", "Question"))}" data-c="{k}" data-i="{i}" data-right="{q["right"]}" data-why="{attr(q["why"])}"><p class="qn">{e(q["q"])}</p>' + ''.join(f'<button type="button" data-k="{j}">{e(q["options"][j])}</button>' for j in order) + '<p class="res" role="status"></p></div></section>'
        toc = ''.join(f'<li><a href="#{i + 1}" data-c="{k}">{e(l["h"])}<span class="sr"></span></a></li>' for i, l in enumerate(c['lessons']))
        return f'''<header class="wrap phead crs"><p><a class="go" href="{url('larportal', 'learn')}">{e(('Alla kurser', 'All courses'))}</a></p><h1>{e(c['title'])}</h1><p class="lead">{e(c['intro'])}</p><p class="muted"><b>{e(('Du behöver:', 'You need:'))}</b> {e(c['need'])}</p></header>
<div class="wrap course learn"><nav class="toc" aria-label="{attr(('Lektioner', 'Lessons'))}"><ol>{toc}</ol></nav><div class="lessons">{ls}<p class="next">{e(('Nästa kurs', 'Next course'))}<a href="{url(*C[nxt]['slug'])}">{e(C[nxt]['title'])}</a></p><p class="muted tm">{e(('Kursen är fristående. Produktnamnen tillhör respektive företag. På riktiga anläggningar gäller alltid tillverkarens anvisningar och platsens säkerhetsregler.', 'This course is independent. Product names belong to their companies. On real plants the manufacturer’s instructions and the site safety rules always apply.'))}</p></div></div>{ask_me()}'''
    return body

PAGES = [
 ('larportal', 'learn', None, portal, ('Lärportal: PLC, SCADA, robotik, Linux och moln | Salman Yahya', 'Learn PLC, SCADA, robotics, Linux and cloud | Salman Yahya'), ('Gratis kurser med övningar i webbläsaren: elkonstruktion, WAGO, Beckhoff, Siemens, SCADA, robotik, Linux, cybersäkerhet och moln.', 'Free courses with practice in the browser: electrical design, WAGO, Beckhoff, Siemens, SCADA, robotics, Linux, cybersecurity and cloud.')),
 *((*c['slug'], None, course(c['key']), tuple(f'{x} | {y}' for x, y in zip(c['title'], ('Gratis kurs, Salman Yahya', 'Free course, Salman Yahya'))), c['short']) for c in COURSES),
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
<link rel="stylesheet" href="/css/site.css?v=12"><script src="/js/site.js?v=6" defer></script>{'<script src="/js/robot.js?v=1" defer></script>' if 'class="stage"' in body else ''}{'<script src="/js/rapid.js?v=2" defer></script><script src="/js/play.js?v=4" defer></script>' if 'data-play' in body else ''}{'<script src="/js/learn.js?v=4" defer></script>' if 'data-course' in body or 'class="ask"' in body else ''}{ld}</head>
<body><!--email_off--><a class="skip" href="#main">{e(('Hoppa till innehållet', 'Skip to content'))}</a>
<header class="top"><div class="wrap"><a class="brand" href="{url('', '')}">{MARK}Salman Yahya</a><button class="burger" type="button" aria-expanded="false" aria-controls="nav" data-open="{e(('Meny', 'Menu'))}" data-close="{e(('Stäng', 'Close'))}">{e(('Meny', 'Menu'))}</button><nav class="nav" id="nav" aria-label="{e(('Huvudmeny', 'Main menu'))}">{nav}<a class="lang" href="{other}" lang="{t(('en', 'sv'))}" hreflang="{t(('en', 'sv'))}">{t(('English', 'Svenska'))}</a></nav></div></header>
<main id="main">{body}</main>
<footer class="foot on-orange"><div class="wrap"><p>© 2026 Salman Yahya, {t(('Göteborg', 'Gothenburg'))}</p><a href="{LI}">LinkedIn</a><a href="{GH}">GitHub</a><a href="{other}" lang="{t(('en', 'sv'))}">{t(('English', 'Svenska'))}</a>{nord() if sv == 'larportal' or sv.startswith('kurs-') else ''}</div></footer><!--/email_off--></body></html>
'''
for L in (0, 1):
    for sv, en, idx, fn, title, desc in PAGES:
        p = OUT / ('en' if L else '') / f'{idx or (en if L else sv)}.html'
        p.write_text(page(sv, en, fn(), title, desc), encoding='utf-8', newline='\n')
(OUT / 'images/mark.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="-8 -8 80 80"><rect x="-8" y="-8" width="80" height="80" rx="14" fill="#0b2530"/><g fill="none" stroke="#fff" stroke-width="7.500" stroke-linecap="round" stroke-linejoin="round"><path d="M27 14H10v18h17v18H10M46 31 36 14M46 31 57 14M46 31v19"/></g><circle cx="46" cy="31" r="8" fill="#ff5b14"/></svg>', encoding='utf-8')
urls = [url(a, b, l) for a, b, *_ in PAGES for l in (0, 1)]
(OUT / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join(f'<url><loc>https://salmanyahya.com{u}</loc></url>' for u in urls) + '</urlset>', encoding='utf-8')
print('built', len(urls), 'pages')
