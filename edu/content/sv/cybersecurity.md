title: Cybersäkerhet
short: Lär dig att skydda människor, företag och industrianläggningar. Öva på att hitta angrepp i loggar, rätta osäker kod och leda en incident.
intro: Säkerhet handlar om att skydda det som är viktigt, inte om att vara rädd. Du lär dig att tänka som en försvarare, från ditt eget lösenord till en hel fabrik.
need: Bara webbläsaren. Allt är försvar, övat på påhittade exempel. Från nivån Grund är det bra att kunna lite Linux, nätverk och Python.
outcomes: förklara risker så att andra förstår och agerar; skydda konton, nätverk och backuper; hitta angrepp i loggar och skriva regler som upptäcker dem; rätta de vanligaste hålen i kod; skydda industriella styrsystem enligt IEC 62443; leda en incident och bygga ett säkerhetsprogram
=== Vad säkerhet är, hur bedragare arbetar och hur du skyddar dig själv och andra.
## what-is-security | Vad handlar säkerhet om? | 15
Säkerhet skyddar tre saker. På engelska bildar första bokstäverna en minnesregel: **CIA** (confidentiality, integrity, availability).
- **Konfidentialitet:** bara rätt personer kan se det. Din patientjournal.
- **Riktighet:** det stämmer och har inte ändrats. Ditt banksaldo.
- **Tillgänglighet:** det fungerar när det behövs. Larmnumret.
Olika verksamheter rangordnar dem olika. En bank är rädd för fel siffror. Ett vattenverk är mest rädd för att pumparna stannar.
**Risk** är hur troligt något är, multiplicerat med hur illa det blir. Du kan aldrig ta bort alla risker. Du väljer vilka du ska minska, och vilka du kan leva med.
Skydd kommer i **lager**. Ett hus har lås, larm och försäkring. Om ett lager brister finns nästa kvar.
~~~sort Konfidentialitet | Riktighet | Tillgänglighet
En kundlista hamnar på internet = Konfidentialitet
Någon ändrar kontonumret på en faktura = Riktighet
Webbplatsen ligger nere på årets största handelsdag = Tillgänglighet
En kollega läser löner som de inte borde se = Konfidentialitet
Temperaturgränsen i en frys ändras i hemlighet = Riktighet
Alla filer låses av ett utpressningsprogram = Tillgänglighet
~~~
? Vad är riktighet inom säkerhet?
- Att vara ärlig
+ Att informationen stämmer och inte har ändrats utan tillstånd
- Att ingen kan läsa den
= Ett ändrat kontonummer kan kosta mer än ett läckt.
? Varför flera lager av skydd?
+ För att vilket enskilt lager som helst kan brista
- För att det ser imponerande ut
- För att ett alltid är gratis
= Lager ger dig tid att upptäcka angreppet innan det når det som är viktigt.
? En risk är osannolik men skulle sänka företaget. Vad gör du?
- Struntar i den
+ Tar den på allvar och minskar antingen sannolikheten eller skadan
- Väntar tills det händer
= Backuper förhindrar inte en brand, men de gör det möjligt att överleva en.
## phishing | Genomskåda bedrägerier | 20
Bedragare angriper inte datorer utan känslor. De använder samma knappar om och om igen: **brådska, rädsla, auktoritet, nyfikenhet, vänlighet**.
Läs en adress från **slutet**. I `login.bank.example.com-check.net/bank` är den verkliga ägaren `com-check.net`. Allt före är dekoration.
| Tecken | Exempel |
| Något måste ske nu | "Ditt konto stängs om två timmar" |
| Nya betalningsuppgifter | "Vi har bytt bank" |
| Hemlighetsmakeri | "Berätta inte för någon, det är en överraskning" |
| Ett ovanligt sätt | Presentkort, ett privat nummer, en QR-kod på en klisterlapp |
Röster och videor går att förfalska i dag, så en chefs ansikte i ett samtal är inget bevis. Kom överens om en regel: pengar och lösenord kontrolleras **alltid** genom en annan kanal, vem som än frågar.
Klickade du? Det händer alla. **Berätta för någon direkt.** De första tio minuterna är värda mer än alla ursäkter.
~~~sort Stanna och kontrollera | Troligen okej
"Chefen" ber om presentkort via sms = Stanna och kontrollera
En påminnelse om ett möte som du bokade själv = Troligen okej
En leverantör skriver att de har ett nytt kontonummer = Stanna och kontrollera
En begäran om godkännande i telefonen som du inte startade = Stanna och kontrollera
Ett nyhetsbrev som du anmälde dig till, utan uppmaning att logga in = Troligen okej
~~~
~~~py Skriv `real_owner(url)` som returnerar de två sista delarna av värdnamnet, till exempel `com-check.net`. Det räcker för vanliga domäner. (Riktiga program använder en lista, eftersom vissa länder har ändelser som co.uk.)
from urllib.parse import urlsplit

def real_owner(url):
    return url

print(real_owner("https://login.bank.example.com-check.net/bank"))
--- check
W = {"https://login.bank.example.com-check.net/bank": "com-check.net", "https://www.example.com/login": "example.com", "https://example.com@evil.test/x": "evil.test", "http://example.org:8443/": "example.org", "https://EXAMPLE.com": "example.com"}
for u, w in W.items(): assert real_owner(u) == w, f'{u} tillhör {w}, men du fick {real_owner(u)}. Använd urlsplit(url).hostname.'
--- solution
from urllib.parse import urlsplit

def real_owner(url):
    host = urlsplit(url).hostname
    return ".".join(host.split(".")[-2:])

print(real_owner("https://login.bank.example.com-check.net/bank"))
~~~
? Vem äger https://example.com.safe-login.net?
- example.com
+ safe-login.net
- Ingen
= Läs från slutet av värdnamnet.
? Telefonen ber dig godkänna en inloggning som du inte startade. Vad betyder det?
- Ett fel i telefonen
+ Någon har troligen ditt lösenord. Neka, byt det och anmäl det
- Att du ska godkänna så att det slutar
= Upprepade förfrågningar är en metod för att trötta ut dig. Godkänn aldrig det du inte har startat.
? En kollega erkänner att de klickade på en länk. Vad säger du?
- Hur kunde du?
+ Tack för att du berättade så snabbt
- Berätta inte för någon
= Den som får skämmas är tyst nästa gång, och då pågår angreppet i veckor.
@old cyber 1 accounts-and-access
@old cyber 5 backups-that-survive
## updates-and-devices | Skydda dina enheter | 20
En telefon eller dator som är uppdaterad, låst och krypterad stoppar de flesta angrepp.
- **Uppdatera automatiskt,** även webbläsaren och routern. När ett hål blir känt börjar angreppen inom några dagar.
- **Lås skärmen** och slå på kryptering (BitLocker, FileVault, eller på från början i telefonen). Då är en stulen dator bara en förlorad maskin.
- **Installera från kända källor.** Fråga varför en ficklampsapp vill läsa dina kontakter.
- **Arbeta inte som administratör** till vardags.
- **Håll isär.** Lägg kameror, tv-apparater och andra prylar i gästnätet, skilt från datorn med familjens foton.
- **En gammal enhet** som inte längre får uppdateringar bör inte vara på internet.
Öppna trådlösa nät är mindre farliga än de var, eftersom nästan allt krypteras med HTTPS. Den största risken är en falsk inloggningssida. Din egen telefon som surfzon är det enklaste skyddet.
~~~do Kontrollera dina egna enheter i dag
- Automatiska uppdateringar är på i datorn och i telefonen
- Skärmen låses av sig själv inom fem minuter
- Disken är krypterad, och jag vet var återställningsnyckeln finns
- Routern har ett nytt lösenord och den senaste programvaran
- Jag har tagit bort tre appar som jag inte använder
- Jag vet hur jag låser och raderar telefonen om den försvinner
~~~
? En bärbar dator blir stulen på ett tåg. Vad avgör om det är en dataläcka?
- Hur dyr den var
+ Om disken var krypterad och skärmen låst
- Om den var påslagen
= Utan kryptering kan disken flyttas till en annan dator och läsas.
? En gammal kamera hemma får inga uppdateringar längre. Vad gör du?
- Inget, den fungerar
+ Byter ut den, eller lägger den i ett nät utan åtkomst till internet och dina andra enheter
- Vänder på objektivet
= Gamla kameror används i stora angrepp utan att ägaren märker något.
? Varför blir säkerhetsuppdateringar mer brådskande när de har publicerats?
+ Angripare läser uppdateringen och får veta vad hålet var
- De blir dyrare
- De slutar fungera
= Uppdateringen är en beskrivning av felet, för den som kan läsa den.
#! project-family-security | Projekt: säkerhet för en familj eller förening | 120
Välj en familj, en förening eller ett litet företag som säger ja. Hjälp dem att bli tydligt säkrare på en kväll.
~~~do Gör det här tillsammans med dem
- Lista det som är viktigast: foton, pengar, medlemslistor, webbplatsen
- För var och en: vad kan hända, och hur illa skulle det bli?
- Börja med en lösenordshanterare och byt de fem viktigaste lösenorden
- Slå på tvåstegsverifiering för e-post och tjänster som rör pengar
- Ordna en backup och återställ en fil som bevis
- Kom överens om en regel för betalningar, och om vad ni gör när någon har klickat
- Skriv det på en sida, med ord som alla förstår
- Kom tillbaka efter en månad. Vad fungerar fortfarande?
~~~
? Familjen tycker att lösenordshanteraren är svår. Vad gör du?
- Står på mig
+ Börjar med en person och de tre viktigaste kontona, och hjälper dem tills det känns lätt
- Skriver lösenorden på en lapp på skärmen
= Säkerhet som inte används är ingen säkerhet. Ett litet steg som håller slår ett stort som överges.
=== Nätverk, loggar, kryptering och kod. Teknikerns verktyg för skydd.
@old cyber 0 divide-the-network
@old cyber 2 firewall-rules
## hashing-and-encryption | Kryptering, hashning och signaturer | 35
Tre verktyg som ofta blandas ihop:
| Verktyg | Svarar på | Går det att ångra? |
| Kryptering | Vem kan läsa det? | Ja, med nyckeln |
| Hash | Har det ändrats? | Nej |
| Signatur | Vem gjorde det, och är det oförändrat? | Den verifieras med en publik nyckel |
En **hash** är ett fingeravtryck. Ändra en bokstav och hela avtrycket blir annorlunda.
**Lösenord** får aldrig lagras, inte ens krypterade. Lagra en långsam hash med ett unikt **salt**: Argon2, scrypt eller bcrypt. Långsamheten är poängen. En vanlig SHA-256 kan gissas tusentals miljoner gånger per sekund.
**HTTPS** kombinerar dem. Certifikat visar vem servern är, en nyckel avtalas, och sedan gör snabb kryptering jobbet.
Första regeln: **hitta inte på din egen kryptering.** Använd välkända bibliotek med deras standardinställningar.
~~~py Lagra och kontrollera ett lösenord på rätt sätt. Använd `hashlib.scrypt` med ett slumpat salt på 16 byte. Jämför med `hmac.compare_digest`, som tar lika lång tid vare sig det är rätt eller fel.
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
assert a != b, 'Samma lösenord ger samma resultat båda gångerna. Använd os.urandom(16) som salt, och lagra det med hashen.'
assert check("secret", a) and check("secret", b), 'Rätt lösenord ska godkännas.'
assert not check("Secret", a) and not check("", a), 'Ett felaktigt lösenord måste nekas.'
assert 'scrypt' in src, 'Använd hashlib.scrypt, som är långsam med flit.'
assert 'compare_digest' in src, 'Jämför med hmac.compare_digest.'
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
? Varför ska en lösenordshash vara långsam?
- För att spara ström
+ Så att varje gissning kostar angriparen tid
- För att datorn är gammal
= En tiondels sekund stör inte den som loggar in, men förstör för den som ska göra tusentals miljoner gissningar.
? Vad är saltet till för?
- Att göra lösenordet längre att skriva
+ Att ge lika lösenord olika hashar, så att färdiga tabeller inte hjälper
- Att kryptera hashen
= Saltet är inte hemligt. Det behöver bara vara unikt.
? En fil på en webbplats har sin kontrollsumma på samma sida. Vad skyddar det mot?
+ Fel under nedladdningen, men inte mot någon som har tagit över sidan
- Allt
- Inget
= En angripare ändrar båda. En signatur med en nyckel som förvaras någon annanstans skyddar bättre.
## secure-code | Stäng de vanligaste hålen | 40
De flesta hål i webbprogram har samma ursprung: **data utifrån behandlas som kod**.
- **SQL-injektion:** ett formulärfält blir en del av databasfrågan. Skydd: parametrar, alltid.
- **Cross-site scripting (XSS):** text från en användare blir ett skript i en annans webbläsare. Skydd: koda texten vid utskrift (escape). Moderna ramverk gör det, om du inte stänger av det.
- **Bristande åtkomstkontroll:** du ändrar `/invoice/17` till `/invoice/18` i adressen och ser någon annans. Skydd: kontrollera ägarskapet på servern vid **varje** anrop. Det här är vanligast av alla.
- **Path traversal:** filnamnet `../../etc/passwd`. Skydd: kontrollera var sökvägen hamnar.
Kontroller i webbläsaren är till för bekvämlighet. Bara det som servern kontrollerar räknas.
~~~py Funktionen har två hål. Den går att lura med SQL, och den visar andras fakturor. Rätta båda. `user` är den som är inloggad. Returnera beloppet, eller `None` om fakturan inte finns eller tillhör någon annan.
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
assert amount("kim", "17") == 500, 'Kim ska fortfarande se sin egen faktura.'
assert amount("kim", "18") is None, "Kim kan läsa Alex faktura. Lägg till ägaren i frågan."
for x in ("0 OR 1=1", "17 OR id=18", "0 UNION SELECT amount FROM invoice WHERE id=18", "18 --"):
    try: r = amount("kim", x)
    except Exception as e: raise AssertionError(f'Indata {x!r} ger ett fel: {e}. Med parametrar blir det bara en faktura som inte finns.')
    assert r is None, f'Indata {x!r} lurar funktionen och ger {r}. Använd ? och skicka värdena separat.'
assert amount("x' OR '1'='1", "18") is None, 'Användarnamnet måste också skickas som parameter.'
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
> Testa bara system som du äger eller har skriftligt tillstånd att testa. Utan tillstånd är det ett brott, även med goda avsikter. Många företag har en sida som beskriver hur man anmäler ett hål på ett säkert sätt.
? Knappen "Radera" är dold för vanliga användare. Räcker det?
- Ja
+ Nej, servern måste också kontrollera behörigheten
- Ja, om knappen är väl dold
= Vem som helst kan skicka anropet utan knappen.
? Vad stoppar SQL-injektion säkert?
- Att ta bort apostrofer
+ Parametrar, så att data aldrig blir en del av frågan
- Ett långt lösenord
= Filter går att runda. Det gör inte en uppdelning.
? En kommentar med <script> körs i andra besökares webbläsare. Vad saknades?
- En brandvägg
+ Kodning (escape) när texten visas
- Kryptering
= < ska bli &lt;, så att webbläsaren visar det i stället för att köra det.
@old cyber 4 traces-in-the-log
@old cyber 6 update-without-stopping
#! project-lab | Projekt: ditt eget övningslabb | 300
Bygg ett litet nätverk i virtuella maskiner, skilt från allt annat. Här kan du angripa och försvara utan att skada någon.
~~~do Bygg det säkert
- Två eller tre virtuella maskiner i ett **separat** nät utan kontakt med ditt hemnätverk
- En av dem är ett webbprogram gjort för övning, med kända hål
- En av dem samlar loggar från de andra
- Ta en ögonblicksbild, så att du kan gå tillbaka
~~~
~~~do Öva
- Hitta och använd ett hål i övningsprogrammet. Hitta sedan spåren av det i loggen
- Täpp till hålet i koden, och visa att angreppet inte längre fungerar
- Skriv en brandvägg som bara släpper igenom det som behövs
- Skriv en detektionsregel som hittar angreppet, och testa den med vanlig trafik också
- Skriv en rapport på två sidor: fynd, risk, bevis och åtgärd. En sida för en tekniker och en för en chef
~~~
~~~sh Värm upp med en påhittad logg. Vilken adress försökte många gånger, och kom den in?
@file /home/student/auth.log
02:11 fail admin 198.51.100.7
02:11 fail root 198.51.100.7
02:12 fail admin 198.51.100.7
08:59 ok kim 10.0.0.40
02:13 fail backup 198.51.100.7
02:14 ok backup 198.51.100.7
09:10 fail alex 10.0.0.41
09:10 ok alex 10.0.0.41
@goal Räkna misslyckade försök per adress, flest först :: out 4 198.51.100.7
@goal Se om den adressen lyckades: `grep` två gånger med en pipe :: only 02:14 ok backup 198.51.100.7
@goal Skriv namnet på kontot som måste låsas i `lock.txt` :: is /home/student/lock.txt backup
@solution
grep fail auth.log | awk '{ print $4 }' | sort | uniq -c | sort -rn
grep 198.51.100.7 auth.log | grep ok
echo backup > lock.txt
~~~
? Du har lärt dig ett angrepp i ditt labb och undrar om din skola är sårbar. Vad gör du?
- Testar det på natten
+ Ber den ansvariga om skriftligt tillstånd först
- Testar bara lite
= Kunskapen är densamma för angripare och försvarare. Tillståndet är skillnaden.
? Varför måste övningsmaskinerna vara i ett separat nät?
- För att göra dem snabbare
+ De har kända hål, och någon annan kan använda dem för att nå dina riktiga enheter
- Programmet kräver det
= Sårbara maskiner hör aldrig hemma i ett nät med något du är rädd om.
? Du har täppt till hålet. Hur bevisar du det?
- Genom att säga att koden är ändrad
+ Genom att köra samma angrepp igen och se det misslyckas, medan vanlig användning fortfarande fungerar
- Genom att starta om servern
= Behåll angreppet som ett automatiskt test. Då kan hålet inte komma tillbaka obemärkt.
=== Hotmodellering, detektion, regler och incidenter. Du skyddar en hel organisation.
## threat-modelling | Hotmodellering | 35
Det är mycket billigare att hitta en svaghet på en whiteboard än i drift. Hotmodellering är fyra frågor:
1. Vad bygger vi? Rita det, med pilar för data och linjer där **förtroendet ändras**.
2. Vad kan gå fel?
3. Vad gör vi åt det?
4. Gjorde vi det tillräckligt bra?
Till den andra frågan hjälper **STRIDE**. Gå igenom varje pil som korsar en linje:
| Bokstav | Hot | Skydd |
| S | Utge sig för att vara någon annan (spoofing) | Stark inloggning |
| T | Ändra data (tampering) | Signaturer, behörigheter |
| R | Förneka att man gjorde det (repudiation) | Loggar som inte går att ändra |
| I | Läcka information (information disclosure) | Kryptering, lägsta möjliga behörighet |
| D | Göra det otillgängligt (denial of service) | Gränser, kapacitet |
| E | Skaffa högre behörighet (elevation of privilege) | Kontroller på servern |
Bjud in dem som bygger, dem som driver och dem som kan verksamheten. En timme räcker för en ny funktion.
~~~sort Falsk identitet | Ändrad data | Läckt information | Otillgänglighet
Någon loggar in med ett stulet lösenord = Falsk identitet
Priset ändras på vägen från webbläsaren = Ändrad data
Ett felmeddelande visar databasens lösenord = Läckt information
En robot fyller i formuläret 10 000 gånger i minuten = Otillgänglighet
En givare byts mot en falsk som skickar bra värden = Falsk identitet
Backupen ligger på en öppen lagringsyta = Läckt information
~~~
? Var i ritningen tittar du först?
- På den snyggaste rutan
+ Där data går från mindre betrott till mer betrott
- På databasen
= Det är där indata måste kontrolleras och identiteten bevisas.
? När ska en hotmodell göras?
- Efter det första angreppet
+ När något konstrueras, och igen när det ändras
- En gång per årtionde
= En levande sida som uppdateras med konstruktionen är värd mer än en tjock rapport.
? Du hittar 40 hot. Vad händer sedan?
- Alla åtgärdas innan något släpps
+ Du rangordnar dem efter risk, och skriver ner vilka ni accepterar och vem som bestämde
- Du gömmer listan
= En accepterad risk med ett namn på är ett beslut. En outtalad är en fälla.
@old cyber 3 nis2-and-iso-27001
## detection | Skriv regler som hittar angrepp | 40
Förr eller senare tar sig någon in. Frågan är om ni märker det på tio minuter eller tio månader.
Beskriv **beteende**, inte bara adresser. En angripare byter adress på en sekund, men måste alltid göra vissa saker: logga in, se sig omkring, ta sig vidare, ta data. **MITRE ATT&CK** är en öppen karta över metoderna. Använd den för att se vilka ni skulle märka.
En detektionsregel behöver: vad den letar efter, vilken logg som krävs, vad en **normal** förklaring kan vara och vad den som har jour ska göra.
Två tal drar åt olika håll. **Precision:** hur många av larmen är äkta? **Täckning** (recall): hur många av de verkliga angreppen hittas? Om ett angrepp på tiotusen händelser är verkligt dränker även en regel som har rätt till 99 procent dig i falsklarm.
~~~py Skriv `detect(events, tries, window)`. Returnera en sorterad lista med adresser som har haft minst `tries` misslyckade inloggningar **följda av en lyckad** från samma adress, alla inom `window` sekunder före den lyckade. Händelserna är `(time, address, ok)` i tidsordning.
def detect(events, tries, window):
    return []

events = [(0, "A", False), (10, "A", False), (20, "A", False), (25, "A", True),
          (30, "B", False), (31, "B", True),
          (40, "C", False), (50, "C", False), (60, "C", False)]
print(detect(events, 3, 60))
--- check
assert detect(events, 3, 60) == ["A"], f'Bara A har tre misslyckade och sedan en lyckad. C kom aldrig in och B misslyckades bara en gång. Du fick {detect(events, 3, 60)}.'
e = [(0, "D", False), (500, "D", False), (1000, "D", False), (1001, "D", True)]
assert detect(e, 3, 60) == [], 'De misslyckade försöken är utspridda över lång tid. Räkna bara dem inom fönstret före det lyckade.'
assert detect(e, 3, 1001) == ["D"], 'Med ett längre fönster ska D hittas.'
e = [(0, "E", False), (1, "F", False), (2, "E", False), (3, "F", True)]
assert detect(e, 2, 60) == [], 'Blanda inte adresserna. F har bara ett misslyckat försök.'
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
1 000 000 händelser om dagen, 10 är angrepp. Regeln hittar alla 10 och har fel på 1 procent av resten. Hur många falsklarm? = 10000 ± 10 larm
Hur stor andel av larmen är äkta, i procent? = 0.1 ± 0.01 %
Du förbättrar regeln till 0,01 procent fel. Hur många falsklarm? = 100 ± 1 larm
~~~
? Ett lösenord provas mot 500 konton, en gång var. Vilken regel hittar det?
- Fem misslyckade på samma konto
+ Misslyckade på många olika konton från samma källa på kort tid
- Ingen
= Det kallas password spraying, och är gjort för att hålla sig under gränsen per konto.
? En regel ger 300 larm om dagen, alla falska. Vad gör du?
- Ber om mer personal
+ Ändrar den, eller tar bort den tills den går att göra bättre
- Låter den vara på, för säkerhets skull
= Den döljer det som är äkta, och lär folk att klicka bort larmen.
? Varför är en regel på en IP-adress svag?
+ Angriparen byter den på ett ögonblick
- Adresser är hemliga
- Den använder för mycket minne
= Använd sådana listor för att blockera det som redan är känt, och beteende för att upptäcka det som är nytt.
## vulnerability-management | Prioritera sårbarheter | 35
En genomsökning av ett vanligt företag hittar tusentals hål. Ingen kan täppa till alla den här veckan. Att välja rätt är hela jobbet.
Ställ fyra frågor:
1. **Används det** i verkliga angrepp? Det finns offentliga listor, till exempel CISA:s KEV.
2. **Går det att nå** från internet, eller bara inifrån?
3. **Vad leder det till?** En testmaskin eller lönerna?
4. **Hur troligt** är det att det snart används? EPSS ger en uppskattning från 0 till 1.
**CVSS** säger hur allvarligt hålet är i sig, från 0 till 10. Det säger inget om din miljö. En 9,8 på en avstängd maskin kan vänta. En 7 som används just nu mot er publika server kan det inte.
Kom överens om tider, till exempel: kända angrepp på något publikt, 48 timmar. Kritiskt i övriga fall, 14 dagar. Resten vid nästa underhåll. Om ni inte kan uppdatera, minska risken på ett annat sätt och skriv ner till när.
~~~py Sortera listan. Ge varje hål en tidsfrist i dagar: 2 om `exploited` och `public`; 14 om `exploited` **eller** om `cvss` är minst 9 och `public`; 30 om `cvss` är minst 7; annars 90. Returnera `(id, days)` med kortast tid först, och högst cvss först när de är lika.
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
assert r[0] == ("H2", 2), 'H2 används i angrepp och är publikt. Det kommer först, med 2 dagar, även om dess CVSS är lägre.'
assert r == [("H2", 2), ("H3", 14), ("H5", 14), ("H1", 30), ("H4", 90)], f'Du fick {r}.'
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
? Vad säger CVSS 9,8 i sig självt?
- Att du måste arbeta i natt
+ Att hålet är allvarligt i allmänhet, men inte hur utsatta ni är
- Att någon har brutit sig in
= Er miljö avgör risken.
? En gammal maskin i produktionen går inte att uppdatera. Vad gör du?
- Glömmer den
+ Isolerar den, begränsar vem som når den, övervakar den och planerar bytet med ett datum
- Stänger av den direkt
= Kompenserande åtgärder går bra, så länge de är nedskrivna och har ett slutdatum.
? Vad måste du veta innan du alls kan hantera sårbarheter?
+ Vilka system ni har och vem som äger dem
- Vilka angripare som finns
- Priset på alla skannrar
= Du kan inte skydda det du inte känner till. Inventeringen är alltid steg ett.
@old cyber 7 first-hours
#! project-assessment | Projekt: en säkerhetsbedömning | 480
Undersök en verklig liten organisation som har gett skriftligt tillstånd. Du ska visa dem vägen, inte bryta dig in.
~~~do Kom överens först
- Skriftligt tillstånd: vad som får undersökas, när, hur och av vem
- Vad du gör om du hittar något allvarligt, och hur rapporten skyddas
~~~
~~~do Undersök
- Intervjua tre personer om vad som inte får stanna
- Inventering av system, konton, leverantörer och data
- Behörigheter, tvåstegsverifiering, uppdateringar, backup och återställningstest
- Vad som syns från internet, med verktyg som bara tittar
- En hotmodell för det viktigaste systemet
~~~
~~~do Leverera
- De fem största riskerna, med sannolikhet, konsekvens och ett förslag med kostnad
- Vad som kan göras på måndag, inom en månad och inom ett år
- En jämförelse med de tio områdena i NIS2 artikel 21, om de omfattas av den
- En presentation på 20 minuter utan tekniska förkortningar
- En uppföljning efter tre månader
~~~
? Du hittar ett öppet kundregister första dagen. Vad gör du?
- Sparar det till rapporten
+ Berättar för kontaktpersonen direkt, på det sätt ni kom överens om
- Laddar ner det som bevis
= Allvarliga fynd rapporteras omedelbart. Ta minsta möjliga bevis, aldrig själva datan.
=== Industrisäkerhet, incidentledning, ekonomi och program. För dig som har ansvaret.
## industrial-security | Skydda industriella styrsystem | 40
På ett kontor är en omstart irriterande. I en anläggning kan den skada människor. Det vänder på ordningen: **personsäkerhet och tillgänglighet först**.
Standardserien **IEC 62443** är byggd för det här. Tre idéer bär den:
- **Zoner och förbindelser** (zones and conduits). Gruppera utrustning med samma skyddsbehov i en zon. All trafik mellan zonerna går genom en kontrollerad förbindelse.
- **Säkerhetsnivåer, SL 1 till 4.** Från skydd mot misstag till skydd mot skickliga angripare med stora resurser. Varje zon får den nivå den behöver.
- **Delat ansvar** mellan ägare, integratör och leverantör.
I praktiken börjar du med en **zon emellan** (DMZ) för kontoret och anläggningen. Ingen anslutning går rakt igenom. Fjärråtkomst går via en hoppserver, med tvåstegsverifiering, tidsgräns och inspelning, och någon i anläggningen öppnar den.
Var försiktig med verktyg. En aktiv genomsökning kan slå ut en gammal PLC. Lyssna passivt i stället, och testa på reservutrustning.
Koppla aldrig säkerhetssystemet till det vanliga nätet utan mycket goda skäl.
~~~py Kontrollera flödena. Nivåerna är office 4, dmz 3.5, scada 3, control 2 och safety 1. Returnera flödena som bryter mot reglerna: 1) inget får gå direkt mellan nivå 4 och något under 3.5, 2) inget alls får skickas **till** `safety`, 3) protokollen `telnet` och `ftp` är aldrig tillåtna. Behåll ordningen.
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
assert ("scada", "office", "smb") in g, 'Regeln gäller åt båda håll: scada direkt till kontoret är inte heller tillåtet.'
assert ("safety", "scada", "opcua") not in g, 'Data får gå från safety, men inte till det.'
assert g == w, f'Du fick {g}.'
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
? En leverantör vill ha en permanent VPN direkt till PLC:n. Vad erbjuder du?
- Det de ber om
+ Åtkomst via en hoppserver som öppnas vid behov, med egna konton och en logg
- Ingen åtkomst alls
= De behöver göra sitt jobb, och du behöver veta när, vem och vad.
? Hur inventerar du en gammal anläggning säkert?
- Med en snabb genomsökning av allt
+ Genom att lyssna passivt på trafiken, och med ritningar och en rundvandring i anläggningen
- Genom att starta om enheterna
= Gammal utrustning kan stanna av oväntade paket. Rundvandringen hittar också det som inte finns på någon ritning.
? Vad går först i en anläggning om it-säkerhet och personsäkerhet står i konflikt?
+ Personsäkerheten
- Konfidentialiteten
- Budgeten
= Ett nödstopp får aldrig kräva ett lösenord.
## incident-command | Led en incident | 40
I en kris är tekniken sällan det svåraste. Det är samordningen.
**Roller.** En **incidentledare** som beslutar och inte sitter vid tangentbordet. En som leder det tekniska arbetet, en som sköter kommunikationen och en som skriver **logg** över allt med klockslag. I ett litet företag har en person flera roller, men säg högt vilka.
**Rytm.** Korta möten på fasta tider: vad vet vi, vad tror vi, vad gör vi nu, vem gör vad till när?
**Faserna:** förbereda, upptäcka, begränsa, ta bort, återställa, lära. Att begränsa är en balans. Om du stänger av allt stannar verksamheten. Om du väntar sprider det sig. Bestäm i förväg vem som får dra ur sladden.
**Rapportering.** För organisationer som omfattas av NIS2 krävs en tidig varning inom 24 timmar, en anmälan inom 72 timmar och en slutrapport inom en månad. För personuppgifter ger GDPR normalt 72 timmar. Kontrollera med en jurist vad som gäller för er, **innan** det händer.
**Kommunikation.** Säg vad ni vet, vad ni gör och när ni hör av er nästa gång. Gissa aldrig om omfattningen. Använd en annan kanal än den som angriparen kanske läser.
~~~py Räkna ut tidsfristerna. `aware` är när ni fick kännedom om incidenten. Returnera en ordbok med tiderna för `early` (24 h), `notification` (72 h) och `final`, som här är 30 dagar efter fristen för anmälan, och `next`: namnet på den första som inte har passerat vid tiden `now`, eller `None`.
from datetime import datetime, timedelta

def deadlines(aware, now):
    return {"early": aware, "notification": aware, "final": aware, "next": "early"}

print(deadlines(datetime(2026, 3, 2, 22, 30), datetime(2026, 3, 4, 8, 0)))
--- check
D = datetime; a = D(2026, 3, 2, 22, 30); r = deadlines(a, D(2026, 3, 4, 8, 0))
assert r["early"] == D(2026, 3, 3, 22, 30), 'Den tidiga varningen är 24 timmar efter att ni fick kännedom.'
assert r["notification"] == D(2026, 3, 5, 22, 30), 'Anmälan är 72 timmar efter, också räknat från när ni fick kännedom.'
assert r["final"] == D(2026, 4, 4, 22, 30), 'Slutrapporten räknas här från fristen för anmälan.'
assert r["next"] == "notification", f'Den 4 mars kl. 08:00 har den tidiga varningen passerat, så nästa är notification, inte {r["next"]}.'
assert deadlines(a, a)["next"] == "early" and deadlines(a, D(2027, 1, 1))["next"] is None, 'I början är nästa early, och när alla har passerat är det None.'
--- solution
from datetime import datetime, timedelta

def deadlines(aware, now):
    result = {"early": aware + timedelta(hours=24), "notification": aware + timedelta(hours=72)}
    result["final"] = result["notification"] + timedelta(days=30)
    result["next"] = next((name for name, t in result.items() if t >= now), None)
    return result

print(deadlines(datetime(2026, 3, 2, 22, 30), datetime(2026, 3, 4, 8, 0)))
~~~
? Incidentledaren är den bästa teknikern. Vad är faran?
+ De fastnar i tekniken, och ingen leder
- Ingen
- De blir för snabba
= Låt den bästa teknikern arbeta med tekniken, och någon annan hålla överblicken.
? Journalisten frågar hur många kunder som är drabbade. Ni vet inte. Vad säger du?
- Knappt några
+ Vi undersöker det, och ger besked klockan 15:00
- Inga kommentarer
= En gissning som visar sig vara fel kostar mer förtroende än själva incidenten.
? Varför måste planen vara klar innan?
- För revisorns skull
+ För att ingen lugnt hittar kontakter, behörigheter och lagstadgade frister klockan tre på natten
- Det är en tradition
= Öva den också. En plan som ingen har provat är ett utkast.
## risk-in-money | Uttryck risk i pengar | 35
Rött, gult och grönt säger inte mycket. Är en röd värd två gula? En ledningsgrupp beslutar om pengar, så tala det språket, och var ärlig om hur osäkert det är.
En enkel början är **förväntad förlust per år**:
```
förväntad förlust = gånger per år × kostnad per gång
```
En åtgärd är värd det om den sänker den förväntade förlusten med mer än den kostar. Men genomsnittet döljer det värsta året. Beskriv därför ett **intervall**: "nio år av tio under 2 miljoner, ett år av tio över".
Uppskatta i intervall: "Jag är 90 procent säker på att det kostar mellan 0,5 och 4 miljoner." Låt sedan datorn simulera tiotusen år. Det kallas **Monte Carlo-metoden**.
~~~py Simulera. Varje år inträffar en incident med sannolikheten `p`. Om den gör det är kostnaden jämnt fördelad mellan `low` och `high`. Skriv `simulate` som returnerar en lista med årskostnader. Använd `rng.random()` och `rng.uniform(low, high)`.
import random

def simulate(p, low, high, years, rng):
    return [0] * years

years = sorted(simulate(0.3, 0.5, 4.0, 10_000, random.Random(1)))
print("mean per year ", round(sum(years) / len(years), 2), "million")
print("9 years of 10 below", round(years[8999], 2), "million")
--- check
y = simulate(0.3, 0.5, 4.0, 20_000, random.Random(7))
assert len(y) == 20_000, 'Det ska finnas ett värde per år.'
share = sum(v > 0 for v in y) / len(y); assert 0.28 < share < 0.32, f'Ungefär 30 procent av åren ska ha en incident, men det är {share:.0%}.'
hit = [v for v in y if v > 0]; assert min(hit) >= 0.5 and max(hit) <= 4.0 and 2.15 < sum(hit) / len(hit) < 2.35, 'Kostnaden ska vara jämnt fördelad mellan low och high.'
--- solution
import random

def simulate(p, low, high, years, rng):
    return [rng.uniform(low, high) if rng.random() < p else 0 for _ in range(years)]

years = sorted(simulate(0.3, 0.5, 4.0, 10_000, random.Random(1)))
print("mean per year ", round(sum(years) / len(years), 2), "million")
print("9 years of 10 below", round(years[8999], 2), "million")
~~~
~~~calc
Ett angrepp väntas vart femte år och kostar 3 miljoner. Förväntad förlust per år i tusental kronor? = 600 ± 1 tusen
En åtgärd för 150 tusen om året halverar sannolikheten. Vad sparar den netto per år, i tusental kronor? = 150 ± 1 tusen
~~~
? Vad är fel med att bara visa genomsnittet?
- Inget
+ Det döljer det ovanliga året som kan sänka företaget
- Det är för exakt
= Det är därför försäkringar finns: ovanliga och stora förluster som ni inte klarar själva.
? Du är osäker på en uppskattning. Vad gör du?
- Utelämnar den
+ Anger ett intervall, och säger vad det bygger på
- Gissar ett exakt tal
= Ett ärligt intervall är mer användbart än en falsk decimal.
? En åtgärd kostar mer än förlusten den förhindrar. Vad rekommenderar du?
- Att göra den ändå
+ Att inte göra den, om inte lagen eller fara för människor kräver det
- Att gömma beräkningen
= Lagar och människoliv vägs inte mot kronor på samma sätt.
## security-programme | Bygg ett säkerhetsprogram | 40
Enstaka åtgärder dör när eldsjälen slutar. Ett program lever vidare.
**Börja med ett ramverk,** så att inget glöms bort. NIST CSF 2.0 har sex funktioner: styra, identifiera, skydda, upptäcka, hantera och återställa. ISO 27001 är valet när ni behöver ett certifikat. De passar bra ihop.
**Tre frågor varje kvartal:** var är vi, var vill vi vara, och vilka tre saker för oss längst framåt?
**Mät det som ändrar beteende.** "Andelen konton med tvåstegsverifiering" och "dagar tills ett kritiskt hål är stängt" är bra. "Antalet blockerade angrepp" låter bara imponerande.
**Bygg in det i arbetet.** Säkerhet i kod: hotmodell vid konstruktion, automatisk genomsökning i pipelinen, en lista över alla komponenter (SBOM), signerade leveranser och ett tydligt sätt att anmäla hål. EU:s cyberresiliensförordning (Cyber Resilience Act) gör mycket av detta till lagkrav för produkter med digitala delar.
**Leverantörer** är en del av er yta. Rangordna dem efter vad de kan göra med er, och ställ krav i avtalet.
**Kultur** är det som händer när ingen tittar. Den byggs av chefer som själva följer reglerna, och genom att tacka dem som rapporterar.
~~~py Välj åtgärder inom en budget. Var och en har en kostnad och en minskning av risken. Returnera namnen i den kombination som ger störst minskning utan att spräcka budgeten, sorterade. Med få åtgärder kan du prova alla kombinationer.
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
    g = choose(options, b); assert sum(options[n][0] for n in g) <= b, f'Med budgeten {b} kostar ditt val för mycket: {g}.'
    v = sum(options[n][1] for n in g); assert v == _b(options, b), f'Med budgeten {b} går det att minska risken med {_b(options, b)}, men {g} ger bara {v}.'
assert choose(options, 130) == sorted(choose(options, 130)), 'Sortera namnen.'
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
? Vilket mått säger mest om verklig säkerhet?
- Antalet blockerade mejl
+ Tiden från ett känt kritiskt hål till ett stängt
- Antalet sidor i policyn
= Det visar om organisationen kan agera, och det går att förbättra.
? Ledningen frågar: är vi säkra? Vad svarar du?
- Ja
- Nej
+ Det här är våra tre största risker, det här gör vi åt dem och det här accepterar vi
= Säkerhet är inget tillstånd utan ett ständigt val.
? En utvecklare rapporterar ett allvarligt eget misstag. Vad gör du som chef?
- Ger en varning
+ Säger tack, åtgärdar det tillsammans med dem och ändrar det som gjorde misstaget möjligt
- Håller tyst om det
= Hur du reagerar den här gången avgör om du får höra om nästa.
#! project-security-lead | Slutprojekt: säkerhetschef i 90 dagar | 1200
Du har just blivit utsedd på ett företag med 200 personer, en fabrik och en webbutik. Använd ett verkligt fall, ett påhittat företag eller din egen arbetsplats.
~~~do Dag 1 till 30: förstå
- Träffa varje avdelning: vad får inte stanna, och vad oroar de sig för?
- Inventering och en karta över zoner för både kontoret och fabriken
- Ett riskregister med tio risker i pengar och intervall, var och en med en ägare
- En snabb kontroll av grunderna: tvåstegsverifiering, backup, uppdateringar, fjärråtkomst
~~~
~~~do Dag 31 till 60: agera
- Genomför de tre åtgärder som ger mest
- Skriv en incidentplan och håll en övning med ledningen
- Skriv fem detektionsregler och testa dem
- Ställ krav på de tre viktigaste leverantörerna
~~~
~~~do Dag 61 till 90: få det att hålla
- En plan för ett år med budget, mått och mål, vald ur ett ramverk
- Säkerhet i sättet som företaget utvecklar och köper in
- En rapport till styrelsen på två sidor
- En presentation där någon spelar en kritisk ekonomichef
~~~
? Fabrikschefen säger nej till alla ändringar under produktion. Hur börjar du?
- Anmäler det till styrelsen
+ Börjar med det som inte rör produktionen, lyssnar på fabrikschefens risker och planerar resten till underhållsstoppet
- Gör det på natten utan att berätta för någon
= Fabrikschefen vet vad ett stopp kostar. När ni delar målet blir den personen din bästa allierade.
