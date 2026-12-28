title: Automation
short: Elkonstruktion, PLC-programmering med WAGO, Beckhoff och Siemens, och SCADA. Från det första reläet till en driftsatt anläggning, med simulatorer i webbläsaren.
intro: Automation får maskiner att göra rätt sak i rätt ögonblick, tusentals gånger om dagen. Du ritar, programmerar och testar i simulatorer, och lär dig arbetssättet från riktiga anläggningar.
need: Bara webbläsaren för simulatorerna. Senare är det bra att ha CODESYS eller TwinCAT, som är gratis att prova.
outcomes: läsa och rita elscheman; programmera PLC från WAGO, Beckhoff och Siemens; bygga tillståndsmaskiner som går att förstå klockan tre på natten; skala signaler, trimma regulatorer och hantera larm; bygga SCADA-bilder som hjälper operatören; testa, driftsätta och lämna över en anläggning säkert
=== Vad automation är, hur logik fungerar och vad en PLC gör. Inga förkunskaper behövs.
+++ Första stegen
## what-is-automation | Vad är automation? | 15
Du möter automation varje dag. En hiss, ett trafikljus och en diskmaskin gör alla samma tre saker, om och om igen:
1. **Känna.** En givare berättar vad som händer. Är dörren stängd? Hur varmt är vattnet?
2. **Tänka.** En styrning jämför det med vad som borde hända.
3. **Göra.** En motor, en ventil eller en lampa gör något.
I en fabrik görs tänkandet av en **PLC**, en dator som är gjord för att tåla värme, damm och vibrationer och för att arbeta i tjugo år.
Det finns två sorters styrning. I **öppen styrning** gör du något utan att kontrollera, som en brödrost med timer. I en **sluten krets** mäter du resultatet och rättar till det, som en termostat.
~~~sort Känna | Tänka | Göra
Fotocell vid garageporten = Känna
PLC = Tänka
Elmotor = Göra
Temperaturgivare = Känna
Hydraulventil = Göra
Varningstuta = Göra
~~~
? En termostat mäter temperaturen och slår på och av värmen. Vad är det?
- Öppen styrning
+ Sluten krets
- Ingen automation
= Den mäter resultatet och rättar sig själv. Det är återkoppling.
? Vad gör en givare?
+ Berättar för styrningen vad som händer
- Bestämmer vad som ska hända
- Rör maskinen
= Givarna är ögonen och öronen. Styrningen är hjärnan och motorerna är musklerna.
? Varför används en PLC i en fabrik och inte en vanlig dator?
- Den är snyggare
+ Den är gjord för att gå i åratal i tuffa miljöer, alltid i samma takt
- Den har en bättre skärm
= Pålitlighet och förutsägbar tid är mer värt än ren snabbhet.
## logic | Logik: AND, OR och NOT | 20
All styrning vilar på frågor med svaret ja eller nej, TRUE eller FALSE. De kopplas ihop med tre ord: AND (och), OR (eller) och NOT (inte).
| A | B | A AND B | A OR B | NOT A |
| 0 | 0 | 0 | 0 | 1 |
| 0 | 1 | 0 | 1 | 1 |
| 1 | 0 | 0 | 1 | 0 |
| 1 | 1 | 1 | 1 | 0 |
I en elkrets är två kontakter **i serie** AND: båda måste vara slutna. Två **parallellt** är OR: det räcker med en. En kontakt som öppnar när du trycker på den är NOT.
En maskin säger ofta något i den här stilen: "Kör om startknappen är intryckt AND dörren är stängd AND NOT nödstoppet är intryckt."
~~~py En mikrovågsugn. `run` ska vara sant när start är på, dörren är stängd och det inte är för varmt. `lamp` ska lysa när den går eller när dörren är öppen.
def oven(start, door_closed, too_hot):
    run = start
    lamp = False
    return run, lamp

print(oven(True, True, False))
--- check
for s in (0, 1):
    for d in (0, 1):
        for h in (0, 1):
            r, l = oven(bool(s), bool(d), bool(h)); w = bool(s and d and not h)
            assert bool(r) == w, f'Med start={bool(s)}, door_closed={bool(d)}, too_hot={bool(h)} ska run vara {w}.'
            assert bool(l) == (w or not d), f'Med start={bool(s)}, door_closed={bool(d)}, too_hot={bool(h)} ska lampan vara {bool(w or not d)}.'
--- solution
def oven(start, door_closed, too_hot):
    run = start and door_closed and not too_hot
    lamp = run or not door_closed
    return run, lamp

print(oven(True, True, False))
~~~
? Två knappar måste tryckas in samtidigt för att starta en press. Vilken logik är det?
+ AND
- OR
- NOT
= Båda måste vara sanna. I verkligheten används en certifierad tvåhandsmanöver, som också kontrollerar att de trycks in nästan samtidigt.
? Tre ringklocksknappar ringer i samma klocka. Hur är de kopplade?
- I serie
+ Parallellt
= Det räcker med en, så det är OR.
? NOT (A OR B) är samma sak som
- NOT A OR NOT B
+ NOT A AND NOT B
- A AND B
= Om ingen får vara på måste båda vara av. Regeln kallas De Morgans lag.
+++ El
@old elkonstruktion 0 read-a-schematic
@old elkonstruktion 1 latching-circuit
+++ PLC:n
@old wago 0 plc-cycle
@old wago 1 start-stop-motor
#! project-traffic-light | Projekt: trafikljuset | 60
Ett övergångsställe är en liten men komplett automation. Det har ingångar, utgångar, tider och regler som aldrig får brytas.
~~~py Ljuset ändras ett steg i taget. Skriv `next_step(state, button)`. Tillstånden kommer i ordningen `car green`, `car yellow`, `all red`, `walk`, `all red 2`, `car green`. Ljuset stannar på `car green` tills någon trycker på knappen. De andra tillstånden går vidare av sig själva.
def next_step(state, button):
    return state

state = "car green"
for button in [False, True, False, False, False, False]:
    state = next_step(state, button)
    print(state)
--- check
O = ["car green", "car yellow", "all red", "walk", "all red 2"]
assert next_step("car green", False) == "car green", 'Utan ett tryck behåller bilarna sitt gröna ljus.'
assert next_step("car green", True) == "car yellow", 'Ett tryck ska leda till car yellow.'
for i in range(1, 5):
    for b in (False, True):
        w = O[(i + 1) % 5]; g = next_step(O[i], b); assert g == w, f'Efter {O[i]} kommer {w}, men funktionen ger {g}.'
--- solution
def next_step(state, button):
    after = {"car yellow": "all red", "all red": "walk", "walk": "all red 2", "all red 2": "car green"}
    if state == "car green":
        return "car yellow" if button else "car green"
    return after[state]

state = "car green"
for button in [False, True, False, False, False, False]:
    state = next_step(state, button)
    print(state)
~~~
~~~do Gå vidare
- Rita tillstånden som cirklar med pilar, och skriv på varje pil vad som krävs för att gå vidare
- Gör en tabell med alla tillstånd och vilka lampor som lyser i dem
- Bestäm tiderna. Hur lång tid behöver en gammal person för att gå över gatan?
- Vad ska hända om en lampa går sönder? Om strömmen går?
- Ta tid på ett riktigt övergångsställe och jämför med din modell
~~~
? Varför finns det ett steg där alla har rött?
- För att spara el
+ För att den sista bilen ska hinna lämna övergångsstället
- Det är ett fel
= Säkerhet handlar om bytet mellan tillstånd, inte bara om själva tillstånden.
? Vad får aldrig lysa samtidigt?
- Rött och gult för bilar
+ Grönt för bilar och grönt för gående
- Två röda ljus
= Sådana regler kallas förreglingar. I riktiga trafikljus övervakas det av en separat del.
=== Elkonstruktion och PLC-programmering i tre miljöer. Du bygger och testar små maskiner.
+++ Elkonstruktion
@old elkonstruktion 2 size-a-motor-feed
@old elkonstruktion 3 schematic-to-cabinet
@old elkonstruktion 4 voltage-drop
@old elkonstruktion 5 forward-and-reverse
@old elkonstruktion 6 fault-with-the-meter
+++ Signaler
## signals | Digitala och analoga signaler | 25
En **digital** signal är på eller av, oftast 24 V eller 0 V. En **analog** signal säger hur mycket, till exempel 4–20 mA eller 0–10 V.
Varför börjar den på 4 mA och inte 0? För att 0 mA då alltid betyder ett fel: ett kabelbrott eller en givare utan ström. Strömmen är också densamma längs hela kabeln, så långa avstånd spelar inte samma roll som för spänning.
Värdet räknas ut med en rät linje:
```
value = low + (mA - 4) / 16 * (high - low)
```
En givare för 0–10 bar som ger 12 mA är exakt halvvägs: 5 bar. PLC:n gör om strömmen till ett heltal. I en Siemens S7 blir 4–20 mA till 0–27648.
| Givare | Bra för |
| Induktiv | Metall, några millimeter bort |
| Fotocell | Nästan allt som bryter eller reflekterar ljus |
| Kapacitiv | Även vätska, plast och spannmål |
| Pt100 | Temperatur |
~~~drill analog
~~~
~~~drill ohm
~~~
~~~py Skriv `scale(ma, low, high)`. Returnera `None` om strömmen är under 3.6 eller över 21 mA, för då är något trasigt. Värden mellan 3.6 och 4 räknas som 4, och värden mellan 20 och 21 som 20.
def scale(ma, low, high):
    return ma

print(scale(12, 0, 10))
--- check
assert scale(12, 0, 10) == 5, f'12 mA på 0–10 ska bli 5, men det blir {scale(12, 0, 10)}.'
assert abs(scale(8, -50, 150) - 0) < 1e-9, '8 mA på −50 till 150 är 0. Glöm inte att lägga till low.'
assert scale(0, 0, 10) is None and scale(3.5, 0, 10) is None, 'Under 3.6 mA är det kabelbrott. Returnera None.'
assert scale(22, 0, 10) is None, 'Över 21 mA är det kortslutning. Returnera None.'
assert scale(3.8, 0, 10) == 0 and scale(20.5, 0, 10) == 10, 'Begränsa strömmen till 4–20 innan du räknar.'
--- solution
def scale(ma, low, high):
    if ma < 3.6 or ma > 21:
        return None
    ma = min(20, max(4, ma))
    return low + (ma - 4) / 16 * (high - low)

print(scale(12, 0, 10))
~~~
? En givare för 4–20 mA ger 0 mA. Vad betyder det?
- Det lägsta värdet
+ Ett fel, till exempel kabelbrott
- Det högsta värdet
= Det lägsta värdet är 4 mA. Det är poängen med att börja på 4.
? Vilken givare ser en glasflaska bäst?
- En induktiv
+ En fotocell gjord för genomskinliga föremål
- Pt100
= En induktiv givare ser bara metall.
? Varför kopplas en stoppknapp som normalt sluten (NC)?
- Det är billigare
+ Då stoppar ett kabelbrott maskinen av sig själv
- Den håller längre
= Ett fel ska leda åt det säkra hållet. Om den var normalt öppen skulle ett kabelbrott märkas först när du behöver stoppa.
+++ WAGO och CODESYS
@old wago 2 code-to-terminals
@old wago 3 own-function-block
@old wago 4 fan-that-runs-on
@old wago 5 two-pumps
+++ Beckhoff och TwinCAT
@old beckhoff 0 how-twincat-is-built
@old beckhoff 1 variables-and-io
@old beckhoff 2 delay-with-ton
@old beckhoff 3 state-machine
@old beckhoff 4 drilling-machine
@old beckhoff 5 blink
+++ Siemens och TIA Portal
@old siemens 0 first-tia-project
@old siemens 1 ob-fc-fb-db
@old siemens 2 count-boxes
@old siemens 3 fault-online
@old siemens 4 one-button
@old siemens 5 analogue-values
#! project-sorting-line | Projekt: sorteringslinjen | 240
En transportör fraktar lådor. Höga skjuts åt sidan, låga går rakt fram. Efter tio lådor på en pall stannar transportören och kallar på en truck. Välj WAGO, Beckhoff eller Siemens.
~~~do Konstruera
- En lista över ingångar och utgångar: namn, adress, typ och vad signalen betyder när den är 1
- En sekvens med tillstånd, och för varje tillstånd: vad är på, och vad krävs för att gå vidare
- Vad händer om en låda fastnar, fotocellen är smutsig eller luften försvinner? Ge varje fel ett larm med en tid
- Ett schema med strömförsörjning, säkringar, PLC, två givare, motor och ventil
~~~
~~~do Programmera och testa
- Bygg det med ett block per funktion, och tydliga namn
- Använd simulatorn i programvaran. Testa varje steg i sekvensen, och varje larm
- Testa omstart mitt i en låda
- Låt någon annan köra den utan instruktioner, och notera var de tvekar
- Spara den i versionshantering med en beskrivning av vad varje version ändrar
~~~
? Lådan ska skjutas 0,4 sekunder efter fotocellen. Transportören får en ny hastighet. Vad är en bättre lösning än en fast tid?
- En längre tid
+ Att räkna pulser från en pulsgivare, så att sträckan avgör
- En extra fotocell var som helst
= Sträckan är densamma oavsett hastighet.
=== Drivsystem, servo, SCADA, reglerkretsar och driftsättning. Arbetet som det ser ut hos en kund.
+++ Drivsystem och rörelse
@old wago 6 variable-speed-drive
@old beckhoff 6 servo-axis
@old beckhoff 7 too-fast-to-see
+++ Nätverk och ändringar
@old siemens 6 profinet-and-hmi
@old wago 7 change-without-losing-values
@old siemens 7 compare-save-protect
+++ SCADA
@old scada 0 sensor-to-screen
@old scada 1 tags-and-protocols
@old scada 2 level-in-the-tank
@old scada 3 displays-that-help
@old scada 4 alarms
@old scada 5 store-the-right-amount
@old scada 6 who-may-do-what
@old scada 7 when-the-server-dies
+++ Reglering och driftsättning
## pid | Trimma en PID-regulator | 35
En termostat som bara är på eller av får temperaturen att svänga. En **PID-regulator** ger precis så mycket som behövs. Den har tre delar:
- **P** tittar på felet **nu**. Ett stort fel ger en stor utsignal.
- **I** tittar på felet **över tid**. Den tar bort det lilla fel som P lämnar kvar.
- **D** tittar på hur snabbt felet **ändras**, och bromsar i tid.
Trimma en riktig process försiktigt. Börja med bara P. Höj den tills processen svarar snabbt utan att svänga. Lägg sedan till I tills felet försvinner. De flesta reglerkretsar i industrin klarar sig utan D, eftersom D förstärker brus.
**Integraluppvridning** (integral windup) är en vanlig fälla. När ventilen redan är helt öppen men felet finns kvar fortsätter I-delen att växa. Efteråt skjuter värdet långt förbi målet. Boten är att stoppa I-delen när utsignalen har nått sin gräns.
~~~py Gör klart regulatorn. Begränsa utsignalen till 0–100, och låt I-delen växa bara när utsignalen inte är begränsad. Simuleringen är en ugn som ska nå 60 grader.
class PI:
    def __init__(self, kp, ki):
        self.kp, self.ki, self.total = kp, ki, 0

    def step(self, target, value, dt):
        error = target - value
        self.total += error * dt
        return self.kp * error + self.ki * self.total

def simulate(controller, target=60, seconds=600):
    temp, history = 20, []
    for _ in range(seconds):
        power = max(0, min(100, controller.step(target, temp, 1)))
        temp += (power * 0.02 - (temp - 20) * 0.01)
        history.append(temp)
    return history

h = simulate(PI(8, 0.1))
print("highest", round(max(h), 1), " final", round(h[-1], 1))
--- check
c = PI(8, 0.1); o = c.step(60, 20, 1)
assert 0 <= o <= 100, f'Utsignalen är {o}. Begränsa den till 0–100 i step().'
h = simulate(PI(8, 0.1))
assert abs(h[-1] - 60) < 0.5, f'Ugnen ska hamna nära 60 grader, men den är {h[-1]:.1f}.'
assert max(h) < 62, f'Temperaturen skjuter upp till {max(h):.1f}. Låt inte I-delen växa medan utsignalen är begränsad.'
--- solution
class PI:
    def __init__(self, kp, ki):
        self.kp, self.ki, self.total = kp, ki, 0

    def step(self, target, value, dt):
        error = target - value
        total = self.total + error * dt
        out = self.kp * error + self.ki * total
        if 0 <= out <= 100:
            self.total = total
        return max(0, min(100, out))

def simulate(controller, target=60, seconds=600):
    temp, history = 20, []
    for _ in range(seconds):
        power = max(0, min(100, controller.step(target, temp, 1)))
        temp += (power * 0.02 - (temp - 20) * 0.01)
        history.append(temp)
    return history

h = simulate(PI(8, 0.1))
print("highest", round(max(h), 1), " final", round(h[-1], 1))
~~~
? Temperaturen stannar på 58 grader när den ska vara 60. Vilken del saknas?
- P
+ I
- D
= P behöver ett fel för att ge en utsignal. I-delen fortsätter tills felet är borta.
? Värdet svänger fram och tillbaka utan att sluta. Vad provar du först?
+ Sänka förstärkningen
- Höja förstärkningen
- Lägga till mer D
= För stark reaktion ger svängningar. Leta också efter en ventil som kärvar, vilket ser likadant ut i en kurva.
? Varför används D sällan på en brusig flödessignal?
- Den är långsam
+ Den reagerar på varje litet hopp, och ventilen slits ut
- Den är dyr
= Brus ändras snabbt, och det är precis det som D förstärker.
## commissioning | Driftsättning och FAT | 35
En maskin som fungerar i verkstaden fungerar inte automatiskt hos kunden. Driftsättning är en stege, och du hoppar inte över något steg.
1. **FAT** i verkstaden: testa allt som går att testa med kunden på plats, innan den transporteras.
2. **Kalla kontroller** på plats, utan spänning: åtdragning, polaritet, skyddsjord, isolation.
3. **I/O-test:** varje signal från givaren till programmet och till skärmen, en i taget. Bocka av.
4. **Handkörning:** en motor i taget. Rätt riktning? Stoppar gränsläget den?
5. **Automatik utan produkt,** sedan med produkt, sedan i full fart.
6. **SAT:** kunden godkänner på plats.
Tvinga aldrig en signal (force) utan att skriva ner det, och ta bort alla tvingade signaler innan du åker. Ingen arbetar ensam innanför skyddet. Lås och märk huvudbrytaren.
~~~py Skriv `ready(tests)` som säger om maskinen får lämnas över. Returnera en lista med namnen på de tester som stoppar den: kritiska tester som inte har godkänts, och tvingade signaler som finns kvar. En tom lista betyder klar.
tests = [
    {"name": "emergency stop", "critical": True, "result": "pass", "forced": False},
    {"name": "limit switch B3", "critical": True, "result": "fail", "forced": False},
    {"name": "lamp H2", "critical": False, "result": "fail", "forced": False},
    {"name": "level B7", "critical": False, "result": "pass", "forced": True},
    {"name": "door switch S4", "critical": True, "result": None, "forced": False},
]

def ready(tests):
    return []

print(ready(tests))
--- check
r = ready(tests)
assert "limit switch B3" in r, 'Ett kritiskt test har misslyckats och ska stoppa överlämningen.'
assert "door switch S4" in r, 'Ett kritiskt test som inte har körts (None) är inte heller godkänt.'
assert "level B7" in r, 'En tvingad signal finns kvar. Det måste alltid stoppa en överlämning.'
assert r == ["limit switch B3", "level B7", "door switch S4"], f'Bara de tre ska stoppa den, i samma ordning som i listan. Du fick {r}.'
--- solution
tests = [
    {"name": "emergency stop", "critical": True, "result": "pass", "forced": False},
    {"name": "limit switch B3", "critical": True, "result": "fail", "forced": False},
    {"name": "lamp H2", "critical": False, "result": "fail", "forced": False},
    {"name": "level B7", "critical": False, "result": "pass", "forced": True},
    {"name": "door switch S4", "critical": True, "result": None, "forced": False},
]

def ready(tests):
    return [t["name"] for t in tests if t["forced"] or (t["critical"] and t["result"] != "pass")]

print(ready(tests))
~~~
> Skriv en fellista från första dagen, med ägare och datum, och gå igenom den med kunden varje eftermiddag. Förtroende växer av öppna listor, inte av löften.
? Varför testas varje signal hela vägen till skärmen?
- Kunden betalar för det
+ En förväxlad kabel eller tagg upptäcks annars först när maskinen är igång
- Det är en tradition
= Ett förväxlat gränsläge kan förstöra en maskin i första cykeln.
? Motorn går åt fel håll vid första testet. Vad gör du?
- Ändrar det i programmet
+ Bryter och låser, kontrollerar mot schemat och skiftar två faser på rätt ställe
- Låter det vara
= Om det göms i programmet är ritningen fel, och nästa elektriker går i fällan. Med en frekvensomriktare ställer du in riktningen där och dokumenterar det.
? Vad gör du innan du går innanför ett skydd?
- Trycker på stopp på skärmen
+ Bryter, låser med mitt eget hänglås och kontrollerar att det är spänningslöst
- Ber en kollega hålla utkik
= Ett stopp på skärmen är bara en begäran till ett program. Ditt eget lås är fysiskt.
@old elkonstruktion 7 emergency-stop
#! project-tank-plant | Projekt: tank med SCADA och överlämning | 480
Bygg en liten process som en komplett leverans: en tank med pump, ventil, nivågivare och värmare. Simulera processen i PLC:n om du inte har någon hårdvara.
~~~do Leverera
- En funktionsbeskrivning som kunden kan godkänna, utan kod
- PLC-program med hand och automatik, förreglingar och larm med fördröjning
- Nivå- eller temperaturreglering med en trimmad PI-regulator, och en trend som visar svaret
- Tre bilder: översikt, manövrering och trend. Följ lektionen om bilder som hjälper
- Användare med olika behörigheter, och lagring av historik
- Ett FAT-protokoll med minst 25 tester, signerat av någon annan
- Backup av alla projekt, en manual på fyra sidor och en reservdelslista
~~~
~~~do Öva på det svåra
- Bryt förbindelsen mellan PLC och SCADA. Vad ser operatören?
- Bryt strömmen mitt under fyllning. Är omstarten säker?
- Ge givaren ett falskt värde. Märker ditt program det?
~~~
=== Arkitektur, data, funktionssäkerhet och modernisering. För dig som leder projekt.
+++ Struktur och data
## program-architecture | Programstruktur för stora maskiner | 35
En maskin med 40 motorer kan inte vara ett enda långt program. Dela upp det på samma sätt som maskinen är byggd, vilket är idén i standarden ISA-88:
- **Enhet** (unit): hela maskinen, med sina driftlägen
- **Utrustningsmodul** (equipment module): en funktion, till exempel "inmatning"
- **Styrmodul** (control module): en motor, en ventil
Varje nivå pratar bara med sina närmaste grannar. Inmatningen ber motorn att gå. Den skriver aldrig direkt till utgången.
Låt alla maskiner ha **samma tillstånd**. Modellen PackML används på många håll: `Stopped`, `Resetting`, `Idle`, `Starting`, `Execute`, `Completing`, `Complete`, `Holding`, `Held`, `Aborting`, `Aborted` med flera. Operatören känner igen sig i varje maskin, och SCADA-systemet kan räkna tid i varje tillstånd utan specialkod.
```
TYPE E_State : (Stopped, Resetting, Idle, Starting, Execute, Stopping, Aborted); END_TYPE

CASE eState OF
  E_State.Idle:     IF bStart THEN eState := E_State.Starting; END_IF
  E_State.Starting: IF bAllReady THEN eState := E_State.Execute; END_IF
END_CASE
IF bEmergency THEN eState := E_State.Aborted; END_IF
```
~~~py Skriv `move(state, command)` för en förenklad maskin. Tillåtet: `reset` från Stopped till Idle, `start` från Idle till Execute, `stop` från Idle eller Execute till Stopped, `clear` från Aborted till Stopped, och `abort` från **alla** tillstånd till Aborted. Allt annat lämnar tillståndet oförändrat.
def move(state, command):
    return state

s = "Stopped"
for c in ["start", "reset", "start", "abort", "reset", "clear"]:
    s = move(s, c)
    print(c, "->", s)
--- check
S = ["Stopped", "Idle", "Execute", "Aborted"]
W = {("Stopped", "reset"): "Idle", ("Idle", "start"): "Execute", ("Idle", "stop"): "Stopped", ("Execute", "stop"): "Stopped", ("Aborted", "clear"): "Stopped"}
for s in S:
    for c in ("reset", "start", "stop", "clear", "abort"):
        w = "Aborted" if c == "abort" else W.get((s, c), s); g = move(s, c); assert g == w, f'{c} i {s} ska ge {w}, men ger {g}.'
--- solution
def move(state, command):
    if command == "abort":
        return "Aborted"
    table = {
        ("Stopped", "reset"): "Idle",
        ("Idle", "start"): "Execute",
        ("Idle", "stop"): "Stopped",
        ("Execute", "stop"): "Stopped",
        ("Aborted", "clear"): "Stopped",
    }
    return table.get((state, command), state)

s = "Stopped"
for c in ["start", "reset", "start", "abort", "reset", "clear"]:
    s = move(s, c)
    print(c, "->", s)
~~~
? Två ställen i programmet skriver till samma utgång. Vad händer?
- Båda gäller
+ Den som skrivs sist i cykeln vinner
- PLC:n stannar
= Låt ett enda block äga varje utgång, och låt de andra skicka begäran till det.
? Varför ha samma tillstånd i alla maskiner?
+ Operatörer, tekniker och system känner igen dem överallt
- Lagen kräver det
- Det ger en snabbare cykel
= Utbildning, felsökning och statistik blir likadana i hela fabriken.
? Vad gör du med en funktion som används på 40 ställen?
- Kopierar den 40 gånger
+ Gör ett testat funktionsblock i ett bibliotek med versionsnummer
- Skriver den en gång och ändrar den aldrig
= Ett fel rättas på ett ställe, och du vet vilka maskiner som har vilken version.
## oee | Mät det som produktionen förlorar | 30
**OEE** är en siffra för hur väl en maskin utnyttjas. Den byggs av tre delar:
- **Tillgänglighet** = gångtid / planerad tid. Förlorar på stopp.
- **Prestanda** = (ideal tid per styck × antal) / gångtid. Förlorar på långsam körning och korta stopp.
- **Kvalitet** = godkända / alla. Förlorar på kassationer.
OEE är de tre multiplicerade. 90 procent av varje ger bara 73 procent.
Siffran i sig är inte målet. Det värdefulla är att se **vilken** förlust som är störst, och vilka de tre vanligaste orsakerna är. Jämför inte två olika maskiner, och använd aldrig siffran för att döma människor. Då blir den bara friserad.
~~~py Skriv `oee(planned, stopped, ideal, made, scrap)`. Tiderna är i minuter, `ideal` är minuter per styck. Returnera de fyra värdena tillgänglighet, prestanda, kvalitet och OEE som andelar avrundade till tre decimaler.
def oee(planned, stopped, ideal, made, scrap):
    return 0, 0, 0, 0

print(oee(480, 60, 0.5, 756, 21))
--- check
r = oee(480, 60, 0.5, 756, 21)
assert abs(r[0] - 0.875) < 1e-3, f'Tillgängligheten är (480 − 60) / 480 = 0.875, inte {r[0]}.'
assert abs(r[1] - 0.9) < 1e-3, f'Prestandan är 0.5 × 756 / 420 = 0.9, inte {r[1]}.'
assert abs(r[2] - 0.972) < 1e-3, f'Kvaliteten är (756 − 21) / 756 = 0.972, inte {r[2]}.'
assert abs(r[3] - 0.766) < 1e-3, f'OEE ska vara 0.766, inte {r[3]}. Multiplicera värdena innan du avrundar.'
assert oee(480, 480, 0.5, 0, 0)[3] == 0, 'En maskin som stod still hela dagen ska ge 0, inte ett fel.'
--- solution
def oee(planned, stopped, ideal, made, scrap):
    run = planned - stopped
    availability = run / planned if planned else 0
    performance = ideal * made / run if run else 0
    quality = (made - scrap) / made if made else 0
    total = availability * performance * quality
    return tuple(round(x, 3) for x in (availability, performance, quality, total))

print(oee(480, 60, 0.5, 756, 21))
~~~
? Prestandan blir 115 procent. Vad är troligen fel?
- Operatörerna arbetar för snabbt
+ Den ideala tiden per styck är satt för lång
- Inget
= Det går inte att göra mer än 100 procent av det möjliga. Kontrollera den ideala tiden.
? En maskin har många stopp på 20 sekunder som ingen rapporterar. Var syns de?
- I kvaliteten
+ I lägre prestanda
- Ingenstans
= De registreras inte som stopp, men det blir färre bitar än tiden tillåter.
? Vad gör du med OEE-siffran?
- Sätter upp den på en affisch
+ Hittar den största förlusten och arbetar med dess vanligaste orsak
- Jämför skiften och belönar det bästa
= Mätning utan åtgärd är bara en kostnad.
## opc-ua | OPC UA och data till andra system | 35
Maskiner från olika leverantörer måste förstås av samma system. **OPC UA** är den öppna standard som de flesta har enats om. Till skillnad från äldre protokoll skickar den inte bara ett tal. Den beskriver vad talet **är**: namn, enhet, typ, tid och kvalitet.
Kvaliteten är viktig. Ett värde kan vara `Good`, `Uncertain` eller `Bad`. En rapport som räknar med dåliga värden ser rätt ut och är fel.
Tre sätt att få data:
- **Läs** (read) på begäran
- **Prenumerera** (subscribe): servern säger till när något ändras. Det är nästan alltid bättre än att fråga varje sekund.
- **Metoder** (methods): be maskinen göra något, med ett svar
Säkerhet är inbyggd med certifikat och kryptering. Välj `Sign & Encrypt`, godkänn varje certifikat för hand och lämna aldrig anonym åtkomst öppen. **MQTT** är en vanlig partner när många små enheter skickar till en molntjänst.
Låt fabriksnätet och kontorsnätet mötas i en zon emellan, och låt data gå utåt. MES-systemet ska be om en batch, inte skriva i PLC:ns minne.
~~~py Minska trafiken. `deadband(values, limit)` ska skicka det första värdet, och därefter bara dem som skiljer sig från det **senast skickade** värdet med minst `limit`, och dessutom varje ändring av kvaliteten. Varje värde är `(number, quality)`.
def deadband(values, limit):
    return values

data = [(20.0, "Good"), (20.1, "Good"), (20.2, "Good"), (20.6, "Good"), (20.6, "Bad"), (20.6, "Good")]
print(deadband(data, 0.5))
--- check
r = deadband([(20.0, "Good"), (20.1, "Good"), (20.2, "Good"), (20.6, "Good"), (20.6, "Bad"), (20.6, "Good")], 0.5)
assert (20.6, "Bad") in r, 'En ändring av kvaliteten måste alltid skickas, även om talet är detsamma.'
assert r == [(20.0, "Good"), (20.6, "Good"), (20.6, "Bad"), (20.6, "Good")], f'Du fick {r}.'
s = deadband([(i * 0.25, "Good") for i in range(9)], 0.5)
assert len(s) == 5, 'Värdet kryper långsamt uppåt. Jämför med det senaste värdet som skickades, inte med det närmast före.'
assert deadband([], 1) == [], 'En tom lista ska ge en tom lista.'
--- solution
def deadband(values, limit):
    sent = []
    for number, quality in values:
        if not sent or quality != sent[-1][1] or abs(number - sent[-1][0]) >= limit:
            sent.append((number, quality))
    return sent

data = [(20.0, "Good"), (20.1, "Good"), (20.2, "Good"), (20.6, "Good"), (20.6, "Bad"), (20.6, "Good")]
print(deadband(data, 0.5))
~~~
? Ett värde kommer med kvaliteten Bad. Vad gör rapporten?
- Använder det som vanligt
+ Utelämnar det och visar att data saknas
- Ersätter det med noll
= Noll är ett riktigt värde. Ärliga luckor är bättre än falska kurvor.
? Varför prenumerera i stället för att fråga varje sekund?
+ Bara ändringar skickas, och inget missas mellan frågorna
- Det är säkrare
- PLC:n kräver det
= Mindre last och bättre upplösning på samma gång.
? Kontoret vill skriva recept direkt till adresser i PLC:n. Vad föreslår du?
- Att öppna porten
+ Ett gränssnitt där receptet tas emot, kontrolleras och bekräftas av PLC:n
- Ett USB-minne
= PLC:n måste kunna neka orimliga värden och ändringar mitt i en batch.
+++ Säkerhet och framtiden
## functional-safety | Funktionssäkerhet | 40
Vissa funktioner måste fungera när allt annat fallerar: nödstoppet, en dörrbrytare, en ljusridå. De konstrueras enligt egna regler.
Ordningen är bestämd. Först **ta bort** faran genom konstruktionen. Sedan **skydda** mot det som återstår. Sist **varna** och utbilda. En skylt är aldrig den första lösningen.
Standarden EN ISO 13849-1 ger en krävd nivå, **PLr**, från a till e, genom tre frågor:
| Fråga | Låg | Hög |
| Hur allvarlig kan skadan bli? | S1 lindrig | S2 allvarlig eller död |
| Hur ofta är någon där? | F1 sällan, kort | F2 ofta, länge |
| Går det att undvika? | P1 möjligt | P2 knappast möjligt |
Sedan måste det **visas** med beräkning och provning att lösningen når nivån. Delarna har siffror för tillförlitlighet, och strukturen (kategorin), feldetekteringen och skyddet mot gemensamma orsaker vägs in. Valideringen skrivs ner.
En säkerhets-PLC liknar en vanlig, men har dubbla processorer som kontrollerar varandra. En vanlig PLC får aldrig vara det enda som skyddar en människa.
I EU ersätter den nya maskinförordningen, (EU) 2023/1230, det äldre maskindirektivet från januari 2027. Arbeta alltid med den gällande texten och med en behörig person. Lektionen ger dig språket, inte befogenheten.
~~~py Skriv `plr(s, f, p)` med 1 eller 2 som indata. Stegen är: S1F1P1 a, S1F1P2 b, S1F2P1 b, S1F2P2 c, S2F1P1 c, S2F1P2 d, S2F2P1 d, S2F2P2 e. Klarar du det med en rad aritmetik?
def plr(s, f, p):
    return "a"

print(plr(2, 1, 2))
--- check
W = {(1,1,1): 'a', (1,1,2): 'b', (1,2,1): 'b', (1,2,2): 'c', (2,1,1): 'c', (2,1,2): 'd', (2,2,1): 'd', (2,2,2): 'e'}
for k, w in W.items(): assert plr(*k) == w, f'S{k[0]} F{k[1]} P{k[2]} ska vara {w}, men funktionen ger {plr(*k)}.'
--- solution
def plr(s, f, p):
    return "abcde"[(s - 1) * 2 + (f - 1) + (p - 1)]

print(plr(2, 1, 2))
~~~
? Vad kommer först när du har hittat en fara?
- En varningsskylt
+ Att konstruera bort den
- Skyddshandskar
= En fara som inte finns kan inte skada någon. Skyltar är beroende av att någon läser dem.
? Operatörer tejpar över en dörrbrytare. Vad är den troligaste orsaken?
- De är slarviga
+ Skyddet gör arbetet svårt, så konstruktionen behöver ändras
- Tejpen var gratis
= Gör det lätt att göra rätt. Att sätta ett skydd ur spel måste också stoppas direkt och pratas om.
? Maskinen stannar med nödstoppet. Vad ska hända när knappen dras ut igen?
- Den startar på en gång
+ Inget, förrän någon återställer och startar den medvetet
- Den går långsamt
= En omstart får aldrig komma som en överraskning för någon som är innanför.
## migration | Byt ut ett gammalt styrsystem | 35
En 25 år gammal PLC går fortfarande, men reservdelar finns bara på auktioner. Bytet måste göras på en helg. Hemligheten är att 90 procent av arbetet sker innan.
1. **Inventera.** Hämta upp programmet som verkligen körs och jämför med arkivet. Fotografera skåpet. Intervjua operatörerna: vad gör den som inte står i något dokument?
2. **Frys.** Kom överens om att inga ändringar görs under projektet, eller att de förs in i båda.
3. **Förstå, översätt inte.** Automatisk konvertering tar också med gamla misstag. Beskriv funktionen först.
4. **Simulera.** Testa det nya programmet mot en modell av maskinen.
5. **Planera helgen timme för timme,** med en punkt där ni bestämmer om ni ska backa.
6. **Behåll det gamla** tills det nya har fungerat under en överenskommen tid.
~~~py Räcker tiden? Varje steg tar en viss tid, och vägen tillbaka tar `rollback` timmar. Returnera namnet på det sista steget som får **startas** så att det ändå finns tid att slutföra det och sedan gå hela vägen tillbaka innan stoppet är slut. Returnera `None` om inte ens det första får plats.
steps = [("dismantle", 6), ("install", 14), ("I/O test", 10), ("trial run", 12), ("fine tuning", 8)]

def last_safe_step(steps, window, rollback):
    return steps[-1][0]

print(last_safe_step(steps, 60, 16))
--- check
assert last_safe_step(steps, 60, 16) == "trial run", f'Efter provkörningen har 42 timmar gått, och 42 + 16 är mindre än 60. Efter fininställningen är det 50 + 16, vilket är för mycket. Du fick {last_safe_step(steps, 60, 16)}.'
assert last_safe_step(steps, 66, 16) == "fine tuning", 'Med 66 timmar får allt plats precis.'
assert last_safe_step(steps, 20, 16) is None, 'Om inte ens det första steget får plats ska du returnera None.'
--- solution
steps = [("dismantle", 6), ("install", 14), ("I/O test", 10), ("trial run", 12), ("fine tuning", 8)]

def last_safe_step(steps, window, rollback):
    passed, last = 0, None
    for name, hours in steps:
        passed += hours
        if passed + rollback > window:
            break
        last = name
    return last

print(last_safe_step(steps, 60, 16))
~~~
? Programmet i arkivet skiljer sig från det i PLC:n. Vilket är rätt?
- Det i arkivet
+ Det som körs, tills du har förstått skillnaderna
- Den nyaste filen
= Någon har löst ett verkligt problem på plats. Ta reda på vilket, annars bygger du in felet igen.
? Vad är faran med att konvertera programmet automatiskt?
- Det tar för lång tid
+ Du tar med gamla fel och kod som ingen förstår
- Det är förbjudet
= Konverteringen hjälper dig att förstå, men funktionen bör beskrivas på nytt.
? På söndag klockan 14:00 är provkörningen inte klar och beslutspunkten är här. Vad gör ni?
- Försöker i två timmar till
+ Följer planen och backar
- Ringer kunden på måndag
= Produktion på måndag var löftet. Ni försöker igen, bättre förberedda, med allt ni har lärt er.
#! project-modernise-a-line | Slutprojekt: modernisera en produktionslinje | 1200
Du är projektledare för en linje med fyllare, kapsylmaskin, etiketterare och packmaskin. Styrsystemen är från tre årtionden. Produktionen får stå still en helg.
~~~do Förberedelser
- En förstudie: nuläge, risker, tre alternativ med kostnad och din rekommendation
- En arkitektur med enheter, moduler och gemensamma tillstånd, och en namnstandard på en sida
- En riskbedömning för en maskin, med PLr för varje säkerhetsfunktion. Låt en behörig person granska den
- En nätverksplan med zoner, OPC UA till SCADA och data till produktionssystemet
~~~
~~~do Genomför det i simulering
- Programmera minst två av maskinerna och koppla ihop dem så att ett stopp i den ena hanteras av de andra
- En SCADA-översikt med OEE och de tre största stopporsakerna
- En simulerad FAT med en kund som får vara besvärlig
- En plan timme för timme för helgen, med en beslutspunkt och en väg tillbaka
~~~
~~~do Lämna över
- Dokumentation som en främling kan använda för att hitta ett fel inom 15 minuter. Testa det
- Utbildning för operatörer och underhåll, en timme var
- En uppföljning efter fyra veckor: blev det som vi lovade?
- En genomgång med tre saker som du skulle göra på ett annat sätt
~~~
? Kunden vill hoppa över FAT för att spara en vecka. Vad svarar du?
- Självklart
+ Visar vad fel kostar på plats jämfört med i verkstaden, och erbjuder en kortare FAT på de kritiska delarna
- Vägrar fortsätta
= Ett fel som tar en timme i verkstaden kan ta en dag på plats, med produktionen stillastående.
