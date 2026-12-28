title: IT-support och nätverk
short: Lär dig hur datorer och nätverk fungerar, lös problem metodiskt och sköt IT för ett helt företag. Med subnätsdrillar utan slut och simulerade fel.
intro: Bakom varje skola, butik och sjukhus finns någon som får datorerna att fungera. Du börjar med vad som finns inuti lådan och slutar med en plan för dagen då allt ligger nere.
need: Vilken dator eller telefon som helst med en webbläsare. Inget installeras och inget kan gå sönder.
outcomes: förklara hur en dator och internet fungerar, med vanliga ord; lösa supportärenden med en metod i stället för tur; planera IP-nät och hitta nätverksfel; sköta konton, Microsoft 365 och backup; göra ändringar och dokumentation som andra kan lita på; skriva och testa en återställningsplan
=== Hur datorer, filer och internet fungerar, och hur du skyddar dig.
## inside-a-computer | Vad finns inuti en dator | 15
Alla datorer, från en telefon till en server, har samma huvuddelar. Tänk på ett kök.
| Del | I köket | Vad den gör |
| Processor (CPU) | Kocken | Utför instruktionerna |
| Minne (RAM) | Arbetsbänken | Håller det du arbetar med just nu, och töms när strömmen går |
| Lagring (SSD) | Skafferiet | Behåller filer när datorn är avstängd |
| Nätverkskort | Varuintaget | Skickar och tar emot data |
| Nätaggregat | Elen till spisen | Ger varje del rätt spänning |
En liten arbetsbänk gör även en snabb kock långsam, för sakerna måste bäras fram och tillbaka till skafferiet. En dator med för lite minne beter sig på samma sätt.
Data mäts i **byte**. En bokstav är ungefär en byte, ett foto några miljoner (megabyte, MB) och en film några tusen miljoner (gigabyte, GB).
Nätverkets hastighet mäts i **bitar**, och det går 8 bitar på en byte. En anslutning på 100 Mbit/s flyttar därför som bäst ungefär 12,5 megabyte per sekund.
~~~calc
En anslutning på 100 Mbit/s flyttar hur många megabyte per sekund? = 12.5 ± 0.1 MB/s
Hur lång tid tar en fil på 1 000 MB i den hastigheten? = 80 ± 1 s
Hur många foton på 4 MB får plats på ett minneskort på 64 GB? Räkna 1 GB som 1 000 MB. = 16000 ± 700 foton
~~~
? Datorn fungerar bra tills du öppnar många program, och då blir allt långsamt. Vad är troligen fullt?
+ Minnet (RAM)
- Skärmen
- Nätaggregatet
= När minnet är fullt måste datorn använda lagringen i stället, och den är många gånger långsammare.
? Du skriver en text och strömmen går innan du sparar. Varför är den borta?
- Processorn glömde den
+ Den fanns bara i minnet, som behöver ström
- Filen var för stor
= Att spara betyder att flytta den från minnet till lagringen.
? Du betalar för 200 Mbit/s och laddar ner med 25 MB per sekund. Vad är fel?
- Anslutningen är åtta gånger för långsam
+ Inget, 200 delat med 8 är 25
- Disken är trasig
= Bitar och byte blandas ofta ihop. Dela med 8.
## files-and-systems | Filer, mappar och operativsystemet | 15
**Operativsystemet**, till exempel Windows, macOS, Linux, Android eller iOS, sitter mellan programmen och hårdvaran. Det delar ut minne och processortid och bestämmer vem som får göra vad.
Filer ligger i mappar, och varje fil har en adress som kallas **sökväg**.
```
C:\Users\Alex\Documents\report.docx      Windows
/home/alex/Documents/report.docx         Linux
```
Bokstäverna efter sista punkten, **filändelsen**, berättar för systemet vilket program som öppnar filen. Slå på "Filnamnstillägg" i Windows. Då ser du att `invoice.pdf.exe` är ett program och inte ett dokument.
Bra namn sparar timmar. Skriv datumet som år-månad-dag, för då sorterar filerna sig själva i rätt ordning: `2026-03-01_minutes_board.docx`.
~~~sort Säkert att öppna | Stanna och fråga
semester.jpg från din egen kamera = Säkert att öppna
faktura.pdf.exe = Stanna och fråga
protokoll.docx från en kollega som du nyss pratade med = Säkert att öppna
En oväntad .zip med lösenordet i mejlet = Stanna och fråga
Ett dokument som ber dig att "Aktivera innehåll" = Stanna och fråga
~~~
? Vad gör operativsystemet?
- Det visar bara skrivbordet
+ Det delar hårdvaran mellan programmen och styr åtkomsten
- Det gör internet snabbare
= Utan det skulle varje program behöva känna till alla sorters diskar, skärmar och tangentbord.
? Vilket filnamn sorteras rätt efter datum?
- protokoll 1 mars 2026
- 01-03-2026 protokoll
+ 2026-03-01 protokoll
= Med den största enheten först blir bokstavsordning samma sak som tidsordning.
? Du drar en fil till papperskorgen. Är datan borta?
+ Nej, den går att hämta tillbaka, och även tömda filer kan ofta återskapas ett tag
- Ja, på en gång
= Därför måste diskar raderas säkert innan en dator säljs eller ges bort.
## how-the-internet-works | Så fungerar internet | 20
Internet är många nätverk som har kommit överens om att prata på samma sätt. När du öppnar en sida händer det här på mindre än en sekund:
1. Din dator frågar en **DNS-server**: vilken adress har `edu.example.com`? DNS är internets telefonbok.
2. Den får tillbaka ett nummer, en **IP-adress**, till exempel `203.0.113.10`.
3. Meddelandet delas i små **paket**, vart och ett med avsändare och mottagare.
4. **Routrar** skickar paketen vidare, ett steg i taget. De kan ta olika vägar.
5. Servern svarar, och din dator sätter ihop paketen i rätt ordning igen.
Hemma är lådan från din leverantör flera saker på en gång: en router, en switch, en trådlös accesspunkt och en brandvägg.
~~~sh En sida öppnas inte. Ta reda på hur långt trafiken kommer. Prova de fyra kommandona och dra din egen slutsats.
@cmd ping (?:-c \d+ )?192\.168\.1\.1
64 bytes from 192.168.1.1: time=1.2 ms
64 bytes from 192.168.1.1: time=1.1 ms
2 packets transmitted, 2 received, 0% packet loss
@cmd ping (?:-c \d+ )?1\.1\.1\.1
64 bytes from 1.1.1.1: time=9.8 ms
64 bytes from 1.1.1.1: time=9.6 ms
2 packets transmitted, 2 received, 0% packet loss
@fail ping (?:-c \d+ )?example\.com
ping: example.com: Temporary failure in name resolution
@fail nslookup example\.com
;; connection timed out; no servers could be reached
@cmd nslookup example\.com 1\.1\.1\.1
Server:   1.1.1.1
Name:     example.com
Address:  203.0.113.10
@goal Kontrollera routern: `ping 192.168.1.1` :: out 192.168.1.1: time
@goal Kontrollera internet med ett nummer: `ping 1.1.1.1` :: out 1.1.1.1: time
@goal Fråga en annan DNS-server: `nslookup example.com 1.1.1.1` :: out 203.0.113.10
@goal Skriv vad som är trasigt, ett ord: `echo ... > answer.txt` (router, internet eller dns) :: is answer.txt dns
@solution
ping 192.168.1.1
ping 1.1.1.1
ping example.com
nslookup example.com 1.1.1.1
echo dns > answer.txt
~~~
? Vad gör DNS?
- Skyddar mot virus
+ Översätter namn till IP-adresser
- Gör nätverket trådlöst
= Människor minns namn och datorer använder nummer.
? Du når 1.1.1.1 men inte example.com. Vad är troligen fel?
- Kabeln
+ Namnuppslagningen (DNS)
- Skärmen
= Anslutningen fungerar, eftersom du når en adress med nummer. Det är bara namnet som inte går att översätta.
? Varför delas ett meddelande i paket?
- För att dölja det
+ För att många ska kunna dela på samma ledning, och bara förlorade bitar skickas om
- För att göra det större
= Ett långt meddelande blockerar inte ledningen, och ett förlorat paket förstör inte resten.
## stay-safe | Var säker på nätet | 20
De flesta intrång börjar inte med ett geni i huvtröja. De börjar med att någon klickar, eller använder samma lösenord på två ställen. Fyra vanor stoppar det mesta.
1. **Ett långt, unikt lösenord för varje tjänst.** Låt en lösenordshanterare komma ihåg dem. Fyra slumpade ord är både starkare och lättare att minnas än `P4ssw0rd!`.
2. **Tvåstegsverifiering**, allra först för din e-post. Den som har din e-post kan återställa resten.
3. **Uppdatera.** En uppdatering stänger ofta ett hål som redan utnyttjas.
4. **Stanna upp när det är bråttom.** Stress, rädsla och vinster är bedragarens verktyg.
**Nätfiske** (phishing) är ett meddelande som låtsas komma från någon du litar på. Titta på den verkliga avsändaradressen och på vart länken leder. Om du tvekar, kontakta personen på ett annat sätt, med ett nummer du redan hade.
~~~py Hur lång tid skulle det ta att gissa ett lösenord? En stark angripare antas prova tio tusen miljoner gånger per sekund. Ändra värdena och jämför. Det finns inget rätt svar, bara överraskningar.
def years(symbols, length):
    guesses = symbols ** length / 2          # hälften av dem, i genomsnitt
    return guesses / 10_000_000_000 / 60 / 60 / 24 / 365

print("8 lower case letters:     ", round(years(26, 8), 6), "years")
print("8 of all kinds:           ", round(years(95, 8), 2), "years")
print("16 lower case letters:    ", round(years(26, 16)), "years")
print("5 random words of 7776:   ", round(years(7776, 5)), "years")
~~~
? Vilket konto ska du skydda först med tvåstegsverifiering?
- Det för spel
+ Din e-post
- Det för väderappen
= Nästan alla andra lösenord kan återställas genom din e-post.
? "Ditt paket väntar. Betala 19 kr inom två timmar." Vad gör du?
- Klickar och tittar
+ Går själv till företagets egen app eller adress
- Svarar och frågar
= Använd aldrig länken i meddelandet. Om det finns ett paket hittar du det på den riktiga sidan.
? Vilket lösenord är starkast?
- P@ssw0rd2026
- Din hunds namn och födelseår
+ Fyra eller fem slumpvis valda ord
= Längd och slump vinner. Kända knep som @ i stället för a är det första angriparna provar.
## support-method | Lös problem som ett proffs | 20
En bra supporttekniker kan inte alla svar. Metoden hittar dem.
1. **Lyssna och avgränsa.** Vad händer, vad borde hända, sedan när, för vem? Vad ändrades precis före?
2. **Se det själv.** Återskapa felet, eller be om en bild.
3. **Börja med det enkla och troliga.** Ström, kabel, omstart, rätt konto.
4. **Halvera problemet.** Fungerar det på en annan dator? Med ett annat konto? På ett annat nätverk? Varje svar tar bort hälften av möjligheterna.
5. **Ändra en sak i taget**, och ångra det som inte hjälpte.
6. **Kontrollera med användaren** att det fungerar, och skriv ner orsaken och lösningen.
Var vänlig. Den som ringer är redan stressad. "Jag tar reda på det" är ett bättre svar än en gissning.
~~~sort En person | Alla
Bara Kim kan inte skriva ut, andra kan = En person
Ingen på plan 2 har nätverk = Alla
En dator är långsam efter en uppdatering = En person
All e-post har stått still sedan 09:10 = Alla
Ditt eget lösenord fungerar inte = En person
~~~
> Frågan "Vilka fler har problemet?" avgör allt som följer. En person betyder att du tittar på datorn eller kontot. Många betyder en gemensam tjänst, och då informerar du först och söker sedan.
? En användare säger "internet är trasigt". Vad frågar du först?
- Har du provat att köpa en ny dator?
+ Vad är det som händer, och fungerar det för någon annan?
- Vad har du för lösenord?
= Du behöver veta vad och för vem. Lösenordet behöver du aldrig.
? Du ändrade tre inställningar och nu fungerar det. Vad är problemet?
- Inget
+ Du vet inte vilken som hjälpte, eller vad de andra kan ställa till med
= Ångra två av dem och se. Nästa gång löser du det på en minut.
? Ärendet är löst. Vad återstår?
- Inget
+ Att kontrollera med användaren och skriva ner orsak och lösning
- Att radera ärendet
= Dina anteckningar är skälet till att nästa ärende tar fem minuter i stället för två timmar.
#! project-home-network | Projekt: kartlägg ett nätverk | 90
Rita nätverket hemma, i skolan eller i en förening. Fråga ägaren först. Du får bara undersöka nätverk som du har tillstånd till.
~~~do Gör så här
- Skriv upp alla enheter: namn, typ och hur de är anslutna
- Hitta IP-adressen till din egen dator och till routern (`ipconfig` i Windows, `ip a` i Linux)
- Rita en bild med internet överst och enheterna nederst
- Kontrollera att routern inte har kvar sitt fabrikslösenord
- Kontrollera att det trådlösa nätverket använder WPA2 eller WPA3
- Uppdatera en enhet som inte har uppdaterats på länge
- Visa ritningen för någon och förklara vägen från deras telefon till en webbsida
~~~
=== IP-adresser, subnät, tjänster och felsökning. Det som en tekniker använder varje dag.
## binary-and-ip | Binära tal och IP-adresser | 25
En dator kan bara av och på, 1 och 0. I ett binärt tal är varje plats värd dubbelt så mycket som den till höger.
```
128  64  32  16   8   4   2   1
  1   1   0   0   0   0   0   0   = 128 + 64 = 192
```
En **IPv4-adress** är 32 bitar, skrivna som fyra tal från 0 till 255: `192.168.1.10`. En del berättar vilket nät det är och resten vilken enhet. **Masken** visar var gränsen går.
`/24` betyder att de första 24 bitarna är nätet. Då är `192.168.1` nätet och det sista talet är enheten.
Vissa adresser får bara användas på insidan: `10.x.x.x`, `172.16.x.x` till `172.31.x.x` och `192.168.x.x`. Routern översätter dem till en publik adress på vägen ut, vilket kallas **NAT**. Den nya versionen, **IPv6**, har 128 bitar, så det räcker till allt.
~~~drill binary
~~~
? Vad är 11000000 som decimalt tal?
+ 192
- 128
- 224
= 128 + 64 = 192.
? Vilken adress är privat?
- 8.8.8.8
+ 172.20.5.1
- 172.40.1.1
= 172.16 till 172.31 är privata. 172.40 ligger utanför det området.
? Två datorer har 192.168.1.10/24 och 192.168.2.10/24. Vad behöver de för att prata med varandra?
- Inget
+ En router
- En längre kabel
= De är i olika nät, och mellan nät går trafiken genom en router.
? En dator har gett sig själv en adress som börjar med 169.254. Vad betyder det?
+ Den fick inget svar från DHCP-servern
- Den har den bästa adressen
- Den är smittad
= Den kunde inte få någon adress, så den hittade på en som bara fungerar på samma kabel. Kontrollera kabeln, porten och DHCP-servern.
## subnetting | Dela upp nätverk i subnät | 30
Ett stort nätverk delas upp av två skäl: **ordning**, så att broadcast inte stör alla, och **säkerhet**, så att en gäst inte kan nå löneservern.
Varje extra bit i masken halverar nätet. Kom ihåg den här tabellen:
| Mask | Utskriven | Adresser | Användbara |
| /24 | 255.255.255.0 | 256 | 254 |
| /25 | 255.255.255.128 | 128 | 126 |
| /26 | 255.255.255.192 | 64 | 62 |
| /27 | 255.255.255.224 | 32 | 30 |
| /28 | 255.255.255.240 | 16 | 14 |
| /30 | 255.255.255.252 | 4 | 2 |
Två adresser kan inte användas av enheter: den första är nätets namn och den sista är **broadcast**, till alla.
Exempel: vilket nät hör `192.168.1.77/26` till? Steget är 64, så näten börjar på 0, 64, 128 och 192. 77 ligger mellan 64 och 128. Nätet är `192.168.1.64` och broadcast är `192.168.1.127`.
~~~drill subnet
~~~
~~~py Python kan kontrollera dina svar. Skriv `fits(devices)` som returnerar den minsta masken (det största talet efter snedstrecket) med plats för så många enheter. Glöm inte de två adresserna som inte kan användas.
import ipaddress
net = ipaddress.ip_interface("192.168.1.77/26").network
print(net, net.broadcast_address)

def fits(devices):
    return 24

print(fits(50))
--- check
for d, m in ((50, 26), (62, 26), (63, 25), (2, 30), (3, 29), (254, 24), (255, 23), (14, 28), (15, 27)):
    assert fits(d) == m, f'För {d} enheter är /{m} rätt, men funktionen ger /{fits(d)}.'
--- solution
def fits(devices):
    mask = 30
    while 2 ** (32 - mask) - 2 < devices:
        mask -= 1
    return mask

print(fits(50))
~~~
? Hur många enheter får plats i ett /27?
- 32
+ 30
- 27
= 32 adresser minus nät och broadcast.
? Vilket nät hör 10.0.0.200/25 till?
- 10.0.0.0
+ 10.0.0.128
- 10.0.0.192
= Steget är 128, så det finns två nät: från 0 och från 128.
? Varför ha gäster i ett eget nät?
- De får en snabbare anslutning
+ Så att en gästs enhet inte kan nå företagets egna datorer
= Uppdelningen hjälper bara om en brandvägg också styr vad som får passera mellan näten.
## dns-and-dhcp | DNS och DHCP | 25
Två tjänster gör så mycket av jobbet att ingen märker dem förrän de stannar.
**DHCP** lånar ut en adress till varje enhet som ansluter. Samtalet har fyra steg: discover, offer, request, acknowledge. Tillsammans med adressen kommer masken, routern (**default gateway**) och DNS-servrarna. Ge servrar och skrivare en fast adress, eller en reservation i DHCP-servern.
**DNS** svarar på frågor om namn. Det finns olika sorters svar:
| Typ | Berättar | Exempel |
| A | IPv4-adress | example.com → 203.0.113.10 |
| AAAA | IPv6-adress | example.com → 2001:db8::10 |
| CNAME | Ett annat namn på samma sak | www → example.com |
| MX | Vart e-posten ska | mail.example.com |
| TXT | Text, till exempel vem som får skicka e-post | v=spf1 … |
**TTL** säger hur länge ett svar får kommas ihåg. Sänk den dagen före en flytt, så slår ändringen igenom snabbt.
~~~sh Företaget har flyttat sin webbplats till 203.0.113.50, men en del kommer fortfarande till den gamla. Ta reda på varför.
@cmd dig (?:\+short )?example\.com
example.com.    2740   IN  A  203.0.113.10
;; SERVER: 192.168.1.1 (din egen router)
@cmd dig (?:\+short )?example\.com @ns1\.example\.net
example.com.    3600   IN  A  203.0.113.50
;; SERVER: ns1.example.net (den som äger svaret)
@cmd dig (?:\+short )?www\.example\.com @ns1\.example\.net
www.example.com.  3600  IN  CNAME  example.com.
@cmd dig example\.com MX
example.com.    3600   IN  MX  10 mail.example.com.
@goal Fråga din egen router: `dig example.com` :: out 203.0.113.10
@goal Fråga servern som äger svaret: `dig example.com @ns1.example.net` :: out 203.0.113.50
@goal Hitta vart e-posten går: `dig example.com MX` :: out mail.example.com
@goal Hur många sekunder dröjer det som mest innan din router frågar igen? `echo ... > seconds.txt` :: is seconds.txt 2740
@solution
dig example.com
dig example.com @ns1.example.net
dig example.com MX
echo 2740 > seconds.txt
~~~
? Nya datorer får inget nätverk, men de gamla fungerar tills de startas om. Vad misstänker du?
- DNS
+ DHCP
- Skärmdrivrutinen
= De gamla har fortfarande en lånad adress. De nya kan inte få någon: servern ligger nere eller så är adresserna slut.
? Du ska flytta en server i morgon. Vad gör du med TTL i dag?
+ Sänker den, till exempel till 300 sekunder
- Höjer den
- Inget
= Då kommer ingen ihåg den gamla adressen längre än fem minuter.
? Vart pekar MX-posten?
- På webbplatsen
+ På servern som tar emot e-post
- På DNS-servern
= MX står för mail exchange. En felaktig MX-post gör att e-posten inte kommer fram, fast webbplatsen fungerar.
## ports-and-protocols | Portar och protokoll | 25
IP-adressen leder till rätt byggnad, och **porten** till rätt dörr. En server kan ha många tjänster, var och en bakom sitt eget nummer.
**TCP** sätter upp en förbindelse och ser till att allt kommer fram, i rätt ordning. Det används för webb, e-post och filer. **UDP** bara skickar. Det används för tal, video och DNS, där snabbhet är viktigare än ett förlorat paket.
| Port | Tjänst | Kom ihåg |
| 22 | SSH | Säker fjärrstyrning |
| 53 | DNS | Namnuppslagning |
| 80, 443 | HTTP, HTTPS | Webb, 443 är krypterad |
| 445 | SMB | Fildelning i Windows, aldrig öppen mot internet |
| 3389 | RDP | Fjärrskrivbord, aldrig öppen mot internet |
"Connection refused" och "timed out" är två olika ledtrådar. Refused betyder att du nådde maskinen men att inget lyssnar där. Timed out betyder att något på vägen, ofta en brandvägg, kastade paketet.
~~~drill ports
~~~
? Du får "connection refused" på port 443. Vad säger det dig?
- Kabeln är trasig
+ Servern går att nå, men ingen webbtjänst lyssnar
- Lösenordet är fel
= Något svarade nej. Kontrollera om tjänsten är igång.
? Vilket protokoll passar ett telefonsamtal över nätet?
- TCP
+ UDP
= Ett förlorat paket ger ett kort klick. Att vänta på att det skickas om skulle ge en fördröjning.
? En server har port 3389 öppen mot internet. Vad gör du?
- Byter till port 3390
+ Stänger den och använder VPN eller en liknande säker väg in
- Inget, den har ett lösenord
= Öppna fjärrskrivbord hittas inom några minuter och angrips dygnet runt. Ett annat nummer döljer det bara en kort stund.
## windows-troubleshooting | Felsök Windows | 30
Börja med verktygen som redan finns där.
| Verktyg | Svarar på |
| Aktivitetshanteraren (Ctrl + Shift + Esc) | Vad använder processor, minne och disk just nu? |
| Loggboken | Vad hände 09:10? |
| Tjänster | Är tjänsten igång, och startar den av sig själv? |
| Tillförlitlighetsövervakaren | Vilken dag började det? |
**PowerShell** gör samma sak för en dator eller femhundra. Kommandona är byggda av ett verb och ett substantiv, så du kan nästan gissa dem.
```
Get-Process | Sort-Object CPU -Descending | Select-Object -First 5
Get-Service -Name Spooler
Restart-Service -Name Spooler
Get-WinEvent -LogName System -MaxEvents 20
Test-NetConnection server1 -Port 445
```
Kör alltid `Get-` före `Set-`, `Stop-` eller `Remove-`. Många kommandon har också `-WhatIf`, som visar vad som skulle hända utan att göra det.
~~~sh Ingen kan skriva ut. Kommandona nedan fungerar som i PowerShell. Hitta orsaken, åtgärda den och kontrollera.
@cmd Get-Service -Name Spooler
Status   Name      DisplayName
Stopped  Spooler   Print Spooler
@cmd Get-WinEvent -LogName System(?: -MaxEvents \d+)?
08:58  Error  The Print Spooler service terminated unexpectedly.
08:57  Error  C: is at or near capacity. 0 GB free.
@fail Restart-Service -Name Spooler|Start-Service -Name Spooler
Failed to start service 'Print Spooler'. There is not enough space on the disk.
@cmd Get-Volume -DriveLetter C
DriveLetter  Size    SizeRemaining
C            237 GB  0 GB
@cmd Clear-RecycleBin -DriveLetter C(?: -Force)?
Removed 41 GB.
@cmd Get-Volume -DriveLetter C | after Clear-RecycleBin
DriveLetter  Size    SizeRemaining
C            237 GB  41 GB
@cmd Start-Service -Name Spooler | after Clear-RecycleBin
@cmd Restart-Service -Name Spooler | after Clear-RecycleBin
@cmd Get-Service -Name Spooler | after (Start|Restart)-Service
Status   Name      DisplayName
Running  Spooler   Print Spooler
@goal Se att tjänsten har stannat: `Get-Service -Name Spooler` :: out Stopped  Spooler
@goal Ta reda på varför i loggen: `Get-WinEvent -LogName System` :: out near capacity
@goal Frigör utrymme: `Clear-RecycleBin -DriveLetter C` :: out Removed 41 GB
@goal Starta tjänsten och kontrollera att den är igång :: out Running  Spooler
@solution
Get-Service -Name Spooler
Get-WinEvent -LogName System
Clear-RecycleBin -DriveLetter C
Start-Service -Name Spooler
Get-Service -Name Spooler
~~~
> I verkligheten frågar du innan du tömmer någons papperskorg. Många använder den som arkiv.
? Vad gör -WhatIf?
- Ställer en fråga
+ Visar vad ett kommando skulle göra, utan att göra det
- Kör kommandot snabbare
= Använd det varje gång innan du ändrar många saker på en gång.
? Tjänsten stannar igen varje dag. Vilken är rätt åtgärd?
- Ett skript som startar om den varje timme
+ Att ta reda på varför den stannar
- Att installera om Windows
= Omstarten tar bort symptomet. Loggen berättar orsaken, som den fulla disken här.
? Var tittar du för att se vad som hände vid en viss tid?
- Aktivitetshanteraren
+ Loggboken
- Kontrollpanelen
= Aktivitetshanteraren visar bara nuet. Loggen minns.
#! project-office-network | Projekt: konstruera ett kontorsnät | 180
Ett företag med 45 personer ska flytta till nya lokaler. De har kontor, gäster, ett litet lager med skannrar, fyra kameror och två servrar. Du får blocket `10.20.0.0/22`.
~~~do Ditt förslag ska innehålla
- En adressplan med egna nät för kontor, gäster, lager, kameror och servrar, vart och ett med plats för dubbelt så många
- En ritning med router, brandvägg, switchar och accesspunkter
- En tabell över vad som får prata med vad. Utgå från "inget" och öppna det som behövs
- Vilka enheter som har fasta adresser, och varför
- En lista med ungefär vad utrustningen kostar, och vad som händer om varje del går sönder
- En sida till kunden utan ett enda tekniskt ord
~~~
~~~py Kontrollera din plan. Fyll i dina nät, så letar programmet efter överlapp och efter nät utanför blocket.
import ipaddress
block = ipaddress.ip_network("10.20.0.0/22")
plan = {"office": "10.20.0.0/25", "guests": "10.20.1.0/24", "servers": "10.20.1.0/28"}

def problems(plan):
    found = []
    return found

print(problems(plan))
--- check
r = problems({"a": "10.20.0.0/25", "b": "10.20.0.64/26"})
assert r, 'a och b överlappar, men funktionen hittar inget. Jämför varje par med overlaps().'
assert not problems({"a": "10.20.0.0/25", "b": "10.20.0.128/25"}), 'De här två överlappar inte och ska ge en tom lista.'
assert problems({"a": "10.21.0.0/24"}), '10.21.0.0/24 ligger utanför blocket. Använd subnet_of(block).'
--- solution
import ipaddress
from itertools import combinations
block = ipaddress.ip_network("10.20.0.0/22")
plan = {"office": "10.20.0.0/25", "guests": "10.20.1.0/24", "servers": "10.20.1.0/28"}

def problems(plan):
    nets = {name: ipaddress.ip_network(n) for name, n in plan.items()}
    found = [f"{name} is outside the block" for name, n in nets.items() if not n.subnet_of(block)]
    found += [f"{a} and {b} overlap" for a, b in combinations(nets, 2) if nets[a].overlaps(nets[b])]
    return found

print(problems(plan))
~~~
=== Konton, Microsoft 365, backup och service. Så sköts IT på ett företag.
## identity | Konton och behörigheter | 30
Vem är du, och vad får du göra? Det är två olika frågor. **Autentisering** bevisar vem du är. **Auktorisering** bestämmer vad du får göra.
På många företag håller **Active Directory** (AD) konton, datorer och grupper i det lokala nätet. **Microsoft Entra ID** gör jobbet för molntjänster. De två synkroniseras ofta, så att varje person har ett konto.
Tre regler räcker långt:
- **Lägsta möjliga behörighet.** Ge bara det som jobbet kräver. Administratörer har ett separat konto för administration.
- **Grupper, inte personer.** Personen placeras i en rollgrupp, till exempel `Finance`, och gruppen får behörigheten. När någon byter jobb ändrar du ett medlemskap.
- **Hela resan.** Börja, byta och sluta. De flesta bortglömda behörigheter finns hos dem som har bytt jobb inom företaget.
~~~py Hitta det som är fel i kontona. Returnera namnen på personer som är med i en grupp som deras avdelning inte ska ha, eller som har slutat men fortfarande är aktiva. Sortera namnen.
allowed = {"Finance": {"finance-files", "all-staff"}, "Sales": {"crm", "all-staff"}}
people = [
    {"name": "Kim", "dept": "Finance", "left": False, "active": True, "groups": {"finance-files", "all-staff"}},
    {"name": "Robin", "dept": "Sales", "left": False, "active": True, "groups": {"crm", "finance-files"}},
    {"name": "Alex", "dept": "Sales", "left": True, "active": True, "groups": {"all-staff"}},
]

def review(people, allowed):
    return []

print(review(people, allowed))
--- check
assert review(people, allowed) == ["Alex", "Robin"], f'Alex har slutat men är aktiv, och Robin har kvar finance-files. Funktionen ger {review(people, allowed)}.'
assert review([{"name": "Bo", "dept": "Sales", "left": True, "active": False, "groups": set()}], allowed) == [], 'Någon som har slutat och inte längre är aktiv är i sin ordning.'
assert review([{"name": "Cy", "dept": "IT", "left": False, "active": True, "groups": {"crm"}}], allowed) == ["Cy"], 'En avdelning som saknas i listan har inga behörigheter alls. Använd allowed.get(dept, set()).'
--- solution
allowed = {"Finance": {"finance-files", "all-staff"}, "Sales": {"crm", "all-staff"}}
people = [
    {"name": "Kim", "dept": "Finance", "left": False, "active": True, "groups": {"finance-files", "all-staff"}},
    {"name": "Robin", "dept": "Sales", "left": False, "active": True, "groups": {"crm", "finance-files"}},
    {"name": "Alex", "dept": "Sales", "left": True, "active": True, "groups": {"all-staff"}},
]

def review(people, allowed):
    found = []
    for p in people:
        extra = p["groups"] - allowed.get(p["dept"], set())
        if extra or (p["left"] and p["active"]):
            found.append(p["name"])
    return sorted(found)

print(review(people, allowed))
~~~
? Någon byter från ekonomi till försäljning. Vad glöms oftast bort?
- Att ge de nya behörigheterna
+ Att ta bort de gamla
- Att ändra e-postadressen
= Personen ber om det som saknas, men ingen ber om att bli av med något.
? Varför ge behörigheter till grupper och inte till personer?
+ Det är lättare att se och ändra vem som får göra vad
- Lagen kräver det
- Grupper är säkrare än lösenord
= Med 200 personer och 50 mappar blir enskilda behörigheter snabbt omöjliga att överblicka.
? En anställd slutar på fredag. Vad gör du först på fredag eftermiddag?
- Raderar kontot
+ Spärrar inloggningen och avslutar aktiva sessioner
- Väntar till måndag
= Radera senare, när filer och e-post har lämnats över. En spärr verkar direkt och går att ångra.
## microsoft-365 | Sköt Microsoft 365 | 30
Många företag har e-post, filer och möten i Microsoft 365. Som administratör arbetar du med några områden som hänger ihop.
| Del | Används för | Tänk på |
| Entra ID | Konton, grupper, inloggningsregler | Tvåstegsverifiering för alla |
| Exchange Online | E-post och kalendrar | Delade postlådor i stället för delade lösenord |
| SharePoint och Teams | Filer och samarbete | Vem äger teamet, och vad får delas utåt? |
| OneDrive | Personliga filer | Vad händer när personen slutar? |
| Intune | Datorer och telefoner | Kryptering, uppdateringar och fjärradering |
**Villkorsstyrd åtkomst** (Conditional Access) är regler för inloggning: till exempel tvåstegsverifiering för alla, ingen inloggning med gamla protokoll och bara hanterade datorer till känslig data. Testa varje regel på en liten grupp först. Ha ett nödkonto utanför reglerna, med ett mycket långt lösenord i ett kassaskåp och ett larm när det används.
Tre DNS-poster skyddar företagets namn i e-post: **SPF** listar vem som får skicka, **DKIM** signerar varje meddelande och **DMARC** säger vad mottagaren ska göra med dem som inte klarar kontrollen.
~~~sort Delad postlåda | Team | OneDrive
Alla i supporten svarar på info@ = Delad postlåda
Ett projekt med filer, chatt och möten = Team
Ditt eget halvfärdiga utkast = OneDrive
Fakturor som tre personer turas om att hantera via e-post = Delad postlåda
Dokument som måste finnas kvar när någon slutar = Team
~~~
? En ny regel för inloggning ska införas. Hur börjar du?
- Med alla på måndag morgon
+ Med en liten grupp och i rapportläge
- Med bara ledningen
= Då ser du vem som skulle ha blockerats, innan någon blockeras.
? Sex personer delar på ett lösenord till info@. Vad är bättre?
- Ett längre lösenord
+ En delad postlåda som var och en öppnar med sitt eget konto
- Sex kopior av varje mejl
= Då syns det vem som gjorde vad, och ingen behöver nytt lösenord när någon slutar.
? Vad gör DMARC?
- Krypterar e-post
+ Berättar för mottagare vad de ska göra med meddelanden som inte klarar kontrollen, och skickar rapporter
- Stoppar all skräppost
= Börja med p=none, läs rapporterna och skärp till quarantine och reject.
## backup | Backup som fungerar | 30
En backup finns av ett enda skäl: att **återställas**. Tills du har provat har du bara en förhoppning.
Regeln **3-2-1** är lätt att minnas: tre kopior, på två olika sorters lagring, varav en på en annan plats. I dag läggs en fjärde till: en kopia som **inte kan ändras**, eftersom utpressningsprogram letar efter backuperna först.
Två frågor avgör upplägget. Fråga verksamheten, inte teknikern:
- **RPO:** hur mycket arbete får gå förlorat? Backup varje natt betyder upp till 24 timmar.
- **RTO:** hur lång tid får det ta tills det fungerar igen?
Synkronisering är inte backup. Om du raderar en fil i en synkroniserad mapp raderas den överallt.
~~~calc
Backup körs var fjärde timme. Hur många timmars arbete kan i värsta fall gå förlorade? = 4 ± 0 h
Du återställer 2 000 GB med 100 MB per sekund. Hur många timmar tar det? 1 GB = 1 000 MB. = 5.6 ± 0.2 h
En full kopia är 500 GB och varje dag ändras 10 GB. Hur mycket lagring behövs för en full och 30 dagliga ändringar? = 800 ± 5 GB
~~~
> Gör ett återställningstest varje kvartal. Välj en fil, en postlåda och en hel server. Skriv upp hur lång tid det tog. Den siffran är ditt verkliga RTO, vad det än står i planen.
? Filerna ligger i en mapp som synkroniseras med molnet. Är det en backup?
- Ja, det finns två kopior
+ Nej, fel och raderingar synkroniseras också
= Versionshistorik hjälper ett tag, men det behövs en separat kopia.
? Vilken kopia klarar sig bäst mot utpressningsprogram?
- Den på en disk som alltid är ansluten
+ En som inte kan ändras eller som inte är ansluten
- Den i samma server
= En angripare med administratörsrättigheter raderar allt som går att nå.
? Vem bestämmer hur mycket data som får gå förlorad?
- IT-teknikern
+ Den som ansvarar för verksamheten
- Leverantören
= IT säger vad varje nivå kostar. Verksamheten väljer.
## service-management | Ärenden, prioritet och service | 25
En support utan ordning hjälper den som ropar högst. Med ordning hjälper den där det gör störst nytta.
**Prioritet** kommer av två frågor: hur många är drabbade (påverkan), och hur länge kan det vänta (brådska)?
| Vem är drabbad | Kan vänta | Brådskande |
| Många drabbade | Prioritet 2 | Prioritet 1 |
| Få drabbade | Prioritet 4 | Prioritet 3 |
Skilj på tre sorters ärenden. En **incident** är något som har stannat, och målet är att snabbt få igång det igen. Ett **problem** är orsaken bakom, och det får ta tid. En **begäran** är en beställning, till exempel en ny dator.
Bra anteckningar svarar på: vad var felet, vad var orsaken, vad gjorde vi och hur vet vi att det fungerar?
~~~py Sortera kön. Lägsta prioritetssiffran först, och det äldsta först när de är lika. `many` och `urgent` ger prioriteten enligt tabellen.
tickets = [
    {"id": 1, "many": False, "urgent": False, "age": 90},
    {"id": 2, "many": True, "urgent": True, "age": 5},
    {"id": 3, "many": False, "urgent": True, "age": 30},
    {"id": 4, "many": True, "urgent": False, "age": 60},
    {"id": 5, "many": False, "urgent": True, "age": 45},
]

def queue(tickets):
    return [t["id"] for t in tickets]

print(queue(tickets))
--- check
r = queue(tickets)
assert r[0] == 2, 'Ärende 2 drabbar många och är brådskande, så det kommer först.'
assert r == [2, 4, 5, 3, 1], f'Ordningen ska vara [2, 4, 5, 3, 1], men den är {r}. Många drabbade är prioritet 2, få och brådskande är prioritet 3.'
--- solution
tickets = [
    {"id": 1, "many": False, "urgent": False, "age": 90},
    {"id": 2, "many": True, "urgent": True, "age": 5},
    {"id": 3, "many": False, "urgent": True, "age": 30},
    {"id": 4, "many": True, "urgent": False, "age": 60},
    {"id": 5, "many": False, "urgent": True, "age": 45},
]

def queue(tickets):
    def priority(t):
        if t["many"]:
            return 1 if t["urgent"] else 2
        return 3 if t["urgent"] else 4
    return [t["id"] for t in sorted(tickets, key=lambda t: (priority(t), -t["age"]))]

print(queue(tickets))
~~~
? E-postservern ligger nere för alla. Vad är första målet?
- Att hitta grundorsaken
+ Att få igång den igen, och berätta för folk
- Att skriva en rapport
= Återställ först. Orsaken undersöks efteråt, som ett problem.
? Samma skrivare har startats om av supporten 14 gånger. Vad bör hända?
- En femtonde omstart
+ Ett problemärende som hittar orsaken
- Användaren bör vara försiktigare
= Fjorton incidenter med samma orsak är ett problem.
? Vilken anteckning är mest användbar?
- Fixat
+ Disk C var full av gamla loggar. Raderade 40 GB och ordnade rensning varje vecka. Kontrollerat med Kim.
- Användarfel
= Nästa person kan göra samma sak, och kan se om det kommer tillbaka.
#! project-small-company | Projekt: IT för ett litet företag | 480
Ett företag med 20 personer har delade lösenord, ingen backup och en server under ett skrivbord. Du har en månad och en begränsad budget. Det är ett mycket vanligt första jobb.
~~~do Leverera
- En lista över allt: datorer, konton, tjänster, leverantörer och vad de kostar
- De fem största riskerna, i ordning, med ett förslag för var och en
- Egna konton för alla, med tvåstegsverifiering
- En backup enligt 3-2-1 och en rapport från en återställning som du har gjort
- En checklista för nyanställda och en för dem som slutar
- Ett sätt att anmäla fel, och en lista över vad som räknas som brådskande
- En kurs på en timme för personalen om lösenord och nätfiske
~~~
~~~do Öva på riktigt
- Bygg det i en gratis testmiljö eller med två virtuella maskiner
- Låt en kompis spela ägaren och ställa svåra frågor om kostnaden
- Håll kursen för riktiga människor, och ändra den efteråt
~~~
=== Övervaka, dokumentera, ändra och återställ. För dig som har ansvaret när det gäller.
## monitoring | Övervakning som väcker rätt person | 30
Bra övervakning upptäcker problem före användarna, och är tyst resten av tiden.
Mät utifrån och in. Först: **kan användaren göra sitt jobb?** Sedan tjänsterna, och sist den enskilda servern. En server med 95 procent processorlast kan må utmärkt, om användarna är nöjda.
Varje larm måste klara tre frågor: behöver någon göra något, nu, och vet de vad? Annars är det information och hör hemma i ett diagram. För många larm lär folk att strunta i alla.
Ett enstaka dåligt värde är brus. Kräv att det håller i sig, och låt larmet släppa vid ett lägre värde än det utlöstes, så att det inte fladdrar.
~~~py Skriv `alarms(values, limit, count)` som returnerar platserna där ett larm **börjar**. Det börjar när `count` värden i rad är över `limit`. Samma larm får inte börja igen förrän ett värde har varit på eller under gränsen.
def alarms(values, limit, count):
    return [i for i, v in enumerate(values) if v > limit]

print(alarms([50, 95, 60, 95, 96, 97, 98, 40, 95, 95, 95], 90, 3))
--- check
r = alarms([50, 95, 60, 95, 96, 97, 98, 40, 95, 95, 95], 90, 3)
assert 1 not in r, 'Ett enstaka högt värde på plats 1 ska inte ge larm.'
assert r == [5, 10], f'Larmen ska börja på plats 5 och 10, men funktionen ger {r}.'
assert alarms([90, 90, 90], 90, 2) == [], 'Exakt på gränsen är inte över den.'
--- solution
def alarms(values, limit, count):
    starts, row = [], 0
    for i, v in enumerate(values):
        row = row + 1 if v > limit else 0
        if row == count:
            starts.append(i)
    return starts

print(alarms([50, 95, 60, 95, 96, 97, 98, 40, 95, 95, 95], 90, 3))
~~~
? Teamet får 200 larm om dagen och agerar på tre. Vad gör ni?
- Anställer fler
+ Tar bort eller ändrar dem som ingen behöver agera på
- Stänger av alla
= Gå igenom en vecka. Varje larm måste leda till en åtgärd, annars ska det vara ett diagram.
? Vilken är den bästa enskilda saken att övervaka för en webbutik?
- Serverns processor
+ Att ett testköp går igenom
- Antalet filer
= Det kontrollerar hela kedjan, precis som kunden upplever den.
? En disk är full till 80 procent. När är det bråttom?
- Alltid
+ Det beror på hur snabbt den fylls
- Aldrig
= 80 procent som växer med en procent om året kan vänta. En procent i timmen kan det inte.
## change-and-documentation | Ändra utan kaos | 30
De flesta stora avbrott börjar med en ändring som någon gjorde. Det är inget skäl att sluta ändra, men ett skäl att göra det i små, kontrollerade steg.
En ändring behöver fem svar: **vad** och varför, **vilka påverkas**, **hur testar vi**, **hur backar vi** och **hur vet vi att det lyckades**? Vägen tillbaka måste vara provad i förväg. Bestäm en tid då ni vänder, innan ni börjar.
Dokumentation har olika läsare:
- **Ritningen:** hur hänger det ihop? En sida.
- **Körinstruktionen** (runbook): vad gör jag klockan 03:00 när larm X kommer? Exakta kommandon.
- **Beslutet:** varför valde vi det här? En halv sida, med alternativen ni valde bort.
Lägg dokumenten där folk letar, med en ägare och ett datum. En felaktig manual är värre än ingen.
~~~sort Standardändring | Behöver godkännas | Nödläge
Byta ett tangentbord = Standardändring
Månadens uppdateringar enligt vanlig rutin = Standardändring
Ny brandvägg för hela företaget = Behöver godkännas
Flytta databasen till en ny server = Behöver godkännas
Täppa till ett hål som angripare utnyttjar just nu = Nödläge
~~~
? Klockan är 23:30, ändringen skulle vara klar 23:00 och "fungerar nästan". Vad gör ni?
- Fortsätter, det är nästan klart
+ Backar, som ni bestämde i förväg
- Går hem
= Därför bestäms tiden innan, när alla är utvilade. "Nästan" är så nätter blir till morgnar.
? Vad hör hemma i en körinstruktion?
- Systemets historia
+ Exakta steg, kommandon och vem man ska ringa
- Namnen på alla som har arbetat med det
= Läsaren är trött och stressad. Låt en ny kollega prova den, och förbättra det som var otydligt.
? Varför skriva ner alternativen som ni valde bort?
+ Så att nästa person slipper börja om diskussionen utan att känna till skälen
- För att skylla på någon
- För att det ser grundligt ut
= Om två år kan förutsättningarna ha ändrats. Då går det att se om skälen fortfarande håller.
## disaster-recovery | När allt ligger nere | 35
Brand, utpressningsprogram eller trasig kylning: en dag händer det. En återställningsplan gör panik till en lista.
Börja med verksamheten. Vilka aktiviteter måste fungera, och vad är de beroende av? Ordningen blir oftast: nätverk och el, identiteter (utan inloggning fungerar inget), backuper, databaser och till sist program.
Ha planen **någonstans som inte är beroende av det som ligger nere**. En plan på filservern hjälper inte när filservern är krypterad. Skriv ut telefonnumren.
Öva. Börja med en **skrivbordsövning**: två timmar runt ett bord med en påhittad händelse. Återställ sedan på riktigt i en isolerad miljö.
~~~py Räkna ut i vilken ordning systemen måste startas. `needs` berättar vad varje system kräver. Returnera en lista där allt kommer efter det som det behöver, i bokstavsordning när flera är möjliga. Ge `ValueError` om det finns en cirkel.
needs = {
    "shop": ["database", "identity"],
    "database": ["storage"],
    "identity": ["network"],
    "storage": ["network"],
    "network": [],
}

def start_order(needs):
    return sorted(needs)

print(start_order(needs))
--- check
r = start_order(needs)
assert sorted(r) == sorted(needs), 'Varje system ska finnas i listan exakt en gång.'
for s, ds in needs.items():
    for d in ds: assert r.index(d) < r.index(s), f'{s} startas före {d}, som det behöver.'
assert r == ["network", "identity", "storage", "database", "shop"], f'När flera kan starta ska du ta dem i bokstavsordning. Du fick {r}.'
try: start_order({"a": ["b"], "b": ["a"]})
except ValueError: pass
except RecursionError: raise AssertionError('En cirkel får funktionen att köra för evigt. Upptäck att inget kan startas, och ge ValueError.')
else: raise AssertionError('a behöver b och b behöver a. Det ska ge ValueError.')
--- solution
needs = {
    "shop": ["database", "identity"],
    "database": ["storage"],
    "identity": ["network"],
    "storage": ["network"],
    "network": [],
}

def start_order(needs):
    order = []
    while len(order) < len(needs):
        ready = sorted(s for s in needs if s not in order and all(d in order for d in needs[s]))
        if not ready:
            raise ValueError("circle: " + ", ".join(sorted(set(needs) - set(order))))
        order.append(ready[0])
    return order

print(start_order(needs))
~~~
? Var ska återställningsplanen finnas?
- Bara på filservern
+ Även på papper eller någonstans som inte är beroende av era egna system
- I chefens huvud
= Den dag ni behöver den kan era egna system vara utom räckhåll.
? Varför kommer identiteter tidigt i ordningen?
- Det är lättast
+ Nästan allt annat kräver att någon kan logga in
- Det är minst
= Tänk också på er själva: hur loggar ni in när inloggningstjänsten ligger nere?
? Den återställda servern fungerar. Vad kontrollerar du innan användarna släpps in?
- Att den ser bra ut
+ Att det som orsakade skadan är borta och att datan är komplett
- Inget
= Om angriparen är kvar får ni börja om från början i morgon.
## lead-it | Led IT som en tjänst | 30
På den här nivån är det svåra att välja. Det finns alltid mer att göra än det finns tid och pengar till.
**Översätt till konsekvenser.** "Servern är gammal" rör inte en ledningsgrupp. "Om den går sönder kan vi inte fakturera på tre dagar, och chansen att det händer inom två år är ungefär en på tre" gör det.
**Totalkostnaden** är mer än inköpet: licenser, el, tid, utbildning och avveckling. Jämför över hela livslängden, ofta tre till fem år.
**Leverantörer** behöver en ägare på er sida. Kom överens om vad som mäts, vad som händer när det inte hålls och hur ni får tillbaka er data när ni lämnar.
**Automatisera** det som görs ofta och alltid på samma sätt. Automatisera inte en dålig process, för då gör ni bara fel snabbare.
~~~py Jämför två förslag över fem år. Returnera namnet på det billigaste och skillnaden i kronor. `once` betalas i början och `yearly` varje år. Timmarna är per år.
options = {
    "own server": {"once": 90000, "yearly": 12000, "hours": 60},
    "cloud service": {"once": 10000, "yearly": 38000, "hours": 10},
}

def cheapest(options, years, hour_cost):
    return "own server", 0

print(cheapest(options, 5, 600))
--- check
assert cheapest(options, 5, 600) == ("cloud service", 100000), f'Med 600 kr i timmen är molntjänsten 100000 kr billigare över fem år, men du fick {cheapest(options, 5, 600)}.'
assert cheapest(options, 5, 100) == ("own server", 25000), 'Med 100 kr i timmen är den egna servern 25000 kr billigare. Räkna i stället för att skriva svaret.'
--- solution
options = {
    "own server": {"once": 90000, "yearly": 12000, "hours": 60},
    "cloud service": {"once": 10000, "yearly": 38000, "hours": 10},
}

def cheapest(options, years, hour_cost):
    totals = {n: o["once"] + years * (o["yearly"] + o["hours"] * hour_cost) for n, o in options.items()}
    best, second = sorted(totals, key=totals.get)[:2]
    return best, totals[second] - totals[best]

print(cheapest(options, 5, 600))
~~~
? Hur beskriver du en risk för ledningen?
- Med tekniska detaljer
+ Vad som kan hända, hur troligt det är, vad det kostar och vad du föreslår
- Genom att säga att det är bråttom
= De fattar beslut om pengar och risk varje dag. Ge dem samma sorts underlag för IT.
? En uppgift tar två minuter, görs två gånger om året och är enkel. Ska den automatiseras?
- Ja, allt ska det
+ Nej, det kostar mer att bygga och underhålla än det ger
= Fyra minuter om året. Ta det som görs varje dag, eller det som blir fel när det görs för hand.
? Vad kommer du överens om med en molnleverantör innan du skriver på?
- Färgen på loggan
+ Hur ni får ut er data, och vad som händer när tjänsten ligger nere
= Det är lätt att komma in. Vägen ut måste bestämmas medan ni fortfarande har något att förhandla med.
#! project-recovery-exercise | Slutprojekt: återställningsövningen | 900
Led en riktig övning, på ett företag, i en förening eller med vänner som spelar rollerna. Du ansvarar för scenariot, planen och lärdomarna.
~~~do Före
- Välj tre viktiga aktiviteter och kom överens om RPO och RTO med den som är ansvarig
- Rita vad de är beroende av, ända ner till el och inloggning
- Skriv planen: ordning, kommandon, kontakter och vem som bestämmer
- Skriv ett scenario med fem händelser som kommer under övningen, till exempel "gårdagens backup är skadad"
~~~
~~~do Under och efter
- Kör skrivbordsövningen på två timmar, med en person som bara antecknar
- Återställ minst ett system på riktigt i en isolerad miljö och ta tid
- Jämför tiderna med det RTO som utlovats
- Håll en genomgång utan skuld: vad hjälpte, vad saknades, vad var tur?
- Gör en lista med ägare och datum för varje förbättring, och följ upp efter en månad
- Presentera resultatet för en beslutsfattare på tio minuter
~~~
? Övningen visar att återställningen tar 30 timmar, men 8 utlovades. Vad gör du?
- Skriver 8 i rapporten
+ Visar siffran och föreslår antingen en investering eller ett nytt löfte
- Övar tills siffran stämmer
= Syftet med övningen är att hitta skillnaden en lugn tisdag.
