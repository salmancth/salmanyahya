title: Robotik
short: Programmera en robotarm i RAPID i webbläsaren, och lär dig matematiken, givarna, säkerheten och planeringen bakom. Från första rörelsen till en färdig cell.
intro: Rör en robotarm med riktig RAPID-kod från första nivån. Sedan lär du dig vad som händer inuti: hur den hittar sin väg, hur den känner av och hur den arbetar säkert bredvid människor.
need: Bara webbläsaren. Skolmatematik räcker att börja med, och resten förklaras när det behövs.
outcomes: programmera en industrirobot i RAPID; förklara koordinater, verktyg och arbetsobjekt; räkna ut var armen hamnar och hur den kommer dit; välja gripdon, givare och kameror för en uppgift; bedöma riskerna runt en robot; planera, bygga och lämna över en robotcell
=== Vad en robot är och hur du får den att röra sig. Du programmerar en arm i webbläsaren.
+++ Möt roboten
## what-is-a-robot | Vad är en robot? | 15
En robot är en maskin som kan **känna, tänka och göra** i den fysiska världen. En robotdammsugare, en drönare och en svetsarm i en bilfabrik är alla robotar. Ett chattprogram är det inte, för det har ingen kropp.
Den klassiska industriroboten är en arm med sex leder. Jämför med din egen: axel, armbåge och handled. Det behövs sex leder för att nå vilken punkt som helst **från vilket håll som helst**.
| Typ | Bra på |
| Sexaxlig arm | Nästan allt: svetsning, målning, hantering |
| SCARA | Snabb montering uppifrån |
| Delta | Plocka lätta saker extremt snabbt |
| Samarbetande robot | Arbeta nära människor, långsamt och med känsliga leder |
| Mobil robot (AMR) | Bära saker genom en byggnad |
Robotar är bra på det som är tråkigt, smutsigt, farligt eller kräver samma precision tiotusen gånger. Människor är bättre på det som är nytt, mjukt eller oväntat.
~~~sort Bra för en robot | Bättre för en människa
Stapla 800 likadana lådor i timmen = Bra för en robot
Trösta en orolig kund = Bättre för en människa
Svetsa samma fog hela dagen = Bra för en robot
Reda ut en trasslig kabel = Bättre för en människa
Arbeta i ett rum fullt av färgångor = Bra för en robot
~~~
? Varför har många industrirobotar sex leder?
- Sex är ett lyckotal
+ Det behövs tre för läget och tre för riktningen
- Fem skulle vara för svagt
= Läget har x, y och z, och riktningen har tre vinklar. Tillsammans blir det sex.
? Vilken robot plockar choklad från ett band två gånger i sekunden?
+ En deltarobot
- En samarbetande robot
- En mobil robot
= Lätta armar och motorer som står still gör den extremt snabb.
? Vad gör något till en robot?
- Att det ser ut som en människa
+ Att det känner, bestämmer och gör något i den fysiska världen
- Att det är gjort av metall
= De flesta robotar ser inte alls ut som människor.
## coordinates | Koordinater och vinklar | 20
För att skicka en robot någonstans måste du kunna säga var. Vi använder tre tal: **x** framåt, **y** åt vänster och **z** uppåt. Det är den vanliga regeln för robotar, och du kan visa den med höger hand: tummen upp är z, pekfingret framåt är x, långfingret åt vänster är y.
Vinklar berättar riktningen. Ett helt varv är 360 grader. Positiv vridning är moturs, sett uppifrån.
Anta att en arm med längden `r` pekar i vinkeln `a`. Då är spetsen vid:
```
x = r * cos(a)
y = r * sin(a)
```
Vid 0 grader pekar den rakt längs x. Vid 90 grader rakt längs y. Armen har inte blivit längre, den har bara vridits.
~~~drill angle
~~~
~~~py Skriv `tip(length, degrees)`, som returnerar x och y för armens spets, avrundade till en decimal. Python räknar i radianer, så använd `math.radians`.
import math

def tip(length, degrees):
    return 0, 0

for a in (0, 30, 90, 180):
    print(a, tip(100, a))
--- check
for a, w in ((0, (100, 0)), (30, (86.6, 50)), (90, (0, 100)), (180, (-100, 0)), (270, (0, -100))):
    g = tip(100, a); assert abs(g[0] - w[0]) < 0.06 and abs(g[1] - w[1]) < 0.06, f'Vid {a} grader ska spetsen vara vid {w}, men du fick {g}.'
--- solution
import math

def tip(length, degrees):
    a = math.radians(degrees)
    return round(length * math.cos(a), 1), round(length * math.sin(a), 1)

for a in (0, 30, 90, 180):
    print(a, tip(100, a))
~~~
? En arm på 100 mm pekar i 90 grader. Var är spetsen?
- x = 100, y = 0
+ x = 0, y = 100
- x = 100, y = 100
= Vid 90 grader pekar den rakt längs y-axeln.
? Vad betyder z oftast för en robot?
- Framåt
+ Uppåt
- Hastighet
= x framåt, y åt vänster, z uppåt.
? Programmet ger konstiga lägen, och du skrev math.cos(90). Vad är fel?
+ Python väntar sig radianer, inte grader
- cos kan inte användas för robotar
- 90 är för mycket
= Skriv math.cos(math.radians(90)). Förväxlade enheter har kraschat riktiga rymdsonder.
+++ Programmera armen
@old robotik 0 where-is-the-robot
@old robotik 1 movej-or-movel
@old robotik 2 grip-and-wait
#! project-draw | Projekt: lär en robot att rita | 90
Ett robotprogram är en lista med punkter och en väg mellan dem. Du kan hitta på ett med papper och en kompis innan du rör en robot.
~~~py Gör punkterna för en regelbunden månghörning, till exempel en kvadrat eller en sexhörning, med mitten i `(cx, cy)`. Den första punkten är vid vinkeln 0. Den sista måste vara samma som den första, så att figuren sluts. Avrunda till en decimal.
import math

def polygon(sides, radius, cx, cy):
    points = []
    return points

for p in polygon(6, 50, 300, 0):
    print(p)
--- check
p = polygon(4, 10, 100, 50)
assert len(p) == 5, f'En kvadrat behöver 5 punkter: fyra hörn och tillbaka till det första. Du fick {len(p)}.'
w = [(110, 50), (100, 60), (90, 50), (100, 40), (110, 50)]
for i, (a, b) in enumerate(zip(p, w), 1): assert abs(a[0] - b[0]) < 0.06 and abs(a[1] - b[1]) < 0.06, f'Punkt {i} ska vara {b}, men den är {tuple(a)}.'
assert len(polygon(6, 5, 0, 0)) == 7, 'Det ska fungera med vilket antal sidor som helst.'
--- solution
import math

def polygon(sides, radius, cx, cy):
    points = []
    for i in range(sides + 1):
        a = 2 * math.pi * i / sides
        points.append((round(cx + radius * math.cos(a), 1), round(cy + radius * math.sin(a), 1)))
    return points

for p in polygon(6, 50, 300, 0):
    print(p)
~~~
~~~do Utan robot
- Rita ett hus på rutat papper och skriv ner punkterna i ordning
- Lägg till "penna ner" och "penna upp"
- Låt en kompis vara roboten, med slutna ögon, och läs programmet högt
- Hitta instruktionen som var otydlig och förbättra den
- Prova samma program i robotlabbet på salmanyahya.com
~~~
? Varför måste roboten lyfta pennan mellan två figurer?
+ Annars ritar den ett streck där
- För att vila
- För att gå snabbare
= En robot gör exakt det du säger, även det du glömde att säga.
? Du vill ha en cirkel, men roboten ritar bara raka streck. Vad gör du?
- Det går inte
+ Använder många korta streck, så att ögat ser en cirkel
- Höjer hastigheten
= En månghörning med 60 sidor ser rund ut. Riktiga robotar har också ett kommando för bågar.
? Din kompis följde programmet och ritade ett spegelvänt hus. Vilken är den troligaste orsaken?
+ Ni kom inte överens om vilket håll som är positivt
- Kompisen var slarvig
- Papperet var för litet
= Säg alltid var origo är och åt vilket håll axlarna pekar. Det är det vanligaste misstaget med nya robotar också.
? Vad är bäst att göra innan en robot kör ett nytt program i full fart?
- Inget, om koden ser rätt ut
+ Köra det långsamt, steg för steg, med en hand på stoppet
- Be den vara försiktig
= Reducerad hastighet i manuellt läge är regeln i industrin, och den har räddat många verktyg och fingrar.
=== Säkra program, koordinatsystem, gripdon och givare. Roboten klarar riktiga uppgifter.
+++ RAPID i praktiken
@old robotik 3 loops-and-safety
@old robotik 4 do-not-run-into
@old robotik 5 block-missing
@old robotik 6 stack-on-a-pallet
+++ Koordinatsystem och givare
## frames | Koordinatsystem: verktyg, värld och arbetsobjekt | 30
"100 mm framåt" betyder inget förrän du har sagt **från vad**. En robot använder flera koordinatsystem, på engelska **frames**.
- **Världen** (world): cellens hörn
- **Basen** (base): robotens fot
- **Arbetsobjektet** (`wobj`): bordet eller fixturen
- **Verktyget** (`tooldata`), med **TCP** i verktygets spets
Programmera alla punkter i arbetsobjektet. Om bordet flyttas mäter du in bordet på nytt, och alla 200 punkter följer med. Om du har programmerat i basen måste du lära in alla igen.
Att gå från ett koordinatsystem till ett annat är en vridning följd av en förflyttning:
```
x_world = tx + x*cos(a) - y*sin(a)
y_world = ty + x*sin(a) + y*cos(a)
```
~~~py Bordet står på `(tx, ty)` och är vridet `a` grader. Skriv `to_world` och även vägen tillbaka, `to_table`. Avrunda till två decimaler.
import math

def to_world(x, y, tx, ty, a):
    return x, y

def to_table(x, y, tx, ty, a):
    return x, y

w = to_world(100, 50, 600, 200, 30)
print(w, to_table(*w, 600, 200, 30))
--- check
def near(g, w): return all(abs(a - b) < 0.03 for a, b in zip(g, w))
assert near(to_world(100, 0, 600, 200, 90), (600, 300)), f'Ett bord som är vridet 90 grader: punkten (100, 0) ska hamna på (600, 300), inte {to_world(100, 0, 600, 200, 90)}.'
assert near(to_world(100, 50, 600, 200, 30), (661.6, 293.3)), 'Kontrollera tecknen i formeln.'
for a in (0, 30, 90, 200):
    g = to_table(*to_world(120, -40, 500, 100, a), 500, 100, a); assert near(g, (120, -40)), f'Ut och tillbaka ska ge samma punkt, men vid {a} grader blev det {g}. Dra bort läget först och vrid sedan åt andra hållet.'
--- solution
import math

def to_world(x, y, tx, ty, a):
    a = math.radians(a)
    return round(tx + x * math.cos(a) - y * math.sin(a), 2), round(ty + x * math.sin(a) + y * math.cos(a), 2)

def to_table(x, y, tx, ty, a):
    a = math.radians(a)
    dx, dy = x - tx, y - ty
    return round(dx * math.cos(a) + dy * math.sin(a), 2), round(-dx * math.sin(a) + dy * math.cos(a), 2)

w = to_world(100, 50, 600, 200, 30)
print(w, to_table(*w, 600, 200, 30))
~~~
? Fixturen har flyttats 12 mm. Vad gör du i ett välgjort program?
- Lär in alla punkter igen
+ Mäter in arbetsobjektet igen
- Lägger till 12 överallt
= Det är därför punkterna hör till arbetsobjektet.
? Gripdonet byts mot ett längre. Vad måste uppdateras?
- Arbetsobjektet
+ Verktygsdata: TCP, vikt och tyngdpunkt
- Inget
= Med fel TCP kör den in i bordet. Med fel vikt rör den sig dåligt, och kollisionsdetekteringen reagerar vid fel tillfälle.
? Vad är TCP?
- Robotens nätverksprotokoll
+ Punkten på verktyget som programmet flyttar
- Basens mitt
= Tool centre point. I robotik har det inget med nätverk att göra.
## grippers-and-sensors | Gripdon och givare | 25
Gripdonet är det som möter verkligheten. Välj det efter detaljen, inte efter katalogen.
| Gripdon | Passar | Se upp med |
| Tvåfingers, pneumatiskt | Hårda detaljer med känd storlek | Tappar luft: släpper det detaljen? |
| Elektriskt | Justerbar kraft och öppning | Långsammare, dyrare |
| Vakuum | Plana, täta ytor: lådor, glas, plåt | Damm, hål, olja |
| Magnet | Stål | Tar två plåtar på en gång |
Hur starkt måste det vara? Med två fingrar måste friktionen hålla vikten, även när roboten accelererar:
```
F = m * (g + a) * säkerhet / (2 * friktion)      kraft per finger
```
**Kontrollera** alltid att gripdonet verkligen har detaljen, med en vakuumvakt eller en givare i fingret. Utan det fortsätter roboten glatt med ingenting.
~~~calc
Detalj 2 kg, acceleration 5 m/s², g = 9,8, friktion 0,4, säkerhet 2. Kraft per finger? = 74 ± 1 N
Samma detalj, men med gummi på fingrarna: friktion 0,8. Kraft per finger? = 37 ± 1 N
En sugkopp med arean 20 cm² och undertrycket 0,6 bar lyfter hur mycket, i teorin? 1 bar = 10 N per cm². = 120 ± 2 N
~~~
? Roboten tappar ofta kartonger när den går fort. Vad kontrollerar du först?
- Kartongernas färg
+ Vakuumet, sugkopparna och accelerationen
- Programmets språk
= Damm och slitna sugkoppar är de vanligaste orsakerna. Lägre acceleration med detaljen i gripdonet löser ofta resten.
? Luften försvinner medan gripdonet håller en detalj på 15 kg. Vad måste hända?
- Detaljen faller
+ Gripdonet behåller greppet, till exempel med en fjäder eller en backventil
- Roboten fortsätter
= Att energin försvinner får inte skapa en fara. Det är en del av riskbedömningen.
? Hur vet roboten att den fick tag i detaljen?
- Den känner det
+ Genom en givare som programmet väntar på, med en tidsgräns
- Den får alltid tag i den
= Vänta på signalen, och hantera fallet när den inte kommer.
#! project-pick-and-place | Projekt: plocka och placera med felhantering | 240
En station som plockar och placerar är världens vanligaste robotjobb. Du ska bygga en som klarar verkligheten.
~~~do Programmera i robotlabbet eller i gratisdelen av RobotStudio
- Plocka från två platser och lägg på en pall med 3 × 2 detaljer i två lager
- Alla punkter hör till ett arbetsobjekt. Flytta det, och visa att allt följer med
- Gå in och ut rakt uppifrån, med låg hastighet nära detaljen
- Om detaljen saknas: försök en gång till, larma sedan och gå till ett säkert läge
- Programmet går att stoppa var som helst och starta igen utan krock
- Mät cykeltiden, och gör den tio procent kortare utan högre toppfart
~~~
~~~calc
Cykeln är 7,5 sekunder. Hur många detaljer i timmen? = 480 ± 1 detaljer
Roboten går 16 timmar om dagen med 85 procent tillgänglighet. Hur många detaljer om dagen? = 6528 ± 15 detaljer
~~~
? Hur kortar du cykeln utan högre hastighet?
- Tar bort säkerhetshöjden helt
+ Använder zoner, så att roboten inte stannar vid varje mellanpunkt
- Kortar väntan på gripdonet till noll
= Flyg förbi punkterna där noggrannhet inte behövs, till exempel med z50.
? Detaljen saknas, och roboten larmar. Vad ska operatören se?
- Fel 4711
+ Vilken detalj som saknas, var, och vad man ska göra innan man trycker på start
- Inget, roboten bara stannar
= Ett bra larm låter operatören lösa problemet utan att ringa dig.
? Varför gå in mot detaljen rakt uppifrån, långsamt de sista centimetrarna?
+ Gripdonet knuffar inte bort detaljen, och små lägesfel gör mindre skada
- Det ser försiktigare ut
- Roboten kan bara röra sig lodrätt
= Kör fort i fri luft och långsamt nära saker. Du förlorar lite tid och vinner mycket pålitlighet.
=== Armens matematik, mjuka rörelser, integration och säkerhet. Du tar ansvar för en cell.
+++ Så fungerar armen
## forward-kinematics | Framåtkinematik | 35
**Framåtkinematik** svarar på frågan: om lederna har de här vinklarna, var är verktyget?
För en arm med två länkar i ett plan går du längs armen. Varje ny vinkel läggs till de tidigare, eftersom armbågen följer med när axeln vrids:
```
x = L1*cos(t1) + L2*cos(t1 + t2)
y = L1*sin(t1) + L2*sin(t1 + t2)
```
För sex leder görs det med matriser på 4 × 4, en per led, som multipliceras. Idén är densamma. Det finns alltid exakt ett svar.
~~~py Skriv `forward(lengths, angles)` för en arm med **valfritt antal** länkar i ett plan. Vinklarna är i grader och relativa till föregående länk. Returnera x, y och den totala riktningen i grader, avrundade till två decimaler.
import math

def forward(lengths, angles):
    return 0, 0, 0

print(forward([400, 300], [30, 45]))
--- check
def near(g, w): return all(abs(a - b) < 0.02 for a, b in zip(g, w))
assert near(forward([100], [90]), (0, 100, 90)), 'En länk rakt upp ska ge (0, 100, 90).'
assert near(forward([100, 100], [0, 90]), (100, 100, 90)), f'Axel 0 och armbåge 90 ska ge (100, 100, 90), men du fick {forward([100, 100], [0, 90])}. Addera vinklarna längs vägen.'
assert near(forward([400, 300], [30, 45]), (424.06, 489.78, 75)), 'Kontrollera summan av vinklarna.'
assert near(forward([10, 10, 10], [90, -90, -90]), (10, 0, -90)), 'Det ska fungera med tre länkar också.'
--- solution
import math

def forward(lengths, angles):
    x = y = total = 0
    for length, angle in zip(lengths, angles):
        total += angle
        x += length * math.cos(math.radians(total))
        y += length * math.sin(math.radians(total))
    return round(x, 2), round(y, 2), round(total, 2)

print(forward([400, 300], [30, 45]))
~~~
? Hur många svar har framåtkinematiken?
+ Exakt ett
- Två
- Hur många som helst
= Vinklarna bestämmer läget helt. Åt andra hållet är det värre.
? En led nära basen är 0,1 grader fel, och armen är 1 meter lång. Ungefär hur stort blir felet i spetsen?
- 0,1 mm
+ 1,7 mm
- 17 mm
= 1000 mm × 0,1 × π / 180 = 1,7 mm. Fel nära basen betyder mest.
? Varför adderas vinklarna längs armen?
- För att göra det enklare
+ Varje länk följer med när de före den vrids
- Det är en avrundning
= Armbågens vinkel mäts från överarmen, inte från golvet.
## inverse-kinematics | Inverskinematik | 40
Nu åt andra hållet: verktyget ska vara **där**. Vilka vinklar behövs? Det är det som roboten räknar ut tusen gånger i sekunden när du skriver `MoveL`.
För två länkar räcker cosinussatsen:
```
cos(t2) = (x² + y² - L1² - L2²) / (2*L1*L2)
t1 = atan2(y, x) - atan2(L2*sin(t2), L1 + L2*cos(t2))
```
Tre saker kan hända:
- **Två lösningar.** Armbågen upp eller armbågen ner. En sexaxlig robot kan ha åtta. Därför innehåller en punkt i RAPID också en **konfiguration**.
- **Ingen lösning.** Punkten är utom räckhåll.
- **Singularitet.** Armen är helt utsträckt, eller två axlar ligger i linje. Då kan en liten rörelse med verktyget kräva en enorm hastighet i en led, och roboten stannar med ett fel.
~~~py Skriv `inverse(x, y, l1, l2)`. Returnera vinklarna i grader för lösningen där armbågsvinkeln `t2` är positiv eller noll, eller `None` när punkten inte går att nå.
import math

def inverse(x, y, l1, l2):
    return 0, 0

print(inverse(424.06, 489.78, 400, 300))
--- check
def fk(a, l1, l2):
    t1, t2 = map(math.radians, a); return l1 * math.cos(t1) + l2 * math.cos(t1 + t2), l1 * math.sin(t1) + l2 * math.sin(t1 + t2)
assert inverse(800, 0, 400, 300) is None, 'Armen når 700 mm. En punkt på 800 ska ge None.'
assert inverse(50, 0, 400, 300) is None, 'Punkten är för nära: skillnaden mellan länkarna är 100 mm. Returnera None där också.'
for x, y in ((424.06, 489.78), (300, 0), (0, 500), (-200, 350), (100, -600)):
    a = inverse(x, y, 400, 300); assert a is not None, f'({x}, {y}) går att nå.'
    assert a[1] >= -1e-6, 'Välj lösningen där t2 är positiv.'
    g = fk(a, 400, 300); assert math.dist(g, (x, y)) < 0.5, f'Dina vinklar för ({x}, {y}) tar armen till ({g[0]:.1f}, {g[1]:.1f}).'
--- solution
import math

def inverse(x, y, l1, l2):
    c = (x * x + y * y - l1 * l1 - l2 * l2) / (2 * l1 * l2)
    if abs(c) > 1 + 1e-9:
        return None
    t2 = math.acos(max(-1, min(1, c)))
    t1 = math.atan2(y, x) - math.atan2(l2 * math.sin(t2), l1 + l2 * math.cos(t2))
    return math.degrees(t1), math.degrees(t2)

print(inverse(424.06, 489.78, 400, 300))
~~~
? Roboten stannar med "close to singularity" mitt i en rät linje. Vad gör du?
- Höjer hastigheten
+ Flyttar detaljen eller ändrar verktygets vinkel lite, eller använder MoveJ om banan inte är viktig
- Stänger av meddelandet
= Ledrörelser påverkas inte, eftersom de inte måste hålla verktyget på en linje.
? Varför sparar en punkt i RAPID också en konfiguration?
+ Samma läge kan nås med armen i olika ställningar
- För att spara minne
- För hastigheten
= Med fel ställning kan armen svänga runt och slå i något.
? Vad gör atan2(y, x) bättre än atan(y / x)?
- Är snabbare
+ Ger rätt kvadrant och klarar x = 0
- Avrundar
= atan kan inte skilja på en punkt framför och bakom roboten.
## trajectories | Mjuk rörelse | 35
En robot kan inte gå från stillastående till full fart på ett ögonblick. Den följer en **profil**: accelerera, köra, bromsa. Ritad över tid ser hastigheten ut som ett parallelltrapets.
```
tid att accelerera    ta = v / a
sträcka för det       da = v² / (2*a)
```
Om vägen är kortare än `2*da` når den aldrig full fart, och profilen blir en triangel. Därför hjälper inte högre hastighet vid korta rörelser. Det gör däremot **acceleration** och kortare sträckor.
Plötsliga ändringar av accelerationen, som kallas **ryck** (jerk), får armen att skaka. Bra robotar begränsar det med en S-formad kurva.
~~~py Skriv `move_time(distance, v, a)` för en rörelse från stillastående till stillastående. Hantera både trapetsen och triangeln.
import math

def move_time(distance, v, a):
    return distance / v

for d in (50, 500, 2000):
    print(d, round(move_time(d, 1000, 5000), 3))
--- check
f = move_time
assert abs(f(1200, 1000, 5000) - 1.4) < 1e-6, f'1200 mm med 1000 mm/s och 5000 mm/s²: 0.2 s upp, 1.0 s i full fart och 0.2 s ner blir 1.4 s. Du fick {f(1200, 1000, 5000):.3f}.'
assert abs(f(50, 1000, 5000) - 0.2) < 1e-6, f'50 mm är för kort för full fart. Tiden är 2 × √(distance / a) = 0.2 s, inte {f(50, 1000, 5000):.3f}.'
assert abs(f(200, 1000, 5000) - 0.4) < 1e-6, 'Vid exakt 200 mm ska de två formlerna ge samma svar, 0.4 s.'
assert f(0, 1000, 5000) == 0, 'Ingen sträcka tar ingen tid.'
--- solution
import math

def move_time(distance, v, a):
    if distance < v * v / a:
        return 2 * math.sqrt(distance / a)
    return distance / v + v / a

for d in (50, 500, 2000):
    print(d, round(move_time(d, 1000, 5000), 3))
~~~
? Du dubblar toppfarten, men cykeln blir knappt kortare. Varför?
- Roboten är trasig
+ Rörelserna är så korta att den aldrig når den högre farten
- Programmet är för långt
= Mät hur lång tid varje del tar. Väntan på gripdon och signaler är ofta större än du tror.
? Vad gör ryck med maskinen?
- Inget
+ Får den att vibrera och sliter på växlar och delar
- Gör den noggrannare
= Mjukare ändringar ger ofta en kortare total tid, för du slipper vänta på att vibrationerna ska sluta.
+++ Integrera och skydda
@old robotik 7 robot-and-plc
## robot-safety | Riskbedömning av en robotcell | 40
En industrirobot väger hundratals kilo och ser dig inte. Säkerheten konstrueras för hela **cellen**: robot, verktyg, detalj, transportör och människor. Standarden ISO 10218 har två delar, en för roboten och en för cellen. Grunden för varje riskbedömning är ISO 12100.
Arbeta igenom den i den här ordningen:
1. **Beskriv användningen.** Även städning, service, felsökning och förutsebar felanvändning.
2. **Hitta farorna.** Klämning, skärning, detaljer som kastas, lagrad energi i fjädrar och luft.
3. **Uppskatta:** hur allvarligt, hur ofta, och går det att undvika?
4. **Minska:** konstruera bort, skydda sedan, informera sist.
5. **Kontrollera och dokumentera,** och börja om ifall något ändras.
En **ljusridå** måste sitta så långt bort att maskinen har stannat innan en hand når fram. Grundformeln är avstånd = närmandehastighet × stopptid + ett tillägg för hur långt en hand kommer in innan den upptäcks.
En "samarbetande robot" är inte säker i sig. Med en kniv i gripdonet är den farlig i alla hastigheter. Det är **tillämpningen** som godkänns, med uppmätt kraft och tryck.
~~~py Räkna ut minsta avståndet i mm för en ljusridå enligt den vanliga metoden S = K × T + C, där C = 8 × (d − 14) men aldrig under 0. Börja med K = 2000 mm/s. Om S blir mer än 500 räknar du om med K = 1600, men då är svaret aldrig under 500. S är aldrig under 100. `d` är ridåns upplösning i mm, upp till 40.
def distance(stop_time, d):
    return 2000 * stop_time

print(distance(0.2, 14), distance(0.4, 30))
--- check
assert abs(distance(0.2, 14) - 400) < 1e-6, f'2000 × 0.2 + 0 = 400, men du fick {distance(0.2, 14)}.'
assert abs(distance(0.4, 30) - 768) < 1e-6, f'Med K = 2000 blir det 928, alltså över 500. Då är det 1600 × 0.4 + 128 = 768. Du fick {distance(0.4, 30)}.'
assert abs(distance(0.26, 14) - 500) < 1e-6, 'Med K = 1600 blir det 416, men då är svaret aldrig under 500.'
assert abs(distance(0.02, 14) - 100) < 1e-6, 'S är aldrig under 100 mm.'
assert abs(distance(0.1, 10) - 200) < 1e-6, 'C får inte vara negativt när d är mindre än 14.'
--- solution
def distance(stop_time, d):
    c = max(0, 8 * (d - 14))
    s = 2000 * stop_time + c
    if s > 500:
        s = max(500, 1600 * stop_time + c)
    return max(100, s)

print(distance(0.2, 14), distance(0.4, 30))
~~~
> Siffran är bara så bra som stopptiden du stoppar in. Mät den på den färdiga maskinen, med tyngsta lasten och högsta hastigheten, och mät igen varje år. Använd den gällande versionen av standarderna, och låt en behörig person godkänna resultatet.
? En leverantör säger: "Vår robot är en cobot, så det behövs ingen riskbedömning." Vad svarar du?
- Toppen
+ Verktyget, detaljen och uppgiften avgör, så den behövs alltid
- Bara om den är målad gul
= Roboten är en del. Faran finns i helheten.
? Någon måste gå in och rengöra gripdonet. Vilket är rätt sätt?
- Trycka på paus
+ Använda den låsta grinden, och ta med nyckeln så att ingen kan starta
- Vara snabb
= Den som är inne måste äga kontrollen över starten.
? Efter ett år stannar roboten 0,1 sekunder senare. Vad betyder det för ljusridån?
- Inget
+ Den kan sitta för nära, eftersom avståndet räknas ut från stopptiden
- Den blir känsligare
= 0,1 s är 160–200 mm. Därför kontrolleras stopptiden regelbundet.
#! project-robot-cell | Projekt: konstruera en robotcell | 480
En verkstad vill automatisera laddningen av en maskin. Detaljer på 4 kg kommer i lådor, 400 per skift. I dag gör en person det, och har ont i axeln.
~~~do Lämna ett förslag
- Krav: takttid, varianter, kvalitet, utrymme och vad som händer när det stannar
- Val av robot: räckvidd, last inklusive gripdon, och minst 20 procents marginal
- Ritning av cellen med gripdon, fixtur, staket, dörrar och ljusridå med uträknat avstånd
- Cykeln i ett tidsdiagram: robot, maskin och gripdon. Var är flaskhalsen?
- Signallista mellan robot och PLC, med handskakning
- Riskbedömning med minst 15 faror, och hur var och en minskas
- Kalkyl: kostnad, besparing och återbetalningstid. Ta med den förbättrade arbetsmiljön
~~~
~~~do Simulera
- Visa i simulering att den når överallt och håller takttiden
- Testa fem fel: ingen detalj, tappad detalj, öppen dörr, ingen luft och ett nödstopp mitt i rörelsen
~~~
? Lasten är 4 kg och gripdonet väger 3 kg. Räcker en robot för 7 kg?
- Ja, precis
+ Nej, du behöver marginal och måste kontrollera tyngdpunkten också
- Ja, om den går långsamt
= Diagrammet i databladet visar hur den tillåtna lasten sjunker när tyngdpunkten är långt ut.
=== Planering, reglering, seende och ROS 2. För dig som utvecklar robotar och leder projekt.
+++ Självständighet
## path-planning | Hitta vägen förbi hinder | 40
En mobil robot i ett lager får en karta med fria och blockerade rutor. Vilken väg är kortast?
**Bredden först** (breadth-first search) sprider sig som ringar på vatten och hittar alltid den kortaste vägen när varje steg kostar lika mycket. **A\*** är smartare: den provar först rutor där `vägen hittills + en gissning av resten` är minst. Om gissningen aldrig är för hög är svaret fortfarande det kortaste, men mycket färre rutor undersöks.
För armar med sex leder är rummet för stort för rutor. Där låter metoder som **RRT** ett träd av slumpvisa punkter växa fram, utan att krocka.
Ge roboten marginal. Gör hindren större på kartan med halva robotens bredd, så kan du behandla den som en punkt.
~~~py Skriv `steps(grid)` som returnerar antalet steg i den kortaste vägen från `S` till `G`, eller `None` om det inte finns någon väg. `#` är blockerat. Bara upp, ner, vänster och höger. Använd `deque` och bredden först.
from collections import deque

grid = ["S.#.",
        "..#G",
        "...."]

def steps(grid):
    return None

print(steps(grid))
--- check
assert steps(["S.#.", "..#G", "...."]) == 6, f'Den kortaste vägen är 6 steg, men du fick {steps(["S.#.", "..#G", "...."])}.'
assert steps(["S#G", ".#.", ".#."]) is None, 'Väggen är hel, så svaret ska vara None.'
assert steps(["SG"]) == 1, 'Bredvid varandra är ett steg.'
big = ["S" + "." * 59] + ["." * 60] * 58 + ["." * 59 + "G"]
import time; t = time.perf_counter(); r = steps(big); assert r == 118, f'På en tom karta 60 × 60 är det 118 steg, inte {r}.'
assert time.perf_counter() - t < 3, 'Det går för långsamt. Markera varje ruta som besökt när du lägger den i kön.'
--- solution
from collections import deque

grid = ["S.#.",
        "..#G",
        "...."]

def steps(grid):
    start = next((r, c) for r, row in enumerate(grid) for c, x in enumerate(row) if x == "S")
    queue, seen = deque([(start, 0)]), {start}
    while queue:
        (r, c), n = queue.popleft()
        if grid[r][c] == "G":
            return n
        for r2, c2 in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= r2 < len(grid) and 0 <= c2 < len(grid[r2]) and grid[r2][c2] != "#" and (r2, c2) not in seen:
                seen.add((r2, c2))
                queue.append(((r2, c2), n + 1))
    return None

print(steps(grid))
~~~
? När hittar A* den kortaste vägen?
- Alltid
+ När gissningen av återstående avstånd aldrig är för hög
- Bara utan hinder
= En för hög gissning kan få den att missa den bästa vägen. Fågelvägen är alltid säker.
? Varför görs hindren större på kartan?
+ Så att en robot med bredd kan planeras som en punkt
- För att göra kartan finare
- För att spara minne
= Annars planerar den genom öppningar där den fastnar.
? En person kliver ut framför roboten. Vad ansvarar för stoppet?
- Vägplaneraren
+ En säkerhetsfunktion med certifierad skanner, oberoende av planeringen
- Kartan
= Planeringen är till för effektivitet. Skyddet av människor måste fungera även när planeraren kraschar.
## control-and-filters | Återkoppling och brusiga givare | 40
En robot som balanserar eller följer en linje lever på återkoppling. Mätvärdena är brusiga, så de filtreras först.
Det enklaste filtret blandar det gamla värdet med det nya:
```
estimate = estimate + k * (measurement - estimate)
```
Ett litet `k` ger ett lugnt men långsamt värde. Ett stort `k` är snabbt men brusigt. Ett **Kalmanfilter** är samma idé, men det räknar ut det bästa `k` i varje ögonblick, utifrån hur osäker förutsägelsen är jämfört med mätningen.
**Sensorfusion** kombinerar givare som är bra på olika saker. Ett gyroskop är exakt på kort sikt men driver. En accelerometer är brusig men driver aldrig. Tillsammans blir de en bra lutningsgivare. För läget kombineras hjul, laser och kamera på samma sätt.
~~~py Skriv ett Kalmanfilter för ett tal. Varje steg: osäkerheten `p` växer först med `q`. Sedan är `k = p / (p + r)`, uppskattningen flyttas med `k` gånger skillnaden, och `p` krymper till `(1 - k) * p`. Returnera alla uppskattningar.
def kalman(measurements, start, p, q, r):
    return measurements

data = [10.4, 9.7, 10.2, 9.9, 10.3, 9.8]
print([round(x, 2) for x in kalman(data, 0, 100, 0.01, 1)])
--- check
g = kalman([10, 10], 0, 1, 0, 1)
assert abs(g[0] - 5) < 1e-9, f'Med p = 1, q = 0 och r = 1 är k 0.5, och den första uppskattningen är 5, inte {g[0]}.'
assert abs(g[1] - 20 / 3) < 1e-6, f'I andra steget är p 0.5 och k 1/3. Uppskattningen ska vara 6.667, inte {g[1]:.3f}. Glöm inte att uppdatera p.'
import random; random.seed(1); m = [10 + random.gauss(0, 1) for _ in range(200)]
e = kalman(m, 0, 100, 0.0001, 1); assert abs(e[-1] - 10) < 0.3, 'Efter 200 mätningar ska uppskattningen vara nära 10.'
g = kalman([4], 0, 0, 1, 1); assert abs(g[0] - 2) < 1e-9, 'Lägg till q till p innan du räknar ut k.'
--- solution
def kalman(measurements, start, p, q, r):
    estimate, result = start, []
    for m in measurements:
        p += q
        k = p / (p + r)
        estimate += k * (m - estimate)
        p *= 1 - k
        result.append(estimate)
    return result

data = [10.4, 9.7, 10.2, 9.9, 10.3, 9.8]
print([round(x, 2) for x in kalman(data, 0, 100, 0.01, 1)])
~~~
? Givaren är mycket brusig (stort r). Vad gör filtret?
- Litar mer på den
+ Litar mer på sin egen förutsägelse
- Stannar
= k blir litet, så varje mätning flyttar bara uppskattningen lite.
? Roboten mäter sitt läge bara genom att räkna hjulvarv. Vad händer med tiden?
+ Felet växer, för varje slirning läggs till
- Inget
- Det blir noggrannare
= Det kallas drift. Den måste rättas med något som ser omgivningen.
? Vad gör en hårt filtrerad signal i en reglerkrets?
- Bara gott
+ Den kommer sent, och fördröjningen kan få kretsen att svänga
- Den drar mer ström
= Filtrering och svarstid är alltid en avvägning.
## robot-vision | Ge roboten ögon | 40
En kamera gör det möjligt för roboten att plocka detaljer som ligger var som helst. Kedjan har fyra länkar, och den är så stark som den svagaste:
1. **Ljus.** Den viktigaste delen, och den som oftast glöms. Fast belysning slår en smart algoritm.
2. **Bild.** Upplösning: hur många pixlar per millimeter? Ha en marginal på minst tre pixlar för det minsta du måste se.
3. **Hitta.** Tröskelvärden och former för enkla detaljer, tränade nätverk för varierande.
4. **Kalibrera.** Gör om pixlar till millimeter i robotens arbetsobjekt.
En kalibrering av ett plant bord kan göras med tre kända punkter. Kontrollera alltid med en **fjärde** som inte användes i beräkningen.
Tränade nätverk är starka men kan ha fel med stor självsäkerhet. Testa med bilder från den riktiga miljön, räkna både missade och falska träffar och bestäm vad roboten gör när den är osäker.
~~~py Kameran sitter rakt ovanför bordet, utan vridning. Två märken är kända i både pixlar och millimeter. Skriv `calibrate(p1, w1, p2, w2)` som returnerar en funktion från pixel till millimeter. Skalan kan vara olika och till och med negativ i x och y.
def calibrate(p1, w1, p2, w2):
    def to_mm(px, py):
        return px, py
    return to_mm

f = calibrate((100, 100), (0, 200), (500, 500), (200, 0))
print(f(300, 300))
--- check
f = calibrate((100, 100), (0, 200), (500, 500), (200, 0))
def near(g, w): return all(abs(a - b) < 1e-6 for a, b in zip(g, w))
assert near(f(100, 100), (0, 200)) and near(f(500, 500), (200, 0)), 'De två märkena själva ska bli rätt.'
assert near(f(300, 200), (100, 150)), f'Pixel (300, 200) ska bli (100, 150) mm, men du fick {f(300, 200)}. Tänk på att y går nedåt i bilden.'
assert near(calibrate((0, 0), (10, 10), (100, 200), (20, 50))(50, 50), (15, 20)), 'Skalorna i x och y kan vara olika.'
--- solution
def calibrate(p1, w1, p2, w2):
    sx = (w2[0] - w1[0]) / (p2[0] - p1[0])
    sy = (w2[1] - w1[1]) / (p2[1] - p1[1])
    def to_mm(px, py):
        return w1[0] + (px - p1[0]) * sx, w1[1] + (py - p1[1]) * sy
    return to_mm

f = calibrate((100, 100), (0, 200), (500, 500), (200, 0))
print(f(300, 300))
~~~
? Kameran hittar rätt på morgonen men inte på eftermiddagen. Vad misstänker du?
- Roboten är trött
+ Solljus från ett fönster ändrar bilden
- Programmet är för gammalt
= Skärma av stationen och använd eget ljus. Det är billigare än en bättre algoritm.
? Hur kontrollerar du en kalibrering?
- Med samma punkter igen
+ Med en punkt som inte användes
- Genom att titta på koden
= Punkterna du räknade från blir alltid bra. De bevisar inget.
? Nätverket säger "99 procent säkert" och har fel. Vad lär det dig?
- Att det måste slängas
+ Att självsäkerhet inte är samma sak som att ha rätt, så kontrollera med en givare i gripdonet
- Att det krävs 100 procent
= Bygg cellen så att en felaktig träff märks och inte gör skada.
## ros2 | ROS 2: robotar byggda av delar | 40
**ROS 2** är ett ramverk som låter robotens delar prata med varandra. Det används i forskning och allt mer i produkter. Fyra idéer räcker att börja med:
- **Nod** (node): ett program som gör en sak, till exempel läser lasern
- **Ämne** (topic): en ström av meddelanden. Vem som helst kan publicera och vem som helst kan lyssna
- **Tjänst** (service): en fråga med ett snabbt svar
- **Åtgärd** (action): ett längre jobb med förlopp, som går att avbryta, till exempel "kör till köket"
```
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32

class Guard(Node):
    def __init__(self):
        super().__init__("guard")
        self.pub = self.create_publisher(Float32, "speed", 10)
        self.create_subscription(Float32, "distance", self.on_distance, 10)

    def on_distance(self, msg):
        speed = Float32()
        speed.data = 0.0 if msg.data < 0.5 else 0.3
        self.pub.publish(speed)
```
**QoS** bestämmer hur meddelanden levereras. Givardata får tappa ett meddelande, men ett kommando måste komma fram. Om de två sidorna begär olika saker hör de inte varandra alls, utan felmeddelande. Det är den vanligaste fällan för nybörjare.
**tf2** håller reda på alla koordinatsystem över tid, precis matematiken från lektionen om koordinatsystem.
~~~py Bygg hjärtat i det: en liten meddelandebuss. `subscribe(topic, function)` registrerar en lyssnare, och `publish(topic, message)` anropar alla som lyssnar på det ämnet. Returvärdet är hur många som nåddes.
class Bus:
    def subscribe(self, topic, function):
        pass

    def publish(self, topic, message):
        return 0

bus = Bus()
bus.subscribe("distance", lambda d: print("stop" if d < 0.5 else "go"))
bus.publish("distance", 0.3)
--- check
b = Bus(); a = []; c = []
b.subscribe("x", a.append); b.subscribe("x", c.append); b.subscribe("y", lambda m: a.append("wrong"))
n = b.publish("x", 7)
assert a == [7] and c == [7], 'Båda lyssnarna på x ska få meddelandet, och den på y ska inte få det.'
assert n == 2, f'publish ska returnera antalet som nåddes, 2, men gav {n}.'
assert b.publish("nobody", 1) == 0, 'Ett ämne utan lyssnare är inget fel. Returnera 0.'
assert Bus().publish("x", 1) == 0, 'Varje buss ska ha en egen lista. Skapa den i __init__, inte i klassen.'
--- solution
class Bus:
    def __init__(self):
        self.listeners = {}

    def subscribe(self, topic, function):
        self.listeners.setdefault(topic, []).append(function)

    def publish(self, topic, message):
        for function in self.listeners.get(topic, []):
            function(message)
        return len(self.listeners.get(topic, []))

bus = Bus()
bus.subscribe("distance", lambda d: print("stop" if d < 0.5 else "go"))
bus.publish("distance", 0.3)
~~~
? "Kör till laddaren" tar två minuter och måste gå att avbryta. Vad använder du?
- Ett ämne (topic)
- En tjänst (service)
+ En åtgärd (action)
= Åtgärder rapporterar förlopp och kan avbrytas. En tjänst är till för korta frågor med snabba svar.
? En nod publicerar, men en annan tar inte emot något. Båda använder rätt namn. Vad kontrollerar du?
- Robotens färg
+ Att QoS-inställningarna passar ihop: ros2 topic info -v
- Att Python är installerat
= Olika krav på leveransen ger tystnad, inte ett felmeddelande.
? Vad vinner man på att dela en robot i noder?
+ Delar kan bytas, testas och startas om en i taget
- Färre filer
- Högre toppfart
= Lasern kan bytas mot en inspelning, och allt annat kan testas vid ett skrivbord.
#! project-autonomous-robot | Slutprojekt: en självständig robot | 1200
Bygg en robot som på egen hand levererar något från ett rum till ett annat, i simulering eller på riktigt. Den måste klara en stol som har flyttats och en person som kommer i vägen.
~~~do Bygg
- En modell eller en riktig robot med hjul, en avståndsgivare och en dator
- En karta, lokalisering och vägplanering, din egen eller med navigeringspaketet i ROS 2
- En tillståndsmaskin: väntar, kör, väjer, fast, laddar, stoppad
- En stoppfunktion som fungerar även om huvudprogrammet har kraschat
- Inspelning av givardata, så att fel kan spelas upp igen vid ett skrivbord
~~~
~~~do Bevisa det
- Skriv kraven först: hur ofta måste den lyckas, hur snabbt, hur nära människor?
- Kör minst 50 leveranser och redovisa andelen som lyckades, med orsakerna till misslyckandena
- Gör en riskbedömning, och låt en utomstående försöka lura roboten under uppsikt
- Förbättra den vanligaste orsaken och mät igen
- Skriv en teknisk rapport på tio sidor och håll en demonstration
~~~
? Roboten lyckas 47 gånger av 50. Hur beskriver du resultatet?
- Den fungerar
+ 94 procent i vårt test, med de tre misslyckandena och deras orsaker beskrivna
- Det är ett misslyckande
= Siffror med villkor och orsaker låter andra avgöra om det är tillräckligt bra för deras användning.
