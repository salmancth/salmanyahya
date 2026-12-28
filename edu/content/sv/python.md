title: Python
short: Lär dig Python från första raden till testade och dokumenterade program. Skriv och kör riktig kod på varje sida, med automatisk rättning.
intro: Python läses nästan som engelska och används till allt från skolprojekt till fabriksdata. Du skriver riktig kod från första lektionen, och sidan rättar den åt dig.
need: Bara webbläsaren. Från nivån Yrke är det bra att även installera Python på din egen dator.
outcomes: skriva program som löser ett problem du beskriver med egna ord; läsa, städa och sammanfatta data från filer och givare; hitta och rätta fel utan att gissa; testa din kod så att andra vågar ändra i den; använda databaser och webbtjänster; planera, bygga och lämna över ett litet system
=== Dina första program. Du behöver inga förkunskaper, bara nyfikenhet.
## first-program | Ditt första program | 15
Ett program är en lista med instruktioner. Datorn följer dem uppifrån och ner, en rad i taget, precis som de är skrivna.
`print()` visar något på skärmen. Text ska stå inom citattecken, så att Python kan skilja den från kommandon.
```
print("Hello!")
print("I am learning Python.")
```
En **variabel** är ett namn på ett värde. Du väljer namnet, och `=` lägger värdet där. Sedan kan du använda namnet i stället för värdet.
```
robot = "Rosie"
print("My robot is called", robot)
```
~~~py Ge din egen robot ett namn i variabeln `robot`, och skriv ut en rad som hälsar på den. Namnet måste finnas i texten som skrivs ut.
robot = ""
print("Hello")
--- check
assert isinstance(robot, str) and robot.strip(), 'Skriv ett namn mellan citattecknen efter robot ='
assert robot in out, 'Namnet skrivs inte ut än. Lägg till ett kommatecken och ordet robot inne i print().'
--- solution
robot = "Rosie"
print("Hello", robot)
~~~
### När det blir fel
Du kommer att se felmeddelanden varje dag, och det gör även de som har programmerat i tjugo år. Ett felmeddelande är hjälp: det säger vilken rad det gäller och vad Python inte förstod. Ta bort ett citattecken här ovanför, tryck på Kör och läs vad det står.
? Vad gör raden age = 12?
- Den frågar om age är 12
+ Den sparar värdet 12 under namnet age
- Den skriver ut 12
= Ett likhetstecken betyder "spara det här värdet under det här namnet".
? Varför ger print(Hello) ett fel, men inte print("Hello")?
- Hello är för kort
- print fungerar bara med tal
+ Utan citattecken letar Python efter en variabel som heter Hello
= Text behöver citattecken. Utan dem tror Python att det är ett namn som du har hittat på tidigare.
? I vilken ordning kör Python raderna?
+ Uppifrån och ner
- Den kortaste raden först
- I vilken ordning som helst
= Uppifrån och ner, en rad i taget. Därför måste en variabel få ett värde innan den används.
## numbers-and-text | Tal och text | 15
Python räknar med `+`, `-`, `*` och `/`. Två till är användbara: `//` delar och kastar bort decimalerna, och `%` ger det som blir över.
```
print(17 / 5)     # 3.4
print(17 // 5)    # 3
print(17 % 5)     # 2
```
Varje värde har en **typ**. `12` är ett heltal (`int`), `3.5` ett decimaltal (`float`) och `"12"` är text (`str`), även om det ser ut som ett tal. `int("12")` gör om text till ett tal.
En **f-sträng** sätter in värden i text. Skriv `f` före citattecknet och namnet inom klammerparenteser.
```
name = "Alex"
points = 7
print(f"{name} has {points} points and needs {10 - points} more.")
```
~~~py En film är 135 minuter lång. Räkna ut `hours` och `minutes` med `//` och `%`, och skriv ut `2 h 15 min`.
length = 135
hours = 0
minutes = 0
print(f"{hours} h {minutes} min")
--- check
assert hours == 2, 'hours ska vara 2. Använd // för att se hur många hela gånger 60 går i längden.'
assert minutes == 15, 'minutes ska vara 15. Använd % för att få det som blir över.'
assert '2 h 15 min' in out, 'Skriv ut svaret som 2 h 15 min.'
assert '//' in src and '%' in src, 'Låt Python räkna ut det med // och %, så att det fungerar för alla filmer.'
--- solution
length = 135
hours = length // 60
minutes = length % 60
print(f"{hours} h {minutes} min")
~~~
? Vad är 23 % 10?
- 2
+ 3
- 2.3
= 10 går två gånger i 23, och 3 blir över.
? Vad är "2" + "3" i Python?
- 5
+ "23"
- Ett fel
= Båda är text, och + sätter ihop text. Skriv int("2") + int("3") för att räkna.
? Du vill skriva ut värdet på variabeln temp i en mening. Vilken rad fungerar?
- print("Det är {temp} grader")
+ print(f"Det är {temp} grader")
- print("Det är temp grader")
= Bokstaven f före citattecknet gör att Python byter ut {temp} mot värdet.
## decisions | Fatta beslut | 15
Ett program blir intressant när det kan välja. `if` kör de indragna raderna bara när villkoret är sant. `elif` provar ett annat villkor, och `else` tar allt som är kvar.
```
temperature = 31
if temperature > 30:
    print("Too hot")
elif temperature < 10:
    print("Too cold")
else:
    print("Just right")
```
Mellanslagen i början av raden är viktiga. De visar vad som hör till `if`. Använd fyra mellanslag.
Jämför med `==` (lika med), `!=` (inte lika med), `<`, `>`, `<=` och `>=`. Sätt ihop villkor med `and`, `or` och `not`.
~~~py För att få åka en karusell måste du vara minst 140 cm lång, eller minst 120 cm tillsammans med en vuxen. Sätt `allowed` till `True` eller `False` för vilka värden som helst.
height = 125
with_adult = True

allowed = False
print(allowed)
--- check
def _try(h, w):
    import io, contextlib, re
    code = re.sub(r'(?m)^height\s*=.*$', f'height = {h}', re.sub(r'(?m)^with_adult\s*=.*$', f'with_adult = {w}', src))
    n = {}
    with contextlib.redirect_stdout(io.StringIO()): exec(code, n)
    return n['allowed']
for h, w, r in ((125, True, True), (125, False, False), (140, False, True), (119, True, False), (120, True, True), (180, True, True)):
    assert bool(_try(h, w)) == r, f'Med height {h} och with_adult {w} ska svaret vara {r}.'
--- solution
height = 125
with_adult = True

if height >= 140:
    allowed = True
elif height >= 120 and with_adult:
    allowed = True
else:
    allowed = False
print(allowed)
~~~
? Vad är skillnaden mellan = och ==?
+ = sparar ett värde, == frågar om två värden är lika
- Det är ingen skillnad
- == är bara för text
= Att blanda ihop dem är ett av de vanligaste misstagen i all programmering.
? age = 15. Vad blir age >= 13 and age < 18?
+ True
- False
- 15
= Båda villkoren är sanna, så hela uttrycket är sant.
? Flera elif-villkor är sanna samtidigt. Vad körs?
- Alla
+ Bara det första som är sant
- Det sista
= Python stannar vid den första träffen, så sätt det mest specifika villkoret först.
## loops | Upprepa saker | 20
En **loop** upprepar rader. Använd `for` när du vet vad du ska gå igenom, och `while` när du upprepar tills något händer.
```
for n in range(1, 4):
    print("Lap", n)       # Lap 1, Lap 2, Lap 3

battery = 100
while battery > 20:
    battery = battery - 30
print("Time to charge:", battery)
```
`range(1, 4)` ger 1, 2 och 3. Slutet räknas inte med. Ett mycket vanligt mönster är att börja med summan noll och lägga till något på varje varv.
~~~py Lägg ihop alla tal från 1 till 100 i variabeln `total`. Det berättas att matematikern Gauss gjorde det i huvudet som barn.
total = 0

print(total)
--- check
assert total != 4950, 'Nästan! range stannar före sluttalet, så 100 är inte med än.'
assert total == 5050, 'Summan ska bli 5050. Gå igenom range(1, 101) och lägg varje tal till total.'
assert 'for' in src or 'while' in src, 'Använd en loop, så att programmet klarar vilket sluttal som helst.'
--- solution
total = 0
for n in range(1, 101):
    total = total + n
print(total)
~~~
~~~py Skriv ut talen 1 till 15, ett per rad. Men skriv `Fizz` i stället för tal som är delbara med 3, `Buzz` för dem som är delbara med 5 och `FizzBuzz` när båda stämmer.
for n in range(1, 16):
    print(n)
--- check
w = ['FizzBuzz' if n % 15 == 0 else 'Fizz' if n % 3 == 0 else 'Buzz' if n % 5 == 0 else str(n) for n in range(1, 16)]
g = out.split()
assert len(g) == 15, f'Det ska vara 15 rader, men det är {len(g)}.'
for i, (a, b) in enumerate(zip(g, w), 1): assert a == b, f'Rad {i} ska vara {b}, men är {a}.'
--- solution
for n in range(1, 16):
    if n % 15 == 0:
        print("FizzBuzz")
    elif n % 3 == 0:
        print("Fizz")
    elif n % 5 == 0:
        print("Buzz")
    else:
        print(n)
~~~
? Vilka tal ger range(5)?
- 1, 2, 3, 4, 5
+ 0, 1, 2, 3, 4
- 0, 1, 2, 3, 4, 5
= Den börjar på 0 och stannar före 5. Det blir fem tal.
? En while-loop stannar aldrig. Vad är den vanligaste orsaken?
- Datorn är för snabb
+ Inget i loopen ändrar villkoret
- Loopen har för många rader
= Något inuti måste förr eller senare göra villkoret falskt.
? Du vill göra något en gång för varje namn i en lista. Vilken loop passar bäst?
+ for
- while
= for går igenom namnen av sig själv, så det finns ingen räknare att glömma.
## functions | Bygg egna kommandon | 20
En **funktion** är en bit kod med ett namn. Du skriver den en gång och använder den många gånger. Värden går in genom parenteserna, och `return` skickar tillbaka svaret.
```
def area(width, height):
    return width * height

print(area(3, 4))       # 12
print(area(10, 2.5))    # 25.0
```
`print` och `return` är inte samma sak. `print` visar något för en människa. `return` ger värdet till resten av programmet, som kan räkna vidare med det.
En bra funktion gör en sak och har ett namn som säger vad. Då går programmet att läsa nästan som en text.
~~~py Skriv funktionen `fahrenheit(c)` som gör om Celsius till Fahrenheit. Multiplicera med 1.8 och lägg till 32.
def fahrenheit(c):
    pass

print(fahrenheit(20))
--- check
r = fahrenheit(20)
assert r is not None, 'Funktionen ger inget tillbaka. Använd return.'
assert abs(r - 68) < 1e-9, f'20 °C är 68 °F, men funktionen ger {r}.'
assert abs(fahrenheit(-40) + 40) < 1e-9, 'Minus 40 är lika på båda skalorna. Kontrollera formeln.'
--- solution
def fahrenheit(c):
    return c * 1.8 + 32

print(fahrenheit(20))
~~~
? Vad ger en funktion utan return tillbaka?
- 0
+ None
- Ett fel
= None betyder "inget värde". Det är en vanlig överraskning när return har glömts bort.
? Varför lägga kod i en funktion i stället för att kopiera den?
- Den går fortare
+ Ett fel behöver bara rättas på ett ställe
- Python kräver det
= Kopior glider isär. Med en funktion finns en enda sanning.
? def greet(name): … Vad kallas name?
+ En parameter
- En loop
- En kommentar
= Parametern är namnet inne i funktionen. Värdet som du skickar in kallas argument.
#! project-guessing-game | Projekt: gissa talet | 45
Nu sätter du ihop allt: variabler, beslut, loopar och funktioner. Datorn tänker på ett tal och ger ledtrådar tills spelaren hittar det.
I webbläsaren är spelaren en lista med gissningar, så att du kan testa spelet om och om igen med samma värden. På din egen dator kan du använda `input()` i stället.
~~~py Gör klart `play(secret, guesses)`. Skriv ut `higher` när gissningen är för låg, `lower` när den är för hög och `right` när den är rätt. Sluta vid rätt gissning och returnera antalet gissningar. Returnera `0` om spelaren aldrig hittar talet.
def play(secret, guesses):
    for guess in guesses:
        print(guess)
    return 0

print(play(7, [5, 9, 7, 1]))
--- check
import io, contextlib
def _p(s, g):
    b = io.StringIO()
    with contextlib.redirect_stdout(b): r = play(s, g)
    return r, [w for w in b.getvalue().split() if w in ('higher', 'lower', 'right')]
r, w = _p(7, [5, 9, 7, 1])
assert w[:2] == ['higher', 'lower'], 'Ledtrådarna för 5 och 9 ska vara higher och sedan lower.'
assert w == ['higher', 'lower', 'right'], 'Spelet ska skriva ut right och sedan sluta.'
assert r == 3, f'Tre gissningar användes, men funktionen returnerade {r}.'
assert _p(4, [1, 2])[0] == 0, 'När ingen hittar talet ska du returnera 0.'
--- solution
def play(secret, guesses):
    count = 0
    for guess in guesses:
        count += 1
        if guess < secret:
            print("higher")
        elif guess > secret:
            print("lower")
        else:
            print("right")
            return count
    return 0

print(play(7, [5, 9, 7, 1]))
~~~
~~~do Gör det till ditt eget
- Installera Python från python.org, eller använd en skoldator som har det
- Spara spelet som `game.py` och kör det med `python game.py`
- Låt datorn välja talet med `random.randint(1, 100)` och spelaren gissa med `int(input("Your guess: "))`
- Låt någon annan spela medan du tittar på utan att säga något. Skriv upp var det tar stopp
- Ändra en sak som gjorde spelet bättre, och berätta varför
~~~
=== Samla data, läs filer och hitta fel. Det här är vardagen för alla som programmerar i Python.
## lists-and-dictionaries | Listor och ordböcker | 25
En **lista** håller många värden i ordning. En **ordbok** (dictionary) håller värden under namn, som kallas nycklar. Med de två kan du beskriva det mesta i verkligheten.
```
temps = [21.5, 22.0, 19.8]
temps.append(23.1)
print(temps[0], temps[-1], len(temps))   # 21.5 23.1 4

machine = {"name": "Pump 3", "running": True}
machine["hours"] = 1250
print(machine["name"], machine.get("owner", "unknown"))
```
Platserna börjar på 0, och `-1` är den sista. `machine["owner"]` skulle ge ett fel, eftersom nyckeln saknas. `get` ger ett reservvärde i stället.
En **listbyggare** (list comprehension) skapar en ny lista på en rad. Läs den från mitten: för varje `t`, om det är över 21, ta med det.
```
warm = [t for t in temps if t > 21]
```
~~~py Räkna hur många gånger varje ord förekommer. `count_words("a b a")` ska ge `{"a": 2, "b": 1}`. Stora och små bokstäver räknas som samma ord.
def count_words(text):
    result = {}

    return result

print(count_words("To be or not to be"))
--- check
assert count_words("a b a") == {"a": 2, "b": 1}, 'a b a ska ge a: 2 och b: 1. Gå igenom text.split().'
assert count_words("To be or not to be") == {"to": 2, "be": 2, "or": 1, "not": 1}, 'To och to är samma ord. Använd lower().'
assert count_words("") == {}, 'En tom text ska ge en tom ordbok.'
--- solution
def count_words(text):
    result = {}
    for word in text.lower().split():
        result[word] = result.get(word, 0) + 1
    return result

print(count_words("To be or not to be"))
~~~
? När är en ordbok bättre än en lista?
- När ordningen är viktigast
+ När du slår upp saker med ett namn
- När det bara finns tal
= En ordbok hittar värdet direkt från nyckeln, hur många det än är.
? a = [1, 2]; b = a; b.append(3). Vad är a?
- [1, 2]
+ [1, 2, 3]
= a och b är två namn på samma lista. Använd a.copy() när du vill ha en egen.
? Vad ger [x * 2 for x in [1, 2, 3]]?
+ [2, 4, 6]
- [1, 2, 3, 1, 2, 3]
- 12
= Varje värde dubblas och läggs i en ny lista.
## files-and-data | Läs och städa data från filer | 25
Data från verkligheten är stökig. Det finns tomma rader, felaktiga tecken och värden som saknas. Det mesta av arbetet i ett dataprojekt är att städa.
`with open(...)` öppnar en fil och stänger den när du är klar, även om något går fel på vägen.
```
with open("log.txt", encoding="utf-8") as f:
    for line in f:
        print(line.strip())
```
`strip()` tar bort mellanslag och radbrytningar i ändarna. `split(";")` delar raden i bitar. För riktiga CSV-filer finns modulen `csv`, som även hanterar citattecken rätt, och för JSON finns `json`.
~~~py Filen har mätvärden som `time;value`. Returnera medelvärdet av de värden som går att läsa. Hoppa över tomma rader och rader där värdet inte är ett tal.
with open("temp.csv", "w", encoding="utf-8") as f:
    f.write("time;value\n08:00;20.5\n09:00;error\n\n10:00;21.5\n11:00;24.0\n")

def average(path):
    values = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            pass
    return 0

print(average("temp.csv"))
--- check
assert abs(average("temp.csv") - 22) < 1e-9, f'Medelvärdet ska vara 22.0, men funktionen ger {average("temp.csv")}.'
open("b.csv", "w").write("time;value\n1;4\n2;-\n3;8\n")
assert average("b.csv") == 6, 'Det fungerar inte med en annan fil. Använd path, inte namnet på den första filen.'
open("c.csv", "w").write("time;value\n1;x\n")
try: z = average("c.csv")
except ZeroDivisionError: raise AssertionError('En fil utan läsbara värden får programmet att dela med noll. Bestäm vad du ska returnera då, till exempel None.')
--- solution
with open("temp.csv", "w", encoding="utf-8") as f:
    f.write("time;value\n08:00;20.5\n09:00;error\n\n10:00;21.5\n11:00;24.0\n")

def average(path):
    values = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            parts = line.strip().split(";")
            if len(parts) != 2:
                continue
            try:
                values.append(float(parts[1]))
            except ValueError:
                continue
    if not values:
        return None
    return sum(values) / len(values)

print(average("temp.csv"))
~~~
> Kasta aldrig data i tysthet. Räkna hur många rader du hoppade över och visa det. Tio rader av en miljon är normalt, men hälften betyder att något är trasigt.
? Varför skriver man encoding="utf-8" när man öppnar en fil?
- Filen blir mindre
+ Bokstäver som å, ö och é läses rätt på alla datorer
- Det krävs för tal
= Utan det kan Python använda datorns egen standard, och då beter sig samma program olika på en annan maskin.
? Ett värde saknas i en mätserie. Vilket är det sämsta valet?
- Att hoppa över det och räkna hur många som hoppas över
- Att markera det som saknat
+ Att ersätta det med 0
= Noll är ett riktigt mätvärde. Det drar ner medelvärdet utan att någon märker det.
? Vad gör with-satsen?
+ Den stänger filen av sig själv, även efter ett fel
- Den gör filen skrivskyddad
- Den läser filen två gånger
= Öppna filer som aldrig stängs kan förlora data och blockera andra program.
## errors-and-debugging | Hitta fel utan att gissa | 25
Proffs skriver inte perfekt kod. De är snabba på att ta reda på vad som är fel. Metoden är densamma varje gång:
1. **Läs felmeddelandet nerifrån.** Sista raden säger vad som hände, raderna ovanför säger var.
2. **Få det att hända igen** med så lite kod och data som möjligt.
3. **Bestäm dig för en idé** om orsaken och testa den. Skriv ut värdena som du tror att du känner till.
4. **Ändra en sak i taget**, och kontrollera att felet verkligen är borta.
| Fel | Vad det brukar betyda |
| `NameError` | Ett felstavat namn, eller ett värde som används innan det finns |
| `TypeError` | Två typer som inte passar ihop, till exempel text plus ett tal |
| `IndexError` | En plats efter slutet av listan |
| `KeyError` | En nyckel som saknas i ordboken |
`try` och `except` fångar fel som du **väntar dig**, till exempel en fil som saknas. Fånga exakt rätt typ. Ett ensamt `except:` döljer även felen som du inte tänkte på.
~~~py Funktionen ska returnera det högsta värdet, men den ger fel svar för vissa listor. Ta reda på vilka, och rätta den.
def highest(values):
    best = 0
    for v in values:
        if v > best:
            best = v
    return best

print(highest([3, 9, 4]))
print(highest([-5, -2, -8]))
--- check
assert highest([-5, -2, -8]) == -2, 'Med bara negativa värden blir svaret fortfarande 0. Var kommer nollan ifrån?'
assert highest([3, 9, 4]) == 9 and highest([7]) == 7, 'Den ska fortfarande fungera för vanliga listor.'
--- solution
def highest(values):
    best = values[0]
    for v in values:
        if v > best:
            best = v
    return best

print(highest([3, 9, 4]))
print(highest([-5, -2, -8]))
~~~
? Var börjar du läsa ett långt felmeddelande i Python?
- Längst upp
+ Längst ner
- I mitten
= Sista raden säger vilket fel det är. Gå sedan uppåt tills du hittar en rad i din egen kod.
? Varför är except: pass farligt?
- Det är långsamt
+ Det döljer alla fel, även dem du inte väntade dig
- Det fungerar bara en gång
= Programmet fortsätter med fel data och kraschar mycket senare, där ingen förstår varför.
? Ett fel försvann efter att du ändrade tre saker. Vad vet du?
- Att alla tre behövdes
+ Nästan inget om orsaken
- Att felet inte kan komma tillbaka
= Ångra och ändra en sak i taget. Ett fel som du inte förstår brukar komma tillbaka.
## modules | Använd det andra har byggt | 20
Med Python följer ett stort **standardbibliotek**, och hundratusentals paket kan installeras. `import` gör dem tillgängliga.
```
from datetime import date, timedelta
from collections import Counter
from pathlib import Path

print(date(2026, 3, 1) - timedelta(days=1))    # 2026-02-28
print(Counter("banana").most_common(1))        # [('a', 3)]
print(Path("data/log.csv").suffix)             # .csv
```
Din egen fil är också en modul. Om filen heter `tools.py` kan en annan fil skriva `import tools`. Kod under `if __name__ == "__main__":` körs bara när filen startas direkt, inte när den importeras.
Varje projekt ska ha en egen **virtuell miljö**, så att paket i ett projekt inte stör ett annat.
```
python -m venv .venv
.venv\Scripts\activate          # Windows
source .venv/bin/activate       # Linux och Mac
pip install requests
pip freeze > requirements.txt
```
~~~py Använd `Counter` för att returnera de `n` vanligaste felkoderna, den vanligaste först, som en lista med bara koder.
from collections import Counter

def top(codes, n):
    return codes[:n]

print(top(["E4", "E7", "E4", "E1", "E7", "E4"], 2))
--- check
assert top(["E4", "E7", "E4", "E1", "E7", "E4"], 2) == ["E4", "E7"], 'Svaret ska vara ["E4", "E7"]. most_common(n) ger par med kod och antal.'
assert top(["B", "A", "A"], 1) == ["A"], 'Det ska vara den vanligaste, inte den första i listan.'
--- solution
from collections import Counter

def top(codes, n):
    return [code for code, count in Counter(codes).most_common(n)]

print(top(["E4", "E7", "E4", "E1", "E7", "E4"], 2))
~~~
> Titta innan du installerar. Vem underhåller paketet, när uppdaterades det senast och är namnet stavat exakt rätt? Falska paket med nästan samma namn som ett välkänt är ett verkligt sätt att angripa företag.
? Vad är en virtuell miljö till för?
- Att köra Python i molnet
+ Att hålla isär paketen i olika projekt
- Att göra koden snabbare
= Då kan två projekt använda olika versioner av samma paket.
? När körs koden under if __name__ == "__main__":?
+ När filen startas direkt
- Alltid
- När filen importeras
= Därför går det att importera funktionerna utan att starta hela programmet.
? Vad ska stå i requirements.txt?
- Kundens krav
+ Paketen som programmet behöver, med versioner
- All kod
= Då kan en kollega återskapa samma miljö med ett kommando.
## classes | Beskriv saker med klasser | 25
När data och funktionerna som använder den hör ihop är en **klass** ett bra verktyg. Klassen är ritningen, och varje **objekt** är en sak som byggts efter den.
```
from dataclasses import dataclass

@dataclass
class Tank:
    name: str
    capacity: float
    level: float = 0

    def fill(self, litres):
        if litres < 0:
            raise ValueError("litres must be positive")
        self.level = min(self.capacity, self.level + litres)

    @property
    def percent(self):
        return 100 * self.level / self.capacity

t = Tank("Water", 200)
t.fill(50)
print(t.percent)      # 25.0
```
`self` är objektet självt. `@dataclass` skriver de tråkiga delarna åt dig. Låt klassen skydda sina egna regler: tanken ovan kan aldrig innehålla mer än den rymmer, vem som än använder den.
~~~py Bygg klassen `Account` med metoden `withdraw(amount)`. Den ska ge `ValueError` om beloppet inte är över noll eller är större än saldot.
from dataclasses import dataclass

@dataclass
class Account:
    owner: str
    balance: float = 0

    def deposit(self, amount):
        self.balance += amount

a = Account("Kim", 100)
a.deposit(50)
print(a)
--- check
a = Account("Test", 100)
assert hasattr(a, 'withdraw'), 'Metoden withdraw saknas. Skriv den under deposit, med samma indrag.'
a.withdraw(30)
assert a.balance == 70, f'100 minus 30 är 70, men saldot är {a.balance}.'
for v in (71, 0, -5):
    try: a.withdraw(v)
    except ValueError: pass
    else: raise AssertionError(f'withdraw({v}) ska ge ValueError när saldot är 70.')
assert a.balance == 70, 'Ett uttag som nekas får inte ändra saldot.'
--- solution
from dataclasses import dataclass

@dataclass
class Account:
    owner: str
    balance: float = 0

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("amount must be above zero")
        if amount > self.balance:
            raise ValueError("not enough money")
        self.balance -= amount

a = Account("Kim", 100)
a.withdraw(30)
print(a)
~~~
? Vad är skillnaden mellan en klass och ett objekt?
+ Klassen är ritningen, objektet är en sak som gjorts efter den
- De är samma sak
- Ett objekt kan bara innehålla tal
= Av en klass Tank kan du göra hur många tankar du vill, var och en med sin egen nivå.
? Varför kontrollera värdena inne i klassen?
- Det ser bättre ut
+ Då kan ingen del av programmet ge objektet ett omöjligt läge
- Python kräver det
= Regeln finns på ett ställe och gäller för alla.
? När behövs ingen klass?
- När det finns mycket data
+ När en enkel funktion räcker
- När flera personer arbetar tillsammans
= Bygg inte en klass runt en enda funktion. Enkel kod är lättare att ändra.
#! project-energy-report | Projekt: energirapporten | 90
En fastighetsförvaltare har gett dig en fil med avläsningar från elmätare. De vill veta vilken mätare som använder mest, och om någon avläsning ser fel ut. Det är en typisk första uppgift på ett jobb.
~~~py Skriv `report(rows)`. Varje rad är `(meter, kwh)`. Returnera en ordbok med `total`, namnet på den största förbrukaren i `biggest` och `strange`, en lista med raderna där värdet är negativt eller över 1000. Konstiga värden får inte räknas med i summan.
rows = [("A", 120), ("B", 340), ("A", 130), ("C", -4), ("B", 9999), ("C", 210)]

def report(rows):
    return {"total": 0, "biggest": None, "strange": []}

print(report(rows))
--- check
r = report([("A", 120), ("B", 340), ("A", 130), ("C", -4), ("B", 9999), ("C", 210)])
assert r['strange'] == [("C", -4), ("B", 9999)], 'De konstiga raderna ska vara ("C", -4) och ("B", 9999).'
assert r['total'] == 800, f'Summan ska vara 800, men den är {r["total"]}.'
assert r['biggest'] == 'B', 'B använder mest: 340. Lägg ihop per mätare först.'
r = report([("X", 100), ("Y", 60), ("Y", 60)])
assert r['biggest'] == 'Y', 'Y har två avläsningar på 60, vilket är mer än en på 100. Lägg ihop per mätare.'
e = report([]); assert e['total'] == 0 and e['biggest'] is None, 'En tom fil ska ge total 0 och biggest None.'
--- solution
rows = [("A", 120), ("B", 340), ("A", 130), ("C", -4), ("B", 9999), ("C", 210)]

def report(rows):
    use, strange = {}, []
    for meter, kwh in rows:
        if kwh < 0 or kwh > 1000:
            strange.append((meter, kwh))
            continue
        use[meter] = use.get(meter, 0) + kwh
    biggest = max(use, key=use.get) if use else None
    return {"total": sum(use.values()), "biggest": biggest, "strange": strange}

print(report(rows))
~~~
~~~do Bygg allt på din egen dator
- Läs raderna från en CSV-fil med modulen `csv`
- Ta filnamnet från kommandoraden med `argparse`
- Skriv resultatet till en ny fil, och skriv aldrig över originalet
- Visa hur många rader som lästes och hur många som var konstiga
- Skriv en kort README: vad programmet gör, hur man startar det och ett exempel
- Be någon köra det med bara README som hjälp
~~~
=== Kod som andra litar på: tester, typer, databaser och webbtjänster.
## testing | Tester som gör att du vågar ändra | 30
Ett **test** är kod som kontrollerar annan kod. Poängen är inte att bevisa att den fungerar i dag. Poängen är att du får veta det inom några sekunder när någon förstör den nästa år.
På jobbet är `pytest` det vanliga verktyget. Ett test är en funktion vars namn börjar med `test_`, och `assert` säger vad som måste vara sant.
```
# test_price.py
import pytest
from price import with_vat

def test_adds_25_percent():
    assert with_vat(100) == 125

def test_refuses_negative_price():
    with pytest.raises(ValueError):
        with_vat(-1)
```
Testa **kanterna**: tomt, noll, ett, själva gränsen och precis efter den. Fel bor sällan i mitten.
~~~py Någon annan har skrivit `grade(points)`: 0–49 är `F`, 50–79 är `C`, 80–100 är `A`, och allt annat ska ge `ValueError`. Skriv `test_grade(grade)` som hittar fel. Sidan provar ditt test på en riktig version och fyra trasiga.
def grade(points):
    if not 0 <= points <= 100:
        raise ValueError("0 to 100")
    return "A" if points >= 80 else "C" if points >= 50 else "F"

def test_grade(grade):
    assert grade(60) == "C"

test_grade(grade)
print("The correct version passes")
--- check
def _v(a, c, lo=0, hi=100, strict=True):
    def g(p):
        if strict and not lo <= p <= hi: raise ValueError
        return "A" if a(p) else "C" if c(p) else "F"
    return g
ok = _v(lambda p: p >= 80, lambda p: p >= 50)
try: test_grade(ok)
except BaseException as e: raise AssertionError(f'Ditt test underkänner den riktiga versionen ({type(e).__name__}).')
B = [(_v(lambda p: p > 80, lambda p: p >= 50), 'exakt 80 poäng ger fel betyg'), (_v(lambda p: p >= 80, lambda p: p > 50), 'exakt 50 poäng ger fel betyg'), (_v(lambda p: p >= 80, lambda p: p >= 50, strict=False), 'omöjliga poäng godkänns'), (_v(lambda p: p >= 80, lambda p: p >= 50, hi=99), '100 poäng nekas')]
for g, why in B:
    try: test_grade(g)
    except BaseException: continue
    raise AssertionError(f'Ditt test märker inte versionen där {why}.')
--- solution
def grade(points):
    if not 0 <= points <= 100:
        raise ValueError("0 to 100")
    return "A" if points >= 80 else "C" if points >= 50 else "F"

def test_grade(grade):
    for points, want in [(0, "F"), (49, "F"), (50, "C"), (79, "C"), (80, "A"), (100, "A")]:
        assert grade(points) == want
    for points in (-1, 101):
        try:
            grade(points)
        except ValueError:
            continue
        raise AssertionError(f"{points} godkändes")

test_grade(grade)
print("The correct version passes")
~~~
> När ett fel rapporteras: skriv först ett test som misslyckas på grund av det, och rätta sedan koden. Testet bevisar att du förstod felet, och felet kan aldrig komma tillbaka obemärkt.
? Vilka värden är viktigast att testa för regeln "18 år eller äldre"?
- 5 och 50
+ 17 och 18
- 18 och 80
= Själva gränsen och värdet precis före avslöjar om någon skrev > i stället för >=.
? Vad betyder det att 100 procent av raderna täcks av tester?
- Det finns inga fel
+ Varje rad har körts, men inte att resultatet kontrollerades
- Koden är klar
= Täckning visar vad som inte har testats. Den säger inget om kvaliteten på resten.
? Ett test går ibland igenom och ibland inte. Vad gör du?
- Kör det igen tills det går igenom
+ Tar reda på varför, eller tar bort det
- Struntar i det
= Ett test som ingen litar på lär teamet att strunta i rött. Orsaken är ofta tid, ordning eller delad data.
## readable-code | Kod som andra kan läsa | 25
Kod läses många fler gånger än den skrivs. Nästa läsare är ofta du själv, ett halvår senare.
- **Namn** bär betydelsen. `wait_seconds` slår `t`, och `is_open` slår `flag`.
- **Små funktioner** gör en sak. Om du behöver ordet "och" för att beskriva den, dela den.
- **Returnera tidigt.** Ta hand om undantagen först, så att det normala fallet inte ligger fem nivåer in.
- **Kommentarer säger varför.** Vad koden gör ska synas i koden.
**Typangivelser** berättar vad som går in och vad som kommer ut. Python kontrollerar dem inte när programmet körs, men din editor och verktyg som `mypy` hittar misstag innan dess.
```
def mean(values: list[float]) -> float | None:
    """Return the mean, or None when there are no values."""
    if not values:
        return None
    return sum(values) / len(values)
```
~~~py Funktionen fungerar, men ingen vågar röra den. Skriv om den som `shipping_cost(weight_kg, express)` med samma resultat, utan `if` inuti varandra och med typangivelser på båda parametrarna och resultatet.
def f(w, e):
    if w > 0:
        if w <= 2:
            if e:
                return 99
            else:
                return 49
        else:
            if e:
                return 199
            else:
                return 99
    else:
        raise ValueError("weight")

print(f(1, False), f(5, True))
--- check
import ast, inspect
assert 'shipping_cost' in globals(), 'Funktionen ska heta shipping_cost.'
for w, e, r in ((1, False, 49), (2, True, 99), (2, False, 49), (2.1, False, 99), (5, True, 199)):
    assert shipping_cost(w, e) == r, f'shipping_cost({w}, {e}) ska fortfarande bli {r}.'
for w in (0, -1):
    try: shipping_cost(w, False)
    except ValueError: pass
    else: raise AssertionError('En vikt på noll eller mindre ska fortfarande ge ValueError.')
h = shipping_cost.__annotations__
assert len(h) == 3 and 'return' in h, 'Lägg till typangivelser på weight_kg, express och resultatet (->).'
fn = next(n for n in ast.parse(src).body if isinstance(n, ast.FunctionDef) and n.name == 'shipping_cost')
def nested(n): return any(isinstance(c, ast.If) and any(isinstance(x, ast.If) for b in c.body for x in ast.walk(b)) for c in ast.walk(n))
assert not nested(fn), 'Det finns fortfarande ett if inuti ett if. Kontrollera vikten först och returnera tidigt.'
--- solution
def shipping_cost(weight_kg: float, express: bool) -> int:
    if weight_kg <= 0:
        raise ValueError("weight must be above zero")
    small = weight_kg <= 2
    if express:
        return 99 if small else 199
    return 49 if small else 99

print(shipping_cost(1, False), shipping_cost(5, True))
~~~
? Vilken kommentar är användbar?
- # lägg till 1 till n
+ # givaren skickar sitt första värde två gånger efter omstart
- # loop
= Den förklarar något som inte syns i koden.
? Stoppar Python en funktion som får fel typ jämfört med sin typangivelse?
- Ja, alltid
+ Nej, angivelserna är till för människor och verktyg
= Använd mypy eller din editor för att kontrollera dem. Data utifrån kontrollerar du i själva koden.
? I en kodgranskning ser du en svår rad. Vilken är den bästa kommentaren?
- Det här är dåligt
+ Jag förstår inte den här raden. Vad händer om listan är tom?
- Säg ingenting
= Fråga om koden, inte personen, och var konkret. Då blir granskningen till hjälp.
## databases | Databaser med SQL | 30
När data ska överleva, gå att söka i och delas av många hör den hemma i en **databas**. SQL är språket som nästan alla databaser förstår. SQLite följer med Python och har allt i en fil.
```
import sqlite3
db = sqlite3.connect("plant.db")
db.execute("CREATE TABLE reading (sensor TEXT, value REAL, at TEXT)")
db.execute("INSERT INTO reading VALUES (?, ?, ?)", ("T1", 21.5, "2026-03-01 08:00"))
db.commit()
for row in db.execute("SELECT sensor, AVG(value) FROM reading GROUP BY sensor"):
    print(row)
```
Använd alltid `?` för värden. Om du bygger frågan genom att sätta ihop text kan någon skriva SQL i ett formulärfält och läsa eller radera allt. Det kallas **SQL-injektion**, och har varit ett av de vanligaste säkerhetshålen i årtionden.
Lägg data som hör ihop i en egen tabell och koppla ihop tabellerna med en nyckel. `JOIN` för samman dem igen.
~~~py Skriv en SQL-fråga i `question` som ger rummets namn och den högsta temperaturen per rum, varmaste rummet först.
import sqlite3
db = sqlite3.connect(":memory:")
db.executescript("""
CREATE TABLE room (id INTEGER PRIMARY KEY, name TEXT);
CREATE TABLE reading (room_id INTEGER, temp REAL);
INSERT INTO room VALUES (1, 'Kitchen'), (2, 'Server room'), (3, 'Office');
INSERT INTO reading VALUES (1, 21), (1, 24), (2, 29), (2, 31), (3, 22), (3, 20);
""")

question = "SELECT * FROM room"

for row in db.execute(question):
    print(row)
--- check
want = [('Server room', 31.0), ('Kitchen', 24.0), ('Office', 22.0)]
got = db.execute(question).fetchall()
assert len(got) == 3, f'Det ska vara en rad per rum, men det är {len(got)}. Använd GROUP BY.'
assert all(len(r) == 2 for r in got), 'Varje rad ska ha två värden: namnet och den högsta temperaturen.'
assert sorted(got) == sorted(want), 'Värdena är fel. Koppla reading.room_id till room.id och använd MAX(temp).'
assert got == want, 'Det varmaste rummet ska komma först. Använd ORDER BY ... DESC.'
--- solution
import sqlite3
db = sqlite3.connect(":memory:")
db.executescript("""
CREATE TABLE room (id INTEGER PRIMARY KEY, name TEXT);
CREATE TABLE reading (room_id INTEGER, temp REAL);
INSERT INTO room VALUES (1, 'Kitchen'), (2, 'Server room'), (3, 'Office');
INSERT INTO reading VALUES (1, 21), (1, 24), (2, 29), (2, 31), (3, 22), (3, 20);
""")

question = """
SELECT room.name, MAX(reading.temp) AS highest
FROM reading JOIN room ON room.id = reading.room_id
GROUP BY room.id
ORDER BY highest DESC
"""

for row in db.execute(question):
    print(row)
~~~
? Varför använda ? i stället för att sätta in värdet direkt i SQL-texten?
- Det är kortare
+ Då kan värdet aldrig läsas som SQL
- SQLite kräver det
= Databasen får frågan och värdet var för sig, så en angripare kan inte ändra frågan.
? Vad gör en transaktion?
+ Antingen sparas alla ändringar, eller ingen
- Den gör databasen snabbare
- Den kopierar databasen
= Om strömmen går mellan två steg står du aldrig där med en halv överföring.
? En sökning i en tabell med tio miljoner rader är långsam. Vad provar du först?
- Att köpa en snabbare server
+ Ett index på kolumnen du söker i
- Att ta bort rader
= Utan index läser databasen varje rad. Kontrollera med EXPLAIN vad den verkligen gör.
## web-services | Prata med webbtjänster | 30
Ett **API** låter program prata med varandra. Över webben skickar du en begäran till en adress och får oftast JSON tillbaka.
| Metod | Används för att | Kod | Betyder |
| GET | Läsa | 200 | Allt gick bra |
| POST | Skapa | 201 | Skapat |
| PUT, PATCH | Ändra | 400, 404 | Du frågade fel, eller så finns det inte |
| DELETE | Ta bort | 429, 500, 503 | För många anrop, eller fel hos dem |
```
import requests
r = requests.get("https://api.example.com/v1/readings", params={"sensor": "T1"}, timeout=10)
r.raise_for_status()
data = r.json()
```
Tre regler för verkligheten. Sätt alltid en **tidsgräns** (timeout), annars kan programmet vänta för evigt. **Försök igen** bara vid fel som kan gå över, och vänta längre varje gång. Lita aldrig på svaret: **kontrollera** att fälten finns.
~~~py `fetch()` misslyckas ibland. Skriv `with_retry(fetch, tries, wait)` som försöker igen vid `ConnectionError`, väntar 1, 2, 4 … sekunder mellan försöken genom att anropa `wait(seconds)`, och släpper igenom det sista felet.
def with_retry(fetch, tries=4, wait=lambda s: None):
    return fetch()

calls = []
def shaky():
    calls.append(1)
    if len(calls) < 3:
        raise ConnectionError("no answer")
    return {"temp": 21.5}

print(with_retry(shaky, 4, lambda s: print("waiting", s, "s")))
--- check
def _mk(n, err=ConnectionError):
    c = []
    def f():
        c.append(1)
        if len(c) <= n: raise err("x")
        return 'data'
    return f, c
w = []; f, c = _mk(3)
assert with_retry(f, 4, w.append) == 'data', 'Det fjärde försöket fungerar, och dess svar ska returneras.'
assert w == [1, 2, 4], f'Väntetiderna ska vara 1, 2 och 4 sekunder, men de var {w}.'
w = []; f, c = _mk(9)
try: with_retry(f, 3, w.append)
except ConnectionError: pass
else: raise AssertionError('När alla försök misslyckas ska det sista felet släppas igenom.')
assert len(c) == 3, f'Med tries=3 ska det bli tre försök, men det blev {len(c)}.'
assert len(w) == 2, 'Vänta inte efter det sista försöket.'
f, c = _mk(9, ValueError)
try: with_retry(f, 4, w.append)
except ValueError: pass
assert len(c) == 1, 'Bara ConnectionError ska ge ett nytt försök. Ett ValueError går inte över av att man väntar.'
--- solution
def with_retry(fetch, tries=4, wait=lambda s: None):
    for attempt in range(tries):
        try:
            return fetch()
        except ConnectionError:
            if attempt == tries - 1:
                raise
            wait(2 ** attempt)

calls = []
def shaky():
    calls.append(1)
    if len(calls) < 3:
        raise ConnectionError("no answer")
    return {"temp": 21.5}

print(with_retry(shaky, 4, lambda s: print("waiting", s, "s")))
~~~
? Vilket fel ska du inte försöka igen med?
- 503 Service Unavailable
+ 404 Not Found
- En timeout
= Adressen är fel, och den är lika fel om tio sekunder.
? Var hör API-nyckeln hemma?
- I koden
- I README
+ I en miljövariabel eller ett valv för hemligheter
= Nycklar i koden hamnar i Git, och där ligger de kvar i historiken även när du raderar dem.
? Varför vänta längre och längre mellan försöken?
+ För att en tjänst som redan är överbelastad ska få en chans att återhämta sig
- För att spara el
- För att Python är långsamt
= Om tusen klienter försöker igen på en gång håller de tjänsten nere.
## data-analysis | Dra slutsatser av data | 30
Analys handlar om att ställa en fråga, och sedan vara ärlig med vad datan kan svara på.
**Medelvärdet** dras iväg av extrema värden. **Medianen**, värdet i mitten, gör inte det. Om fem personer tjänar 30 och en tjänar 3000 säger medelvärdet 525 och medianen 30. Vilket beskriver gruppen?
**Standardavvikelsen** säger hur mycket värdena sprider sig. Ett värde mer än tre standardavvikelser från medelvärdet är värt en titt, men det är inte säkert fel.
På jobbet är `pandas` det vanliga verktyget för tabeller. Där ser samma frågor ut så här:
```
import pandas as pd
df = pd.read_csv("readings.csv", parse_dates=["time"])
print(df.groupby("machine")["temp"].agg(["mean", "median", "std", "count"]))
```
~~~py Skriv `moving_average(values, n)`, som ger medelvärdet av varje värde och de som kommer före, högst `n` värden. Det är det vanligaste sättet att lugna en brusig givare. Hitta sedan det första index där värdet skiljer sig mer än `limit` från medelvärdet av de `n` värdena **före** det, med `first_jump(values, n, limit)`. Returnera `None` om det inte finns något.
def moving_average(values, n):
    return values

def first_jump(values, n, limit):
    return None

readings = [20, 21, 20, 22, 21, 35, 21, 20]
print(moving_average(readings, 3))
print(first_jump(readings, 3, 5))
--- check
r = moving_average([2, 4, 6, 8], 2)
assert len(r) == 4, 'Svaret ska vara lika långt som listan.'
assert [round(x, 6) for x in r] == [2, 3, 5, 7], f'moving_average([2, 4, 6, 8], 2) ska bli [2, 3, 5, 7], inte {r}.'
assert first_jump([20, 21, 20, 22, 21, 35, 21, 20], 3, 5) == 5, 'Hoppet till 35 är på index 5.'
assert first_jump([1, 1, 1, 1, 1], 3, 5) is None, 'Utan något hopp ska svaret vara None.'
assert first_jump([50, 10, 10, 10, 10], 3, 5) is None or first_jump([50, 10, 10, 10, 10], 3, 5) in (1, 3), 'Jämför med de n värdena före.'
--- solution
def moving_average(values, n):
    result = []
    for i in range(len(values)):
        window = values[max(0, i - n + 1):i + 1]
        result.append(sum(window) / len(window))
    return result

def first_jump(values, n, limit):
    for i in range(n, len(values)):
        before = values[i - n:i]
        if abs(values[i] - sum(before) / n) > limit:
            return i
    return None

readings = [20, 21, 20, 22, 21, 35, 21, 20]
print(moving_average(readings, 3))
print(first_jump(readings, 3, 5))
~~~
> Avsluta varje analys med tre meningar: vad vi frågade, vad vi såg och vad vi inte vet. Den tredje är det som skiljer ett proffs från en nybörjare.
? Ett hus på en gata kostar tio gånger mer än de andra. Vilket mått beskriver bäst ett typiskt pris?
- Medelvärdet
+ Medianen
- Det högsta
= Medianen flyttas inte av ett enstaka extremt värde.
? Glassförsäljningen och drunkningsolyckorna ökar samtidigt. Vad visar det?
- Att glass orsakar drunkning
+ Att något annat, som värme, kan orsaka båda
- Att datan är fel
= Två saker som rör sig tillsammans behöver inte orsaka varandra.
? Vad är nackdelen med ett långt glidande medelvärde?
- Det använder mycket minne
+ Det reagerar sent på en verklig förändring
- Det blir brusigare
= Lugnare signal, senare larm. Välj längden efter vad du behöver upptäcka.
#! project-api-client | Projekt: den pålitliga insamlaren | 180
Du bygger ett program som hämtar data från en webbtjänst varje timme, sparar den och aldrig tappar ett värde. Sådana program körs på tusentals företag.
Välj en öppen tjänst utan nyckel, till exempel väderdata från en myndighet. Läs villkoren, och fråga inte oftare än de tillåter.
~~~do Det här ska programmet göra
- Hämta datan med en tidsgräns och försök igen med växande väntetider
- Kontrollera att alla fält finns och har ett rimligt värde innan de sparas
- Spara i SQLite, med en regel som gör det omöjligt att spara samma mätvärde två gånger
- Skriv en logg med tid, nivå och vad som hände, med modulen `logging`
- Läs adress och filnamn från miljövariabler eller en inställningsfil
- Ha minst åtta tester, bland dem: inget nät, ett tomt svar och ett fält som saknas
- Kör av sig själv varje timme med cron eller Schemaläggaren
~~~
~~~do Så skulle en erfaren kollega bedöma det
- Det går att stoppa när som helst och starta igen utan skada
- En främling kan installera det på tio minuter med hjälp av README
- När det går fel på natten säger loggen varför
- Ingen funktion är längre än en skärm
- Det finns ingen nyckel och inget lösenord i Git-historiken
~~~
? Programmet samlar in samma timme två gånger efter en omstart. Vilket är det bästa skyddet?
- Att komma ihåg att inte starta om
+ En unik nyckel på givare och tid i databasen
- Att ta bort dubbletter för hand
= Då säger databasen nej till dubbletter, vad programmet än gör.
=== Snabbhet, samtidighet, design och program i drift. För dig som tar ansvar för ett system.
## generators | Stora data i lite minne | 30
En lista med hundra miljoner rader får inte plats i minnet. En **generator** ger ett värde i taget och glömmer det sedan. `yield` lämnar över ett värde och pausar funktionen tills nästa efterfrågas.
```
def readings(path):
    with open(path, encoding="utf-8") as f:
        for line in f:
            sensor, value = line.split(";")
            yield sensor, float(value)

highest = max(v for s, v in readings("huge.csv") if s == "T1")
```
Här finns bara en rad i taget i minnet, oavsett om filen är en kilobyte eller hundra gigabyte. Generatorer kan kopplas ihop så att varje steg gör en sak, som stationer längs ett löpande band.
~~~py Skriv generatorn `batches(items, size)` som delar ut listor med högst `size` värden. Den måste fungera med en källa som aldrig tar slut, så den får inte läsa allt först.
def batches(items, size):
    return [list(items)]

print(list(batches([1, 2, 3, 4, 5], 2)))
--- check
import itertools, types
r = batches(iter([1, 2, 3, 4, 5]), 2)
assert isinstance(r, types.GeneratorType), 'Använd yield, så att funktionen blir en generator.'
assert list(r) == [[1, 2], [3, 4], [5]], 'Portionerna ska vara [1, 2], [3, 4] och [5].'
assert list(batches([], 3)) == [], 'En tom källa ska inte ge några portioner alls.'
seen = []
def src_(): 
    for n in range(1000): seen.append(n); yield n
g = batches(src_(), 3); assert next(g) == [0, 1, 2]
assert len(seen) <= 4, f'{len(seen)} värden lästes för att få den första portionen på 3. Läs bara det som behövs.'
assert list(batches([1, 2, 3, 4], 2)) == [[1, 2], [3, 4]], 'Det ska inte komma någon tom portion på slutet.'
--- solution
def batches(items, size):
    batch = []
    for item in items:
        batch.append(item)
        if len(batch) == size:
            yield batch
            batch = []
    if batch:
        yield batch

print(list(batches([1, 2, 3, 4, 5], 2)))
~~~
? Vad händer när du anropar en funktion som innehåller yield?
- Den körs till slutet
+ Du får en generator, och inget körs förrän du ber om det första värdet
- Det blir ett fel
= Arbetet görs steg för steg, när någon ber om nästa värde.
? Du loopar över samma generator två gånger. Vad händer andra gången?
- Samma värden igen
+ Ingenting, den är tom
- Ett fel
= En generator kan bara användas en gång. Skapa en ny, eller spara värdena i en lista.
? När är en lista bättre än en generator?
+ När du behöver värdena flera gånger eller efter plats
- När datan aldrig tar slut
- När minnet är knappt
= En generator har ingen längd och inga platser.
## performance | Mät innan du optimerar | 30
Gissningar om vad som är långsamt är oftast fel. **Mät**, ändra den långsammaste delen och mät igen.
```
python -m cProfile -s cumulative program.py
python -m timeit -s "d = set(range(10000))" "9999 in d"
```
De största vinsterna kommer från rätt **datastruktur** och rätt **algoritm**, inte från smarta detaljer. Ordo (Big O) beskriver hur tiden växer med mängden data.
| Vad | Tiden växer | En miljon värden |
| Slå upp i `dict` eller `set` | O(1) | ett steg |
| Binärsökning i en sorterad lista | O(log n) | ungefär 20 steg |
| Söka i en lista | O(n) | upp till en miljon |
| En loop i en loop | O(n²) | en miljon miljoner |
~~~py `common(a, b)` hittar värdena som finns i båda listorna, sorterade och utan dubbletter. Det tar alldeles för lång tid med 20 000 värden. Ge samma svar, men minst hundra gånger snabbare.
def common(a, b):
    result = []
    for x in a:
        if x in b and x not in result:
            result.append(x)
    return sorted(result)

print(common([3, 1, 2, 3], [2, 3, 4]))
--- check
import time
assert common([3, 1, 2, 3], [2, 3, 4]) == [2, 3], 'Svaret ska fortfarande vara [2, 3].'
assert common([], [1]) == [], 'En tom lista ska ge ett tomt svar.'
class N(int):
    c = 0
    def __eq__(s, o): N.c += 1; return int(s) == int(o)
    __hash__ = int.__hash__
common([N(i) for i in range(400)], [N(i) for i in range(200, 600)])
assert N.c < 4000, f'Med 400 värden blev det {N.c} jämförelser. Leta efter x in b, där b är en lista. Tänk om den var ett set?'
--- solution
def common(a, b):
    return sorted(set(a) & set(b))

print(common([3, 1, 2, 3], [2, 3, 4]))
~~~
> Kom överens om ett mål innan du börjar, till exempel "rapporten ska vara klar på 30 sekunder". Utan mål vet du aldrig när du ska sluta, och snabb kod som är svår att läsa kostar pengar varje år.
? Ett program tar 100 sekunder: 90 i en funktion och 10 i resten. Du gör resten dubbelt så snabb. Hur lång tid tar det nu?
- 50 sekunder
+ 95 sekunder
- 90 sekunder
= Du vinner bara 5 sekunder. Börja alltid med den största delen.
? Att leta efter ett värde i ett set i stället för en lista går fortare för att
- ett set är mindre
+ ett set går direkt till rätt plats
- ett set är sorterat
= Platsen räknas ut från värdet, så storleken spelar knappt någon roll.
? Mängden data blir tio gånger större. Hur mycket längre tid tar en O(n²)-algoritm?
- 10 gånger
- 20 gånger
+ 100 gånger
= Tio gånger tio. Det fungerar i testet och stoppar fabriken i drift.
## concurrency | Gör flera saker samtidigt | 35
Det finns två sorters väntan. Ett program som **väntar på andra**, som nätverk och diskar, tjänar på att göra något annat under tiden. Ett program som **räknar** behöver fler processorkärnor.
| Problem | Verktyg |
| Hundratals nätverksanrop | `asyncio` |
| Några få anrop som blockerar | `ThreadPoolExecutor` |
| Tunga beräkningar | `ProcessPoolExecutor` |
Med `asyncio` växlar en enda tråd mellan uppgifter varje gång någon av dem väntar vid ett `await`.
```
import asyncio

async def read(sensor):
    await asyncio.sleep(1)          # står för ett nätverksanrop
    return sensor, 21.5

async def main():
    print(await asyncio.gather(read("T1"), read("T2"), read("T3")))

asyncio.run(main())                 # ungefär en sekund, inte tre
```
I en fil startar du med `asyncio.run(main())`. På den här sidan kör Python redan en sådan loop, så här skriver du `await main()` i stället.
~~~py Hämta alla adresser samtidigt, men aldrig fler än `limit` på en gång, så att du inte överbelastar servern. Ge svaren i samma ordning som adresserna. Tips: `asyncio.Semaphore(limit)`.
import asyncio

async def fetch_all(urls, fetch, limit):
    return [await fetch(u) for u in urls]

async def fake(url):
    await asyncio.sleep(0.05)
    return url.upper()

print(await fetch_all(["a", "b", "c"], fake, 2))
--- check
import asyncio, time
now = top_ = 0
async def _f(u):
    global now, top_
    now += 1; top_ = max(top_, now)
    await asyncio.sleep(0.03 if u % 2 else 0.01); now -= 1
    return u * 10
t = time.perf_counter(); r = await fetch_all(list(range(12)), _f, 4)
assert r == [i * 10 for i in range(12)], 'Svaren är inte i samma ordning som adresserna. asyncio.gather behåller ordningen.'
assert top_ > 1, 'Bara en adress i taget hämtas. Starta alla med asyncio.gather.'
assert top_ <= 4, f'{top_} kördes på en gång, men gränsen var 4. Använd async with på en semafor.'
--- solution
import asyncio

async def fetch_all(urls, fetch, limit):
    gate = asyncio.Semaphore(limit)
    async def one(url):
        async with gate:
            return await fetch(url)
    return await asyncio.gather(*(one(u) for u in urls))

async def fake(url):
    await asyncio.sleep(0.05)
    return url.upper()

print(await fetch_all(["a", "b", "c"], fake, 2))
~~~
? Två trådar kör count = count + 1 på samma variabel. Vad kan hända?
- Inget, det är säkert
+ En del av additionerna försvinner
- Programmet stannar alltid
= Båda läser det gamla värdet innan någon har skrivit. Använd ett lås, eller låt en kö lämna över arbetet.
? Du ändrar storlek på 10 000 bilder. Vilket verktyg passar?
- asyncio
+ Flera processer
- En tråd per bild
= Det är beräkningar, så du behöver fler kärnor. Att vänta på nätet är något annat.
? Vad händer om du anropar time.sleep(5) i en async-funktion?
- Bara den uppgiften väntar
+ Allt stannar i fem sekunder
- Python ger ett fel
= Det finns bara en tråd. Använd await asyncio.sleep(5), eller kör blockerande kod i en egen tråd.
## design | Design som tål förändring | 35
Stora program blir svåra när allt är beroende av allt. God design handlar om var gränserna går.
- **Håll reglerna i mitten och omvärlden i kanten.** Beräkningar ska inte veta om datan kom från en fil, en databas eller en givare.
- **Skicka in det funktionen behöver** i stället för att låta den hämta det själv. Det kallas dependency injection och gör koden lätt att testa.
- **Var beroende av beteende.** `Protocol` beskriver vad något ska kunna göra, inte vad det är.
```
from typing import Protocol

class Store(Protocol):
    def save(self, reading: dict) -> None: ...

def collect(source, store: Store) -> int:
    count = 0
    for reading in source:
        store.save(reading)
        count += 1
    return count
```
`collect` fungerar med en databas i dag, en molntjänst i morgon och en lista i testet.
~~~py `alarm` läser klockan och skickar e-post på egen hand, så den går inte att testa. Skriv om den som `check(temp, now, send)`. Den ska anropa `send(text)` när temperaturen är över 80, men på natten, före 6 eller från 22, redan över 70. Returnera `True` om den skickade något.
from datetime import datetime

def send_mail(text):
    raise OSError("no mail server here")

def alarm(temp):
    if temp > 80:
        send_mail(f"Too hot: {temp}")

alarm(20)
--- check
from datetime import datetime as D
assert 'check' in globals(), 'Funktionen ska heta check och ha parametrarna temp, now och send.'
def _t(temp, h):
    s = []; r = check(temp, D(2026, 3, 1, h, 0), s.append); return r, s
for temp, h, want in ((81, 12, True), (80, 12, False), (75, 12, False), (75, 23, True), (75, 22, True), (75, 5, True), (75, 6, False), (70, 23, False)):
    r, s = _t(temp, h)
    assert bool(s) == want, f'Klockan {h}:00 med {temp} grader ska den {"" if want else "inte "}skicka.'
    assert bool(r) == want, f'Funktionen ska returnera {want} klockan {h}:00 med {temp} grader.'
assert '75' in _t(75, 23)[1][0], 'Meddelandet ska innehålla temperaturen.'
--- solution
from datetime import datetime

def check(temp, now, send):
    night = now.hour < 6 or now.hour >= 22
    limit = 70 if night else 80
    if temp <= limit:
        return False
    send(f"Too hot: {temp}")
    return True

check(75, datetime(2026, 3, 1, 23, 0), print)
~~~
> Bygg inte för en framtid som du gissar om. Vänta tills du har två eller tre verkliga fall innan du gör något generellt. Fel abstraktion kostar mer än lite upprepning.
? Varför är en funktion som själv anropar datetime.now() svår att testa?
+ Resultatet beror på när testet körs
- datetime är långsam
- Den går inte att importera
= Skicka in tiden som en parameter, så bestämmer testet vad klockan visar.
? Vad betyder det att kod är löst kopplad?
- Den har få kommentarer
+ En del kan bytas ut utan att de andra ändras
- Den är dåligt skriven
= Det är målet med tydliga gränser mellan delarna.
? Tre ställen i koden ser likadana ut men ändras av olika skäl. Vad gör du?
- Slår ihop dem till en funktion
+ Låter dem vara, de råkar bara likna varandra
= Om de slås ihop behöver du snart specialfall, och funktionen blir en härva.
## production | Från din dator till drift | 35
"Det fungerar på min dator" är där arbetet börjar. I drift kör någon annan programmet, på natten, utan dig.
- **Paketera det.** `pyproject.toml` beskriver namn, version och beroenden. Lås de exakta versionerna, så att samma sak installeras överallt.
- **Inställningar kommer utifrån.** Samma paket körs i test och i drift, med olika miljövariabler.
- **Logga händelser, inte uppsatser.** Tid, nivå, vad som hände och en identitet att följa. Logga aldrig lösenord eller personuppgifter.
- **Berätta om du mår bra.** En liten hälsokontroll låter övervakningen upptäcka problem före kunderna.
- **Stäng av ordentligt.** Gör klart det pågående arbetet när systemet ber dig sluta.
```
import logging, os
logging.basicConfig(level=os.environ.get("LOG_LEVEL", "INFO"),
                    format="%(asctime)s %(levelname)s %(name)s %(message)s")
log = logging.getLogger("collector")
log.info("stored readings=%d sensor=%s", 120, "T1")
```
~~~py Skriv `load_settings(env)` som läser `HOST` (krävs), `PORT` (ett heltal, 8080 om det saknas) och `DEBUG` (sant bara för texten `true`, med stora eller små bokstäver). Samla **alla** fel och ge ett enda `ValueError` som nämner varje felaktig inställning, så att ingen behöver starta om fem gånger.
def load_settings(env):
    return {"host": env["HOST"], "port": env["PORT"], "debug": env["DEBUG"]}

print(load_settings({"HOST": "db1", "PORT": "5000", "DEBUG": "True"}))
--- check
try: load_settings({"HOST": "db1"})
except KeyError as e: raise AssertionError(f'{e} saknas i inställningarna och ska ha ett standardvärde. Använd env.get().')
assert load_settings({"HOST": "db1"}) == {"host": "db1", "port": 8080, "debug": False}, 'Med bara HOST ska svaret vara port 8080 och debug False.'
assert load_settings({"HOST": "x", "PORT": "5000", "DEBUG": "TRUE"}) == {"host": "x", "port": 5000, "debug": True}, 'PORT ska bli ett tal, och TRUE ska räknas som sant.'
assert load_settings({"HOST": "x", "DEBUG": "false"})["debug"] is False, 'Texten false är inte tom, så bool("false") blir True. Jämför texten.'
try: load_settings({"PORT": "abc"})
except ValueError as e: t = str(e)
except KeyError: raise AssertionError('Ett HOST som saknas ska ge ett ValueError som förklarar, inte ett KeyError.')
else: raise AssertionError('Ett HOST som saknas och ett felaktigt PORT ska ge ValueError.')
assert 'HOST' in t and 'PORT' in t, f'Meddelandet ska nämna både HOST och PORT. Det står: {t}'
--- solution
def load_settings(env):
    errors = []
    host = env.get("HOST", "")
    if not host:
        errors.append("HOST is missing")
    port = 8080
    try:
        port = int(env.get("PORT", "8080"))
    except ValueError:
        errors.append(f"PORT is not a number: {env['PORT']}")
    if errors:
        raise ValueError("; ".join(errors))
    return {"host": host, "port": port, "debug": env.get("DEBUG", "").lower() == "true"}

print(load_settings({"HOST": "db1", "PORT": "5000", "DEBUG": "True"}))
~~~
? Varför låsa paketens exakta versioner?
+ Då beter sig samma kod likadant överallt och varje gång
- Nyare versioner kostar pengar
- pip kräver det
= Uppdatera dem medvetet, med tester, och tillräckligt ofta för att få säkerhetsrättningar.
? En inställning saknas när programmet startar. Vad är bäst?
- Gissa ett värde och fortsätt
+ Stanna direkt med ett tydligt meddelande
- Logga det på debug-nivå
= Ett program som vägrar starta märks genast. Ett som gissar skriver fel data i månader.
? Vad får aldrig finnas i en logg?
- Felkoder
- Tider
+ Lösenord och personuppgifter
= Loggar kopieras, skickas och sparas länge, och många kan läsa dem.
#! project-system | Slutprojekt: ett system som någon litar på | 900
Bygg något som en verklig person eller grupp använder i minst två veckor. En idrottsförening, en verkstad, en butik eller din egen familj. Det svåra är inte koden, utan att förstå vad de behöver.
Idéer: en bokningslista, en lagerlista med varningar, en översikt för givare eller en rapport som någon gör för hand i dag.
~~~do Planera och bygg
- Intervjua användarna: vad gör de i dag, och vad tar mest tid?
- Skriv en sida: problemet, vem det är till för, vad som inte ingår och hur ni vet att det har lyckats
- Släpp en första version som gör en sak inom en vecka
- Ha koden i Git, med små ändringar och granskning av varje ändring, av en kompis eller av dig själv nästa dag
- Ha automatiska tester som körs vid varje ändring
- Ta backup varje natt, och återställ den en gång på riktigt
- Skriv en manual på en sida för användarna, och en för den som tar över
~~~
~~~do Visa att du kan ta ansvar
- För en lista över rapporterade fel med orsak, rättning och testet du lade till
- Mät något före och efter, till exempel minuter per vecka
- Låt någon annan installera det från början utan din hjälp
- Håll en tio minuter lång visning för någon som inte kan programmera
- Skriv upp tre saker som du skulle göra annorlunda
~~~
? Användarna ber om tio nya funktioner efter första veckan. Vad gör du först?
- Bygger alla
+ Frågar vilket problem var och en löser, och tar den mest värdefulla först
- Säger nej till alla
= En önskan är ofta ett förslag på en lösning. Problemet bakom kan ha en enklare.
