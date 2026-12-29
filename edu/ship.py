"""The ship project: M/S Nordvik gets a new automation system. build.py calls pages(b) and files(b, folder).
Text: content/ship/*.txt (the format of content/more, plus lines with @@). Signals, programs and alarms: static/ship-plc.js, so that the simulator, the lists and the pages always agree."""
import csv, io, json, pathlib, re, shutil, subprocess, zipfile
import mix
HERE = pathlib.Path(__file__).parent; SRC = HERE / 'content/ship'; b = None
D = json.loads(subprocess.run(['node', '-e', f"require({json.dumps(str(HERE / 'static/ship-plc.js'))});process.stdout.write(JSON.stringify(SHIP))"], capture_output=True, text=True, encoding='utf-8', check=True).stdout)
P = {p['id']: p for p in D['P']}; WAY = {'in': ('sensor', 'givare'), 'out': ('output', 'utgång'), 'op': ('order from SCADA', 'order från SCADA'), 'set': ('setpoint from SCADA', 'börvärde från SCADA'), 'net': ('from another PLC', 'från annan PLC'), 'st': ('status to SCADA', 'status till SCADA')}
sv = lambda: b.LG == 'sv'; _ = lambda e, s: s if sv() else e
YT = {   # id: title, channel, why (checked 2026-12-28: exist and may be shown on other pages)
 'YOUmE56WIww': ('Inside the Engine Control Room, 3D', 'HIMT', 'What stands in an engine control room and what it is for.', 'Vad som finns i ett maskinkontrollrum och vad det är till för.'),
 'RIGgiqBL0fQ': ('Engine Control Room', '', 'A walk through a control room on a real ship.', 'En rundtur i kontrollrummet på ett riktigt fartyg.'),
 'oM-_4q_RkWc': ('Engine Room Watchkeeping', '', 'What the engineer on watch looks at, and in what order.', 'Vad vakthavande maskinist tittar på, och i vilken ordning.'),
 'o16Q4GtHdcU': ('Controlled blackout on a ship', '', 'A planned blackout test. Watch the order in which things come back.', 'Ett planerat strömlöst prov. Se i vilken ordning allt kommer tillbaka.'),
 's3ZS6CWzCZk': ('Synchronising a ship’s generator', '', 'The same thing that PLC01 does, but by hand.', 'Samma sak som PLC01 gör, men för hand.'),
 'byUu31hsQ88': ('From dead ship to main engine start', '', 'The whole chain, from no power to a running engine.', 'Hela kedjan, från ingen kraft till en motor som går.'),
 'UfrKFJbHuk8': ('Emergency generator, simulator', 'HIMT', 'How the emergency generator starts and is tested.', 'Hur nödgeneratorn startar och provas.'),
 'pGtB7E4jBRc': ('ArchestrA 101, part 1', 'AVEVA Operations Control', 'The ideas behind objects, templates and the Galaxy.', 'Tankarna bakom objekt, mallar och Galaxy.'),
 '9oX1I4Rj3w4': ('Basic ArchestrA Galaxy', 'LearnSCADA', 'Someone creates a Galaxy from the beginning.', 'Någon skapar en Galaxy från början.'),
 'bvntIFicIlI': ('AVEVA Object Wizards', 'SolutionsPT', 'One template with choices instead of ten similar ones.', 'En mall med val i stället för tio liknande.'),
 'lNED_Om2F-0': ('TIA Portal, Kepware and System Platform, part 4', '', 'A tag travels from a Siemens PLC to System Platform.', 'En tagg går från en Siemens-PLC till System Platform.'),
 'N0GP-S3B2W0': ('Active Directory on Windows Server 2022', '', 'Installing the first domain controller with the mouse.', 'Installation av den första domänkontrollanten med musen.'),
 'qN1-b-PVvfU': ('The first domain controller with PowerShell', '', 'The same installation with commands.', 'Samma installation med kommandon.'),
 '95Wuk914lXA': ('TIA Selection Tool, migration', '', 'Choosing new Siemens hardware for an old station.', 'Att välja ny Siemens-hårdvara för en gammal station.'),
 '-cm5i-3B5dk': ('Siemens i-Device', '', 'Two PLCs that exchange signals over PROFINET.', 'Två PLC:er som utbyter signaler över PROFINET.')}
FILMS = {'blackout': ('Blackout and recovery', 'Strömlöst och återstart'), 'ring': ('Two cable breaks and a server that stops', 'Två kabelbrott och en server som stannar'), 'fire': ('Smoke on the vehicle deck', 'Rök på bildäck'), 'signal': ('The journey of a signal, from sensor to screen', 'En signals resa, från givare till skärm')}

# ---- drawings
E = lambda s: b.E(s)
def T(x, y, t, c='', a=''): return f'<text x="{x}" y="{y}"{f" class={c!r}" if c else ""}{f" text-anchor={a!r}" if a else ""}>{E(t)}</text>'.replace("'", '"')
def B(x, y, w, h, t='', s='', c='bx', r=5):
    dk = ' wt' if c == 'dk' else ''; y0 = y + h / 2 + (6 if not s else -3)
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" class="{c}"/>' + (T(x + w / 2, y0, t, 'h' + dk, 'middle') if t else '') + (T(x + w / 2, y0 + 20, s, 's' + dk, 'middle') if s else '')
def W(d, c=''): return f'<path class="ln {c}" d="{d}"/>'
def svg(w, h, body, label, cap='', pan=True): return f'<figure class="draw{" pan" if pan else ""}"{" tabindex=0" if pan else ""}><svg viewBox="0 0 {w} {h}" role="img" aria-label="{b.A(label)}">{body}</svg>' + (f'<figcaption>{b.inline(cap)}</figcaption>' if cap else '') + '</figure>'
def art(marks=True):
    """The ship from the side, cut open below the vehicle deck."""
    win = lambda x0, x1, y, s=17: ''.join(f'<rect x="{x}" y="{y}" width="9" height="8" rx="2"/>' for x in range(x0, x1, s)); rooms = [(150, 262), (262, 400), (400, 560), (560, 700), (700, 860), (860, 1010)]
    s = f'''<svg viewBox="0 0 1200 400" role="{'group' if marks else 'img'}" aria-label="{_('The ship from the side, with the places of the ten PLCs', 'Fartyget från sidan, med de tio PLC:ernas platser')}"><rect width="1200" height="400" fill="#c7d3d8"/><rect y="292" width="1200" height="108" fill="#8fa9b5"/><path d="M0 292q30-7 60 0t60 0 60 0 60 0 60 0 60 0 60 0 60 0 60 0 60 0 60 0 60 0 60 0 60 0 60 0 60 0 60 0 60 0 60 0 60 0" fill="none" stroke="#fff" stroke-width="3" opacity=".7"/>
<path d="M84 176V288Q92 344 150 348H1030Q1062 348 1072 328 1108 330 1116 314 1118 300 1092 292L1166 160 1120 172Z" fill="#0b2530"/><path d="M96 292H1090Q1112 300 1106 312 1096 320 1066 316 1056 338 1028 338H154Q106 336 96 292Z" fill="#7c3a22"/>
<path d="M118 176V128H1066L1098 172Z" fill="#f6f8f9"/><path d="M170 128V94H1010L1040 128Z" fill="#f6f8f9"/><path d="M250 94V62H960L984 94Z" fill="#f6f8f9"/><path d="M810 62V34H934L950 62Z" fill="#f6f8f9"/><path d="M820 40H938L945 54H820Z" fill="#0b2530"/><path d="M330 62L344 12H424L430 62Z" fill="#ff5b14"/><path d="M340 26H426L427 38H337Z" fill="#0b2530"/><path d="M870 34V8M858 16H882" stroke="#0b2530" stroke-width="4"/>
<g fill="#0b2530">{win(196, 1000, 106)}{win(276, 800, 74)}</g><g fill="none" stroke="#0b2530" stroke-width="2" opacity=".35"><path d="M118 128H1066M170 94H1010"/></g><g fill="#ff5b14"><rect x="500" y="134" width="46" height="13" rx="6"/><rect x="580" y="134" width="46" height="13" rx="6"/><rect x="660" y="134" width="46" height="13" rx="6"/></g>
<rect x="118" y="182" width="960" height="42" rx="3" fill="#dfe6e9"/><g fill="#5b6f78">{''.join(f'<path d="M{x} 218v-22h62v8h14l8 14z"/><circle cx="{x + 16}" cy="219" r="5"/><circle cx="{x + 66}" cy="219" r="5"/>' for x in (150, 262, 374, 640, 752, 1240) if x < 1100)}</g>
{''.join(f'<rect x="{x}" y="234" width="{y - x - 5}" height="92" rx="3" fill="#dfe6e9"/>' for x, y in rooms)}<g fill="none" stroke="#0b2530" stroke-width="4"><path d="M84 300h34M112 280v40"/><path d="M1078 176L1132 166"/></g><path d="M88 224V184" stroke="#ff5b14" stroke-width="7"/><path d="M84 312q-22-14 0-28 22 14 0 28z" fill="#0b2530"/></svg>'''
    if not marks: return s
    at = {1: (596, 262, 'power'), 10: (596, 302, 'fluid'), 2: (452, 262, 'prop'), 3: (452, 302, 'prop'), 5: (302, 262, 'fluid'), 4: (302, 302, 'fluid'), 6: (926, 282, 'bilge'), 7: (540, 203, 'deck'), 8: (884, 77, 'deck'), 9: (1010, 203, 'deck')}
    return s.replace('</svg>', ''.join(f'<g class="mk" data-mk="PLC{n:02}" data-go="{g}" tabindex="0" role="button" aria-label="PLC{n:02} {E(P[f"PLC{n:02}"]["name"][sv()])}"><rect x="{x}" y="{y - 17}" width="54" height="36" rx="5"/><text x="{x + 27}" y="{y + 10}" text-anchor="middle">{n}</text></g>' for n, (x, y, g) in at.items()) + '</svg>')
def d_layers():
    L = [(_('Shore', 'Land'), _('support, reports', 'support, rapporter')), (_('DMZ', 'DMZ'), _('jump server, copy of the historian', 'hoppserver, kopia av historiken')), (_('Operation', 'Drift'), _('AVEVA servers, historian, domain', 'AVEVA-servrar, historik, domän')), (_('Control', 'Styrning'), _('ten PLCs in a ring', 'tio PLC:er i en ring')), (_('Process', 'Process'), _('sensors, valves, motors', 'givare, ventiler, motorer'))]
    s = ''
    for i, (t, u) in enumerate(L):
        y = 14 + i * 84; s += B(20, y, 300, 60, t, u, 'dk' if i == 3 else 'bx'); s += W(f'M170 {y + 60}V{y + 84}') if i < 4 else ''
        s += B(400, y, 440, 60, '', '', 'bx') + T(620, y + 36, _(('only when the captain or chief engineer has said yes', 'nothing passes straight through', 'its own network and its own rooms', 'controls on its own if everything above is gone', 'can be operated by hand on site'), ('bara när befälhavaren eller tekniske chefen sagt ja', 'inget passerar rakt igenom', 'eget nät och egna utrymmen', 'styr på egen hand om allt ovanför är borta', 'går att manövrera för hand på plats'))[i], '', 'middle')
    for y in (86, 170): s += f'<path class="ln or" d="M90 {y}H250"/>'
    return svg(860, 430, s, _('Five layers from the process to shore', 'Fem lager från processen till land'), _('Every orange line is a firewall. Traffic is allowed one by one, and nothing goes straight from shore to a PLC.', 'Varje orange linje är en brandvägg. Trafik tillåts en och en, och inget går direkt från land till en PLC.'))
def d_signal():
    n = [(_('Sensor', 'Givare'), '4–20 mA'), (_('Input card', 'Ingångskort'), _('a number', 'ett tal')), ('PLC', _('bar, alarm', 'bar, larm')), (_('Server', 'Server'), _('tag, history', 'tagg, historik')), (_('Screen', 'Skärm'), _('what you see', 'det du ser'))]
    return svg(860, 130, ''.join(B(10 + i * 172, 30, 140, 70, *x, c='dk' if i == 2 else 'bx') + (W(f'M{150 + i * 172} 65h32') if i < 4 else '') for i, x in enumerate(n)), _('The way of a signal', 'En signals väg'), _('A fault in any box gives a wrong picture. When you search for a fault, you measure in the middle first.', 'Ett fel i vilken ruta som helst ger en felaktig bild. När du felsöker mäter du i mitten först.'))
def d_servers():
    s = ''
    for i, (room, y) in enumerate(((_('Server room A, aft', 'Serverrum A, akter'), 10), (_('Server room B, forward', 'Serverrum B, för'), 214))):
        v = [('DC1', _('domain, DNS', 'domän, DNS')), ('SP-A', _('AVEVA, in use', 'AVEVA, i drift')), ('HIST', _('Historian, SQL', 'Historian, SQL'))] if not i else [('DC2', _('domain, DNS', 'domän, DNS')), ('SP-B', _('AVEVA, standby', 'AVEVA, reserv')), ('ENG', _('Galaxy, tools', 'Galaxy, verktyg'))]
        s += f'<rect x="10" y="{y}" width="840" height="150" rx="6" class="bx" style="fill:none"/>' + T(28, y + 30, room, 'h') + T(832, y + 30, f'{_("host", "värd")} VM-{"AB"[i]}', 's', 'end') + ''.join(B(28 + k * 272, y + 50, 250, 76, a, c, 'dk' if k == 1 else 'bx') for k, (a, c) in enumerate(v))
    return svg(860, 374, s + '<path class="ln or" d="M425 136V264"/>' + T(440, 194, _('own cable for the redundancy', 'egen kabel för redundansen'), 's'), _('Two hosts in two rooms', 'Två värdar i två rum'), _('Two physical servers with three virtual machines each. If one room is lost, the other can run the ship.', 'Två fysiska servrar med tre virtuella maskiner var. Om det ena rummet går förlorat kan det andra köra fartyget.'))
def d_cabinet():
    r = [('24 V A', _('from UPS', 'från UPS')), ('24 V B', _('from battery', 'från batteri')), ('PLC', ''), ('DI', ''), ('DO', ''), ('AI', ''), ('AO', '')]; s = B(10, 10, 840, 300, c='bx') + W('M40 70H820M40 196H820'); x = 40
    for i, (a, c) in enumerate(r): w = 130 if i < 2 else 94; s += B(x, 36, w, 80, a, c, 'dk' if i == 2 else 'bx'); x += w + 14
    s += ''.join(f'<rect x="{44 + k * 22}" y="172" width="16" height="48" rx="2" class="bx"/>' for k in range(35)) + T(40, 250, _('Terminals with the same numbers as in the drawing', 'Plintar med samma nummer som i ritningen'), 's') + T(40, 284, _('Cable screens and earth at the bottom, cables with marks at both ends', 'Kabelskärmar och jord längst ner, kablar märkta i båda ändar'), 's')
    return svg(860, 320, s, _('A PLC cabinet from the front', 'Ett PLC-skåp framifrån'), _('Two independent supplies, the PLC, the cards and the terminals. Keep about a fifth of the space free.', 'Två oberoende matningar, PLC, kort och plintar. Lämna ungefär en femtedel av platsen ledig.'))
def d_plan():
    R = [(_('Survey and design', 'Inventering och konstruktion'), 0, 18), (_('Programs and SCADA', 'Program och SCADA'), 14, 34), (_('FAT ashore', 'FAT i land'), 34, 38), (_('Cables and cabinets, ship in service', 'Kablar och skåp, fartyget i trafik'), 26, 42), (_('Dry dock: switch over', 'Torrdocka: omkoppling'), 42, 45), (_('Harbour and sea trials', 'Hamn- och sjöprov'), 45, 46), (_('Support and handover', 'Stöd och överlämning'), 46, 52)]; X = lambda w: 330 + w * 10
    s = ''.join(f'<path d="M{X(w)} 30V{40 + len(R) * 42}" stroke="var(--line)" fill="none"/>' + T(X(w), 22, f'{_("week", "vecka")} {w}', 's', 'middle') for w in (0, 13, 26, 39, 52)) + ''.join(T(10, 64 + i * 42, n) + f'<rect x="{X(a)}" y="{44 + i * 42}" width="{(z - a) * 10}" height="28" rx="4" fill="var(--{"orange" if i == 4 else "ink"})"/>' for i, (n, a, z) in enumerate(R))
    return svg(890, 340, s, _('Time plan for a year', 'Tidplan för ett år'), _('An example. The orange bar is the only time the ship stands still, and that is what everything else is planned around.', 'Ett exempel. Den orange stapeln är den enda tiden fartyget står stilla, och det är den allt annat planeras runt.'))
def d_v():
    a = [(_('Needs', 'Behov'), 20, 20), (_('Requirements', 'Krav'), 90, 92), (_('Design', 'Konstruktion'), 160, 164), (_('Program', 'Program'), 345, 236), (_('Own tests', 'Egna tester'), 530, 164), ('FAT', 600, 92), (_('SAT, sea trial', 'SAT, sjöprov'), 670, 20)]
    return svg(860, 300, ''.join(B(x, y, 170, 48, n, c='dk' if i == 3 else 'bx') for i, (n, x, y) in enumerate(a)) + ''.join(W(d, 'ds') for d in ('M190 44H670', 'M260 116H600', 'M330 188H530')) + W('M105 68V92M175 140V164M260 212V260H345M515 260H610V212M680 164V140M755 92V68'), _('The V-model', 'V-modellen'), _('What you write on the left is what you test on the right. A requirement that cannot be tested is not finished.', 'Det du skriver till vänster är det du provar till höger. Ett krav som inte går att prova är inte färdigt.'))
def d_galaxy():
    tr = [(10, 10, 'Galaxy Nordvik', 'dk'), (60, 72, _('Area: Power', 'Area: Kraft'), 'bx'), (60, 134, _('Area: Propulsion', 'Area: Framdrift'), 'bx'), (60, 196, _('Area: Cooling', 'Area: Kylning'), 'bx'), (110, 258, 'SeaPump_1  ($Pump)', 'bx'), (110, 320, 'SeaPump_2  ($Pump)', 'bx')]
    s = ''.join(B(x, y, 270, 46, t, c=c) for x, y, t, c in tr) + W('M34 56V219M34 95H60M34 157H60M34 219H60M84 242V343M84 281H110M84 343H110') + B(530, 40, 300, 60, '$Pump', _('template, made once', 'mall, görs en gång'), 'dk') + B(500, 160, 160, 60, '$Pump_VSD', _('with speed', 'med varvtal')) + B(690, 160, 160, 60, '$Pump_DOL', _('direct start', 'direktstart')) + W('M620 100V160M770 100V160M690 220V343H380M690 281H380') + T(400, 332, _('instances', 'instanser'), 's')
    return svg(860, 380, s, _('Areas, templates and instances', 'Areor, mallar och instanser'), _('Change the template once and all pumps on the ship get the change. That is the reason for the whole model.', 'Ändra mallen en gång så får alla pumpar på fartyget ändringen. Det är hela skälet till modellen.'))
DRAW = {'layers': d_layers, 'signal': d_signal, 'servers': d_servers, 'cabinet': d_cabinet, 'plan': d_plan, 'v': d_v, 'galaxy': d_galaxy}

# ---- lists made from the signals
MOD = {('in', 'BOOL'): 'DI', ('in', 'REAL'): 'AI', ('in', 'INT'): 'AI', ('out', 'BOOL'): 'DO', ('out', 'REAL'): 'AO'}
def table(head, rows): return '<div class="tbl io" tabindex="0"><table><thead><tr>' + ''.join(f'<th scope="col">{h}</th>' for h in head) + '</tr></thead><tbody>' + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows) + '</tbody></table></div>'
def signals(p):
    n = {}
    for s in p['io']:
        m = MOD.get((s[2], s[1])); n[m] = n.get(m, -1) + 1; yield [s[0], s[1], WAY[s[2]][sv()], s[3 + sv()], s[5] if len(s) > 5 and s[5] else '', f'{m}{n[m] // 16 + 1}.{n[m] % 16}' if m else _('network', 'nätverk')]
def io_table(i): return table(_(('Signal', 'Type', 'Way', 'Meaning', 'Unit', 'Channel'), ('Signal', 'Typ', 'Väg', 'Betydelse', 'Enhet', 'Kanal')), [[f'<code>{E(r[0])}</code>', r[1], *map(E, r[2:])] for r in signals(P[i])])
def words(code): return '\n'.join(re.sub(r'^(.*?// )(.*) ¦ (.*)$', lambda m: m[1] + m[2 + sv()], l) for l in code.split('\n'))
def st_file(p):
    g = lambda k, w: f'{k}\n' + ''.join(f'  {s[0]} : {s[1]};   // {s[3 + sv()]}{", " + s[5] if len(s) > 5 and s[5] else ""}\n' for s in p['io'] if s[2] in w) + 'END_VAR\n'
    return f'// M/S Nordvik, {p["id"]}: {p["name"][sv()]}. {_("Training project, not for a real ship.", "Övningsprojekt, inte för ett riktigt fartyg.")}\nFUNCTION_BLOCK FB_{p["id"]}\n' + g('VAR_INPUT', ('in', 'op', 'set', 'net')) + g('VAR_OUTPUT', ('out', 'st')) + words(p['code']) + '\nEND_FUNCTION_BLOCK\n'
def alarm_rows(): return [[D['P'][a[0]]['id'], a[1], str(a[2]) if isinstance(a[2], str) else 'TRUE', a[3], a[4 + sv()], a[6 + sv()]] for a in D['A']]
IP = [('SW1–SW6', '10.20.99.11–16', 'VLAN 99', 'ring switches', 'ringswitchar'), *[(f'PLC{i:02}', f'10.20.10.{10 + i}', 'VLAN 10', P[f'PLC{i:02}']['name'][0], P[f'PLC{i:02}']['name'][1]) for i in range(1, 11)], ('DC1, DC2', '10.20.20.11, .12', 'VLAN 20', 'domain, DNS, time', 'domän, DNS, tid'), ('SP-A, SP-B', '10.20.20.21, .22', 'VLAN 20', 'AVEVA application servers', 'AVEVA applikationsservrar'), ('SP-A, SP-B', '192.168.50.1, .2', '', 'cable between the servers for the redundancy', 'kabel mellan servrarna för redundansen'), ('HIST', '10.20.20.31', 'VLAN 20', 'Historian and SQL Server', 'Historian och SQL Server'), ('ENG', '10.20.20.41', 'VLAN 20', 'Galaxy Repository and engineering', 'Galaxy Repository och konstruktion'), ('OWS1–OWS4', '10.20.30.11–14', 'VLAN 30', 'operator stations', 'operatörsstationer'), ('JUMP', '10.20.40.11', 'VLAN 40', 'jump server in the DMZ', 'hoppserver i DMZ'), ('HIST2', '10.20.40.12', 'VLAN 40', 'copy of the historian for the office', 'kopia av historiken för kontoret'), ('FW1', '10.20.x.1', '', 'firewall, gateway of every VLAN', 'brandvägg, gateway i alla VLAN')]
def plc(i):
    p = P[i]; o = {'power': 1}; url = '/ship-simulator'
    return table(('', ''), [[_('Place', 'Plats'), E(p['place'][sv()])], [_('Type', 'Typ'), {'redundant pair': _('redundant pair', 'redundant par'), 'standard': _('standard', 'standard'), 'fail-safe': _('fail-safe (F-CPU)', 'felsäker (F-CPU)')}[p['cpu']]], [_('Category', 'Kategori'), p['cat']], [_('Signals', 'Signaler'), len(p['io'])]]).replace('<thead><tr><th scope="col"></th><th scope="col"></th></tr></thead>', '') + f'<h3>{_("Signals", "Signaler")}</h3>' + io_table(i)
def code(i): return f'<h3>{_("The whole program", "Hela programmet")}</h3><div class="snipw wprog"><pre class="snip" tabindex="0">{b.tint(words(P[i]["code"]))}</pre><button type="button" class="copy">{_("Copy", "Kopiera")}</button></div><p>{_("The same program runs in the simulator. Open <b>PLC programs</b> there, change a line and load it.", "Samma program körs i simulatorn. Öppna <b>PLC-program</b> där, ändra en rad och ladda.")} <a href="/ship-simulator">{_("Go to the simulator", "Till simulatorn")}</a></p>'
def film(n): return f'<figure class="film"><video controls preload="none" playsinline poster="/shipfiles/film-{n}-{b.LG}.jpg" width="1280" height="720"><source src="/shipfiles/film-{n}-{b.LG}.mp4" type="video/mp4"></video><figcaption>{FILMS[n][sv()]}. {_("Text in the picture, no sound.", "Text i bilden, inget ljud.")}</figcaption></figure>'
def tube(ids): return '<ul class="yt">' + ''.join(f'<li><b lang="en">{E(YT[i][0])}</b><span>{YT[i][2 + sv()]}{f" ({YT[i][1]})" if YT[i][1] else ""}</span><button type="button" class="play" data-id="{i}" data-title="{b.A(YT[i][0])}">{_("Play from YouTube", "Spela från YouTube")}</button><a href="https://www.youtube.com/watch?v={i}" rel="noopener">{_("Open on YouTube", "Öppna på YouTube")}</a></li>' for i in ids) + '</ul>'
def shot(n, cap): return f'<figure class="film"><img src="/shipfiles/scada-{n}-{b.LG}.webp" width="1200" height="750" loading="lazy" alt="{b.A(cap)}" style="width:100%;height:auto;border-radius:6px"><figcaption>{E(cap)}</figcaption></figure>'
DL = [('io-list', 'csv', 'I/O list, all signals', 'I/O-lista, alla signaler'), ('alarms', 'csv', 'Alarm list with actions', 'Larmlista med åtgärder'), ('ip-plan', 'csv', 'Address plan', 'Adressplan'), ('plc-programs', 'zip', 'Ten PLC programs in Structured Text', 'Tio PLC-program i Structured Text'), ('protocols', 'docx', 'Forms: survey, risk, FAT, SAT, sea trial, change', 'Blanketter: inventering, risk, FAT, SAT, sjöprov, ändring'), ('windows-scripts', 'zip', 'PowerShell scripts for the Windows servers', 'PowerShell-skript för Windows-servrarna')]
def downloads(only=None): return '<div class="dl">' + ''.join(f'<a href="/shipfiles/nordvik-{n}-{b.LG}.{x}" download>{_(en, s)}<small>{x.upper()}</small></a>' for n, x, en, s in DL if not only or n in only) + '</div>'
def special(l, where):
    k, __, r = l[2:].partition(' ')
    if k == 'draw': return DRAW[r]()
    if k == 'plc': return plc(r)
    if k == 'code': return code(r)
    if k == 'io': return io_table(r)
    if k == 'film': return film(r)
    if k == 'yt': return tube(r.split())
    if k == 'dl': return downloads(r.split() or None)
    if k == 'shot': n, __, c = r.partition(' '); return shot(n, c)
    if k == 'art': return f'<div class="shipart film">{art(False)}</div>'
    if k == 'alarms': return table(_(('PLC', 'Signal', 'Limit', 'Priority', 'Text', 'What to do'), ('PLC', 'Signal', 'Gräns', 'Prioritet', 'Text', 'Åtgärd')), [[*map(E, map(str, r))] for r in alarm_rows() if r[0] in ('PLC01', 'PLC05', 'PLC06', 'PLC08')])
    if k == 'ip': return table(_(('Name', 'Address', 'Network', 'What'), ('Namn', 'Adress', 'Nät', 'Vad')), [[E(r[0]), f'<code>{r[1]}</code>', r[2], E(r[3 + sv()])] for r in IP])
    if k == 'ps': return f'<div class="snipw wprog"><pre class="snip" tabindex="0">{b.tint((SRC / "windows" / r).read_text(encoding="utf-8").strip())}</pre><button type="button" class="copy">{_("Copy", "Kopiera")}</button></div>'
    if k == 'refs': return '<ul class="refs">' + ''.join(f'<li><a href="{u}" rel="noopener" lang="en">{E(t)}</a><span>{E(_(e, s))}</span></li>' for u, t, e, s in REFS) + '</ul>'
    if k == 'tubes': return tube(YT)
    raise ValueError((where, l))
REFS = [tuple(x.split(' | ')) for x in (SRC / 'references.txt').read_text(encoding='utf-8').strip().split('\n')] if (SRC / 'references.txt').is_file() else []

# ---- pages
def load():
    out = []; mod = ''
    for f in sorted(SRC.glob('[0-9]*.txt')):
        for blk in re.split(r'^(?=## |\+\+\+ )', mix.expand(f.read_text(encoding='utf-8').strip('\n'), sv()), flags=re.M):
            if not blk.strip(): continue
            h, __, body = blk.partition('\n')
            if h.startswith('+++ '): mod = h[4:]; continue
            slug, title, m = [s.strip() for s in h[3:].split('|')]; htm = ''; n = 0
            for part in re.split(r'^(@@.*)$', body, flags=re.M):
                if part.startswith('@@'): htm += special(part, slug); continue
                r, __ = b.render(part, f'ship/{slug}', f'{slug}-{n}-'); n += 1; htm += r
            out.append(dict(slug=slug, title=title, min=m, mod=mod, text=body, html=htm, id=b.ident(slug), url=b.P('/' + slug)))
    ids = [x['id'] for x in out]; assert len(ids) == len(set(ids)), 'two ship lessons share an id'; return out
def still(): return re.sub(chr(32)+"(?:data-go|data-mk|tabindex|role|aria-label)=\"[^\"]*\"(?=[^<]*><rect|[^<]*><rect)", "", art())   # the drawing with numbers but without buttons
def search():   # for the search on the home page, after pages()
    t = _('Ship project', 'Fartygsprojektet'); h = b.host('automation')
    return [[x['title'], t, h + x['url'], ' '.join(sorted(set(re.findall(r'[^\W\d_][\w-]{3,}', re.sub(r'~~~.*?~~~|^@@.*$', ' ', x['text'], flags=re.S | re.M).lower()))))[:900]] for x in X] + [[_('Ship simulator', 'Fartygssimulator'), t, h + b.P('/ship-simulator'), 'plc scada aveva blackout generator']]
def teaser(build):   # for the course page and the home page
    global b; b = build; u = b.host('automation') + b.P('/ship')
    return f'<section class="wrap shipad"><div><h2 class="sub">{_("Big project: a ship gets a new control system", "Stort projekt: ett fartyg får nytt styrsystem")}</h2><p class="lead">{_("Ten PLCs, AVEVA SCADA, Windows servers and a ship that you can run in the browser. 33 steps, from the first visit on board to the sea trial.", "Tio PLC:er, AVEVA SCADA, Windows-servrar och ett fartyg som du kan köra i webbläsaren. 33 steg, från första besöket ombord till sjöprovet.")}</p><div class="acts"><a class="btn" href="{u}">{_("Go to the ship project", "Till fartygsprojektet")}</a><a class="go" href="{u}-simulator">{_("Try the simulator", "Prova simulatorn")}</a></div></div><div class="shipart" aria-hidden="true">{still()}</div></section>'
def pages(build):
    global b, X; b = build; X = load(); host = b.host('automation'); css = f'<link rel="stylesheet" href="/case.css?v={b.VER}"><link rel="stylesheet" href="/ship.css?v={b.VER}">'; N = _(' | Ship project', ' | Fartygsprojektet'); mods = list(dict.fromkeys(x['mod'] for x in X))
    case = f'<p class="casenote">{_("M/S Nordvik is made up. The project is like those on the large ferries in Scandinavia, but it is not connected to any shipping company, and all numbers are chosen for teaching. Real work on a ship follows the class society, the flag state, the manufacturers and the safety rules on board.", "M/S Nordvik är påhittad. Projektet liknar dem på de stora färjorna i Skandinavien, men har ingen koppling till något rederi, och alla siffror är valda för undervisning. Riktigt arbete ombord följer klassningssällskapet, flaggstaten, tillverkarna och säkerhetsreglerna på fartyget.")}</p>'
    bar = f'<div class="pbar" data-bar="ship" data-ids="{".".join(x["id"] for x in X)}"><b><i></i></b><span data-zero="{len(X)} {_("steps", "steg")}">{len(X)} {_("steps", "steg")}</span></div>'; lst = json.dumps([[x['id'], x['url'], x['title']] for x in X])
    li = lambda x: f'<li><a href="{x["url"]}" data-done="ship:{x["id"]}"><span class="tick" aria-hidden="true"></span><span class="nm">{b.soft(x["title"])}</span><span class="mn">{x["min"]} min</span><span class="sr"></span></a></li>'
    goal = (SRC / 'phases.txt').read_text(encoding='utf-8').strip().split('\n'); goal = [g.split(' ¦ ')[sv()] for g in goal]; assert len(goal) == len(mods), (len(goal), mods)
    lv = ''.join(f'<section class="lvl" id="phase-{i + 1}"><div class="lvl-h"><h2>{E(m)}</h2><p>{b.inline(goal[i])}</p></div><div><ol class="rows">{"".join(li(x) for x in X if x["mod"] == m)}</ol></div></section>' for i, m in enumerate(mods))
    can = _(('Survey an old system and write an I/O list', 'Program ten PLCs that share the work on a ship', 'Plan Windows servers, a domain and AVEVA System Platform', 'Draw a network that survives a broken cable', 'Test with FAT, SAT and sea trial, and switch over without risk'), ('Inventera ett gammalt system och skriva en I/O-lista', 'Programmera tio PLC:er som delar på arbetet ombord', 'Planera Windows-servrar, domän och AVEVA System Platform', 'Rita ett nät som överlever ett kabelbrott', 'Prova med FAT, SAT och sjöprov, och koppla om utan risk'))
    home = f'''{css}<header class="wrap chead"><div><h1>{_("Give a ship a new automation system", "Ge ett fartyg ett nytt automations&shy;system")}</h1><p class="lead">{_("A ferry has a control system that is too old to repair. You take the project from the first visit on board to the sea trial: ten PLCs, AVEVA SCADA, Windows servers and network.", "En färja har ett styrsystem som är för gammalt att laga. Du tar projektet från första besöket ombord till sjöprovet: tio PLC:er, AVEVA SCADA, Windows-servrar och nätverk.")}</p><div class="acts"><a class="btn" href="{X[0]["url"]}" data-resume="ship" data-list="{b.A(lst)}">{_("Start the project", "Börja projektet")}</a><a class="go" href="/ship-simulator">{_("Try the simulator", "Prova simulatorn")}</a></div>{bar}</div><div class="can"><h2>{_("After the project you can", "Efter projektet kan du")}</h2><ul class="li">{"".join(f"<li>{c}</li>" for c in can)}</ul></div></header>
<section class="wrap"><div class="shipart">{still()}</div><p class="muted" style="margin-top:.8rem">{_("The numbers show where the ten PLCs sit.", "Siffrorna visar var de tio PLC:erna sitter.")}</p>{case}</section>
<div class="wrap lvls">{lv}</div>
<section class="sec wrap"><h2 class="sub">{_("Watch the ship at work", "Se fartyget arbeta")}</h2>{film("blackout")}</section>
<section class="sec wrap"><h2 class="sub">{_("Files to work with", "Filer att arbeta med")}</h2>{downloads()}<div class="acts"><a class="go" href="/ship-references">{_("All films, sources and files", "Alla filmer, källor och filer")}</a></div></section>'''
    sim = f'''{css}<header class="wrap phead"><h1>{_("Ship simulator", "Fartygs&shy;simulator")}</h1><p class="lead">{_("You are in the engine control room of M/S Nordvik. The ten PLC programs from the project run here for real, in your browser. Choose a task, or make a fault and see what happens.", "Du är i maskinkontrollrummet på M/S Nordvik. Projektets tio PLC-program körs här på riktigt, i din webbläsare. Välj en uppgift, eller gör ett fel och se vad som händer.")}</p></header><div class="shipwide"><div class="hmi"><template>{art()}</template><noscript><p>{_("The simulator needs JavaScript.", "Simulatorn behöver JavaScript.")}</p></noscript></div><p class="muted tm">{_("The ship is simplified and faster than a real one. Minutes have become seconds. The screens are our own drawings and are not taken from AVEVA.", "Fartyget är förenklat och snabbare än ett riktigt. Minuter har blivit sekunder. Bilderna är egna ritningar och är inte hämtade från AVEVA.")} <a href="/ship">{_("Back to the project", "Till projektet")}</a></p></div>'''
    ref = f'''{css}<header class="wrap phead"><h1>{_("Films, sources and files", "Filmer, källor och filer")}</h1><p class="lead">{_("Everything around the ship project in one place.", "Allt runt fartygsprojektet på ett ställe.")}</p></header><div class="wrap lvls"><section class="lvl"><div class="lvl-h"><h2>{_("Files", "Filer")}</h2><p>{_("Made from the same signals as the simulator, so that they agree.", "Gjorda från samma signaler som simulatorn, så att allt stämmer.")}</p></div>{downloads()}</section><section class="lvl"><div class="lvl-h"><h2>{_("Our films", "Våra filmer")}</h2><p>{_("Recorded in the simulator.", "Inspelade i simulatorn.")}</p></div><div>{"".join(map(film, FILMS))}</div></section><section class="lvl"><div class="lvl-h"><h2>{_("Films by others", "Filmer av andra")}</h2><p>{_("Nothing is fetched from YouTube before you press Play. The films belong to those who made them.", "Inget hämtas från YouTube förrän du trycker på Spela. Filmerna tillhör dem som gjort dem.")}</p></div>{tube(YT)}</section><section class="lvl"><div class="lvl-h"><h2>{_("Sources", "Källor")}</h2><p>{_("Read the original before you use a rule in a real project. Rules and versions change.", "Läs originalet innan du använder en regel i ett riktigt projekt. Regler och versioner ändras.")}</p></div>{special("@@refs", "ref")}</section></div><p class="wrap" style="padding-bottom:4rem"><a class="go" href="/ship">{_("Back to the project", "Till projektet")}</a></p>'''
    P_ = lambda path, t, d, body, sc, data='data-course="ship"': b.page(host, path, t, d, body, 'courses', data, sc)
    out = {b.P('/ship'): P_(b.P('/ship'), _('Ship project: PLC, AVEVA SCADA and Windows Server', 'Fartygsprojekt: PLC, AVEVA SCADA och Windows Server'), _('Replace the automation system of a ferry, step by step: ten PLCs, AVEVA SCADA, Windows Server, network, tests. With a simulator in the browser.', 'Byt automationssystem på en färja, steg för steg: tio PLC:er, AVEVA SCADA, Windows Server, nätverk och prov. Med simulator i webbläsaren.'), home, ['edu.js']),
           b.P('/ship-simulator'): P_(b.P('/ship-simulator'), _('Ship simulator: ten PLCs and SCADA', 'Fartygssimulator: tio PLC:er och SCADA') + N, _('Run a ferry from the engine control room. Ten real PLC programs, SCADA screens, alarms and eight training tasks.', 'Kör en färja från maskinkontrollrummet. Tio riktiga PLC-program, SCADA-bilder, larm och åtta övningar.'), sim, ['ship-plc.js', 'plc.js', 'ship.js', 'ship-ui.js', 'edu.js']),
           b.P('/ship-references'): P_(b.P('/ship-references'), _('Films, sources and files', 'Filmer, källor och filer') + N, _('Videos, rules, manuals and files to download for the ship project.', 'Filmer, regler, manualer och filer att ladda ner till fartygsprojektet.'), ref, ['edu.js', 'yt.js'])}
    for i, x in enumerate(X):
        side = f'<nav class="toc" aria-label="{_("Steps in the project", "Stegen i projektet")}"><ol>' + ''.join((f'<li class="tmo">{E(m)}</li>' + ''.join(f'<li><a href="{y["url"]}" data-done="ship:{y["id"]}"{" aria-current=page" if y is x else ""}>{E(y["title"])}<span class="sr"></span></a></li>' for y in X if y['mod'] == m)) if m == x['mod'] else f'<li><a class="tmo" href="{next(y for y in X if y["mod"] == m)["url"]}">{E(m)}</a></li>' for m in mods) + f'<li><a class="tmo" href="/ship-simulator">{_("Simulator", "Simulator")}</a></li></ol></nav>'
        nxt = (X[i + 1]['url'], X[i + 1]['title']) if i + 1 < len(X) else ('/ship-references', _('Films, sources and files', 'Filmer, källor och filer')); prev = X[i - 1] if i else None
        body = f'''{css}<div class="wrap course learn">{side}<article class="lessons"><header class="lhead"><nav class="crumb" aria-label="{_("Where you are", "Du är här")}"><a href="{b.HUB}/">{_("Education", "Utbildning")}</a><a href="/">{_("Automation", "Automation")}</a><a href="/ship">{_("Ship project", "Fartygsprojekt")}</a></nav><h1>{b.soft(x['title'])}</h1><p class="muted">{_("About", "Ungefär")} {x['min']} {_("minutes", "minuter")}.</p></header><div class="les">{x['html']}</div>
<p class="ended" role="status" hidden>{_("You have finished this step", "Du är klar med steget")}.</p><p class="next">{_("Next", "Nästa")}<a href="{nxt[0]}">{E(nxt[1])}</a></p><div class="lfoot">{f'<a class="go" href="{prev["url"]}">{_("Back", "Tillbaka")}: {E(prev["title"])}</a>' if prev else ''}<button type="button" class="skipit">{_("I already know this", "Jag kan redan det här")}</button></div><p class="muted tm">{_("A training project with a made-up ship. Product names belong to their companies. On a real ship the class rules, the manufacturer’s instructions and the safety rules on board apply.", "Ett övningsprojekt med ett påhittat fartyg. Produktnamnen tillhör respektive företag. På ett riktigt fartyg gäller klassens regler, tillverkarens anvisningar och säkerhetsreglerna ombord.")}</p></article></div>'''
        first = next(l for l in x['text'].split('\n') if l and l[0] not in '@|#>-~?'); d = re.sub(r'[`*]|\[|\]\([^)]*\)', '', first); d = d[:155].rsplit(' ', 1)[0] + ' …' if len(d) > 158 else d
        out[x['url']] = P_(x['url'], x['title'] + N, d, body, b.scripts(x['html']) + (['yt.js'] if 'class="yt"' in x['html'] else []), f'data-course="ship" data-id="{x["id"]}"')
    return out
FILES = {}   # both languages, filled by gather()
def docx(title, parts):
    """A small Word file with headings, text and tables, without any library."""
    e = lambda s: b.E(s); run = lambda s, x='': f'<w:r><w:rPr><w:rFonts w:ascii="Arial" w:hAnsi="Arial" w:cs="Arial"/>{x}</w:rPr><w:t xml:space="preserve">{e(s)}</w:t></w:r>'; par = lambda s, st='', x='': f'<w:p><w:pPr>{f"<w:pStyle w:val={chr(34)}{st}{chr(34)}/>" if st else ""}<w:spacing w:after="100"/></w:pPr>{run(s, x)}</w:p>'; body = par(title, 'Title', '<w:b/><w:sz w:val="40"/>')
    for k, v in parts:
        if k == 'h': body += par(v, 'Heading1', '<w:b/><w:sz w:val="28"/>')
        elif k == 'p': body += par(v, '', '<w:sz w:val="20"/>')
        else:
            n = len(v[0]); w = v[-1] if isinstance(v[-1], tuple) else None; rows = v[:-1] if w else v; w = w or (9600 // n,) * n
            body += '<w:tbl><w:tblPr><w:tblW w:w="9600" w:type="dxa"/><w:tblBorders>' + ''.join(f'<w:{q} w:val="single" w:sz="4" w:color="7D949E"/>' for q in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV')) + '</w:tblBorders><w:tblLayout w:type="fixed"/></w:tblPr><w:tblGrid>' + ''.join(f'<w:gridCol w:w="{q}"/>' for q in w) + '</w:tblGrid>' + ''.join('<w:tr><w:trPr><w:cantSplit/>' + ('<w:tblHeader/>' if i == 0 else '') + '</w:trPr>' + ''.join(f'<w:tc><w:tcPr><w:tcW w:w="{w[j]}" w:type="dxa"/>' + ('<w:shd w:val="clear" w:fill="E4E9EB"/>' if i == 0 else '') + f'</w:tcPr>{par(c, "", "<w:sz w:val=" + chr(34) + "18" + chr(34) + "/>" if i else "<w:b/><w:sz w:val=" + chr(34) + "18" + chr(34) + "/>")}</w:tc>' for j, c in enumerate(r)) + '</w:tr>' for i, r in enumerate(rows)) + '</w:tbl><w:p/>'
    ns = 'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"'; st = ''.join(f'<w:style w:type="paragraph" w:styleId="{i}"><w:name w:val="{n}"/><w:qFormat/>{f"<w:pPr><w:keepNext/><w:outlineLvl w:val={chr(34)}0{chr(34)}/></w:pPr>" if i == "Heading1" else ""}</w:style>' for i, n in (('Title', 'Title'), ('Heading1', 'heading 1')))
    return pack({'[Content_Types].xml': '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/><Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/></Types>',
        '_rels/.rels': '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/></Relationships>',
        'word/_rels/document.xml.rels': '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/></Relationships>',
        'word/styles.xml': f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:styles {ns}>{st}</w:styles>', 'word/document.xml': f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:document {ns}><w:body>{body}<w:sectPr><w:pgSz w:w="11906" w:h="16838"/><w:pgMar w:top="1100" w:right="1100" w:bottom="1100" w:left="1100" w:header="600" w:footer="600" w:gutter="0"/></w:sectPr></w:body></w:document>'})
def pack(files):   # the same bytes every time, so that only real changes are uploaded
    o = io.BytesIO()
    with zipfile.ZipFile(o, 'w', zipfile.ZIP_DEFLATED) as z:
        for n, t in files.items(): i = zipfile.ZipInfo(n, (2026, 1, 1, 0, 0, 0)); i.compress_type = zipfile.ZIP_DEFLATED; z.writestr(i, t if isinstance(t, bytes) else t.encode('utf-8'))
    return o.getvalue()
def sheet(head, rows): o = io.StringIO(newline=''); w = csv.writer(o, delimiter=';'); w.writerow(head); w.writerows(rows); return ('\ufeff' + o.getvalue()).encode('utf-8')
def gather():   # called once per language, after pages()
    q = lambda n, x: f'nordvik-{n}-{b.LG}.{x}'
    FILES[q('io-list', 'csv')] = sheet(_(('Tag', 'PLC', 'Signal', 'Type', 'Way', 'Meaning', 'Unit', 'Channel'), ('Tagg', 'PLC', 'Signal', 'Typ', 'Väg', 'Betydelse', 'Enhet', 'Kanal')), [[f'{i}.{r[0]}', i, *r] for i, p in P.items() for r in signals(p)])
    FILES[q('alarms', 'csv')] = sheet(_(('PLC', 'Signal', 'Limit', 'Priority', 'Text', 'What to do'), ('PLC', 'Signal', 'Gräns', 'Prioritet', 'Text', 'Åtgärd')), alarm_rows())
    FILES[q('ip-plan', 'csv')] = sheet(_(('Name', 'Address', 'Network', 'What'), ('Namn', 'Adress', 'Nät', 'Vad')), [[*r[:3], r[3 + sv()]] for r in IP])
    FILES[q('plc-programs', 'zip')] = pack({f'{i}.st': st_file(p) for i, p in P.items()}); FILES[q('windows-scripts', 'zip')] = pack({f.name: '\ufeff' + f.read_text(encoding='utf-8').replace('\n', '\r\n') for f in sorted((SRC / 'windows').iterdir())})
    parts = []; t = None
    for l in mix.expand((SRC / 'protocols.txt').read_text(encoding='utf-8').strip(), sv()).split('\n') + ['']:
        if l.startswith('| '): t = (t or []) + [[c.strip() for c in l.strip('| ').split(' | ')]]; continue
        if t: n = len(t[0]); assert len({len(r) for r in t}) == 1, t; parts.append(('t', [[c if c != '.' else '' for c in r] for r in t] + [{6: (700, 2700, 2500, 1900, 900, 900), 5: (700, 3300, 3400, 1100, 1100), 4: (2600, 3000, 2500, 1500)}.get(n, (9600 // n,) * n)])); t = None
        if l.startswith('### '): parts.append(('h', l[4:]))
        elif l: parts.append(('p', l))
    FILES[q('protocols', 'docx')] = docx(_('M/S Nordvik: forms for the project', 'M/S Nordvik: blanketter till projektet'), parts)
def write(d):
    f = d / 'shipfiles'; f.mkdir(exist_ok=True); want = {**FILES, **{m.name: m.read_bytes() for m in (SRC / 'media').iterdir()}}
    for n, x in want.items():
        if not (f / n).is_file() or (f / n).read_bytes() != x: (f / n).write_bytes(x)
    for n in f.iterdir():
        if n.name not in want: n.unlink()
    for n in ('ship-plc.js', 'ship.js', 'ship-ui.js', 'ship.css', 'yt.js'): shutil.copy(HERE / 'static' / n, d / n)
