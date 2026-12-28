title: Linux
short: Lär dig Linux i en terminal i webbläsaren. Från det första kommandot till säkra servrar, Nginx, lagring och automatisering med Ansible.
intro: De flesta servrar på internet kör Linux, och det gör också telefoner, robotar och datorer i fabriker. Du skriver riktiga kommandon från första lektionen, i en terminal där inget kan gå sönder.
need: Bara webbläsaren. Från nivån Yrke är det bra att ha en gammal dator eller en virtuell maskin med Ubuntu.
outcomes: röra dig och hantera filer säkert i terminalen; söka i och sammanfatta loggar på några sekunder; hantera användare, rättigheter och tjänster; skriva skript som andra kan lita på; köra en webbserver med HTTPS; säkra, övervaka och automatisera många servrar
=== Terminalen, filer och mappar. Du skriver dina första kommandon inom en minut.
@old linux 0 find-your-way
## create-and-move | Skapa, kopiera och flytta | 20
Att se sig omkring är ofarligt. Nu ändrar du saker. Fyra kommandon gör nästan allt:
```
mkdir photos              # skapa en mapp
cp plan.txt copy.txt      # kopiera
mv copy.txt photos/       # flytta, eller ge ett nytt namn
rm photos/copy.txt        # ta bort
```
`rm` har ingen papperskorg. Det som tas bort är borta. Kör därför först `ls` med samma mönster, titta på listan och byt sedan `ls` mot `rm`.
Stjärnan `*` matchar vad som helst. `*.jpg` betyder alla filer som slutar på .jpg.
Använd piltangenterna och Tab. Pil upp hämtar tillbaka det senaste kommandot, och Tab skriver klart filnamnet. Proffs skriver mycket mindre än det ser ut.
~~~sh Städa upp i en stökig mapp. Samla bilderna i en mapp och anteckningarna i en annan, och ta bort den tillfälliga filen.
@dir /home/student/mess
@file /home/student/mess/cat.jpg
jpg
@file /home/student/mess/beach.jpg
jpg
@file /home/student/mess/todo.txt
Buy cable
@file /home/student/mess/ideas.txt
Robot that waters plants
@file /home/student/mess/old.tmp
x
@cwd /home/student/mess
@goal Skapa mapparna `pictures` och `notes` :: exists /home/student/mess/notes
@goal Flytta bilderna till `pictures` :: exists /home/student/mess/pictures/beach.jpg
@goal Flytta textfilerna till `notes` :: exists /home/student/mess/notes/todo.txt
@goal Ta bort `old.tmp` :: gone /home/student/mess/old.tmp
@goal Ge `ideas.txt` det nya namnet `robot.txt` :: exists /home/student/mess/notes/robot.txt
@solution
mkdir pictures notes
mv *.jpg pictures/
mv *.txt notes/
rm old.tmp
mv notes/ideas.txt notes/robot.txt
~~~
? Vilket kommando ger en fil ett nytt namn?
- rename
+ mv
- cp
= Att flytta en fil till ett nytt namn i samma mapp är samma sak som att byta namn på den.
? Vad gör du före rm *.log?
- Inget
+ Kör ls *.log och kontrollerar listan
- Startar om
= Då ser du exakt vad som kommer att försvinna.
? Vad gör Tab i terminalen?
- Fyra mellanslag
+ Skriver klart namnet på filen eller kommandot
- Byter fönster
= Det sparar tid och skyddar mot stavfel.
## pipes-and-redirection | Koppla ihop kommandon | 20
Styrkan i Linux är många små verktyg som kan kopplas ihop. Tecknet `|` kallas **pipe** (rör). Det skickar svaret från ett kommando rakt in i nästa.
```
cat visitors.txt | sort | uniq -c | sort -rn | head -3
```
Läs det som en mening: ta filen, sortera den, räkna de lika raderna, sortera med det största talet först och visa de tre första.
Du kan också skicka svaret till en fil. `>` skriver en **ny** fil och raderar det som fanns där. `>>` lägger till i slutet.
```
echo "Monday" > week.txt
echo "Tuesday" >> week.txt
```
~~~sh Filen `votes.txt` har en röst per rad. Räkna rösterna och hitta vinnaren.
@file /home/student/votes.txt
robot
drone
robot
rover
robot
drone
@goal Visa hur många röster det finns totalt: `wc -l votes.txt` :: ran wc -l
@goal Spara rösterna i bokstavsordning i `sorted.txt` :: is /home/student/sorted.txt drone\ndrone\nrobot\nrobot\nrobot\nrover
@goal Visa hur många röster var och en fick :: out 3 robot
@goal Lägg till raden `winner: robot` i slutet av `sorted.txt` :: has /home/student/sorted.txt winner: robot
@solution
wc -l votes.txt
sort votes.txt > sorted.txt
sort votes.txt | uniq -c | sort -rn
echo "winner: robot" >> sorted.txt
~~~
? Vad är skillnaden mellan > och >>?
- Ingen
+ > raderar det gamla innehållet, >> lägger till i slutet
- >> är snabbare
= Ett enda > på fel ställe kan tömma en viktig fil.
? Varför måste du sortera före uniq -c?
- Det ser snyggare ut
+ uniq jämför bara rader som ligger intill varandra
- uniq fungerar bara med tal
= Lika rader måste komma efter varandra för att räknas ihop.
? Vad gör pipen?
+ Skickar utdata från ett kommando in i nästa
- Kopierar en fil
- Pausar kommandot
= Många små verktyg tillsammans löser problem som inget enskilt klarar.
## read-and-search | Läs och sök i filer | 20
En logg kan ha en miljon rader. Du läser aldrig allt. Du väljer vad du ska titta på.
| Kommando | Gör |
| `head -5 file` | De fem första raderna |
| `tail -5 file` | De fem sista, där nyheterna finns |
| `tail -f file` | Följer filen direkt |
| `grep word file` | Raderna som innehåller ordet |
| `grep -i`, `-v`, `-c`, `-n` | Strunta i stora och små bokstäver, uteslut, räkna, visa radnummer |
| `find . -name "*.conf"` | Söker efter filer på namn |
`less` öppnar en lång fil så att du kan bläddra. Tryck `q` för att avsluta och `/` för att söka.
~~~sh Någon har gömt en nyckel i en av filerna under `house`. Hitta den.
@file /home/student/house/kitchen/list.txt
milk
bread
@file /home/student/house/attic/box.txt
old photos
the KEY is under the red stone
@file /home/student/house/garage/tools.txt
hammer
saw
@goal Visa alla filer under `house` med `find` :: out house/attic/box.txt
@goal Hitta raden med ordet key, oavsett stora eller små bokstäver: `grep -ri key house` :: out the KEY is under the red stone
@goal Skriv färgen på stenen i `answer.txt`, på engelska som i filen :: is /home/student/answer.txt red
@solution
find house -type f
grep -ri key house
echo red > answer.txt
~~~
? Vilket kommando visar de senaste händelserna i en logg?
- head
+ tail
- sort
= Nya rader läggs till i slutet av filen.
? Vad visar grep -v error log.txt?
- Bara rader med error
+ Alla rader utan error
- Antalet fel
= -v vänder på sökningen. Praktiskt för att ta bort brus.
? Vad gör -r i grep -r?
+ Söker i alla filer i mappen och nedåt
- Sorterar baklänges
- Raderar träffarna
= r står för rekursivt: ner genom alla mappar.
#! project-first-server | Projekt: din egen Linuxdator | 120
Nu är det dags att göra det på riktigt. En gammal bärbar dator, en liten enkortsdator eller en virtuell maskin fungerar lika bra.
~~~do Gör så här
- Ladda ner Ubuntu från ubuntu.com och kontrollera filens kontrollsumma
- Installera det i en virtuell maskin, eller på en gammal dator där inget behöver sparas
- Uppdatera: `sudo apt update && sudo apt upgrade`
- Skapa mapparna `projects`, `notes` och `backup` med ett enda kommando
- Hitta IP-adressen med `ip a` och det lediga utrymmet med `df -h`
- Skriv en anteckning om varje kommando du lär dig, i en textfil, bara med terminalen
- Stäng av den och starta den igen. Hitta dina anteckningar
~~~
~~~sh Värm upp här. Skapa mapparna och skriv den första anteckningen.
@goal Mapparna `projects`, `notes` och `backup` finns :: exists /home/student/backup
@goal `notes/commands.txt` innehåller en rad om `ls` :: has /home/student/notes/commands.txt ls
@goal Det finns en kopia av anteckningen i `backup` :: exists /home/student/backup/commands.txt
@solution
mkdir projects notes backup
echo "ls shows files" > notes/commands.txt
cp notes/commands.txt backup/
~~~
? Varför kontrollera kontrollsumman på en fil som du har laddat ner?
- För att göra den mindre
+ För att se att den är komplett och inte har ändrats
- Det behövs för att starta installationen
= Om en enda bit skiljer blir kontrollsumman helt annorlunda.
? Vad gör sudo?
- Snabbar upp kommandot
+ Kör kommandot som administratör
- Ångrar det senaste kommandot
= Med sudo kan du förstöra systemet. Läs raden en gång till innan du trycker på Enter.
? sudo apt update && sudo apt upgrade. Vad betyder &&?
- Kör båda samtidigt
+ Kör den andra bara om den första lyckades
- Kör den andra bara om den första misslyckades
= Det skyddar dig från att fortsätta när något redan har gått fel.
=== Användare, rättigheter, processer och skript. Du sköter en dator.
@old linux 4 permissions
## users-and-groups | Användare och grupper | 20
Linux är gjort för många användare samtidigt. Varje person och varje tjänst har ett eget konto, och `root` får göra allt.
```
sudo useradd -m -s /bin/bash kim      # ny användare med en hemmapp
sudo passwd kim                       # välj ett lösenord
sudo usermod -aG developers kim       # lägg till i en grupp
id kim
```
Bokstaven `a` i `-aG` är viktig. Den betyder **lägg till**. Utan den slängs Kim ut ur alla andra grupper.
Tjänster som webbservrar har egna konton utan inloggning. Om någon bryter sig in i webbservern får de bara det som det kontot får röra.
~~~sh Kim är ny. Skapa kontot, lägg till det i gruppen `developers` och kontrollera det.
@cmd id kim
id: 'kim': no such user
@rootcmd useradd (?:-m |-s \S+ )*kim
@fail usermod -aG developers kim
usermod: user 'kim' does not exist
@rootcmd usermod -aG developers kim | after useradd
@fail usermod -G developers kim
Försiktigt: utan -a skulle Kim förlora alla andra grupper. Använd -aG.
@cmd id kim | after useradd
uid=1002(kim) gid=1002(kim) groups=1002(kim)
@cmd id kim | after usermod -aG
uid=1002(kim) gid=1002(kim) groups=1002(kim),1500(developers)
@rootcmd groupadd developers
@goal Skapa användaren `kim` med en hemmapp och `/bin/bash` :: ran useradd.*-m.*kim
@goal Lägg till Kim i `developers` utan att ta bort andra grupper :: ran usermod -aG developers kim
@goal Kontrollera med `id kim` :: out 1500(developers)
@solution
sudo useradd -m -s /bin/bash kim
sudo usermod -aG developers kim
id kim
~~~
? Vad händer med usermod -G docker kim, utan a?
- Inget särskilt
+ Kim tas bort från alla andra extra grupper
- Kim blir root
= Om den förlorade gruppen var sudo kan Kim inte längre administrera maskinen.
? Varför har webbservern ett eget konto?
+ Så att ett intrång där inte ger åtkomst till allt annat
- Den startar snabbare
- Så att den kan ha ett lösenord
= Lägsta möjliga behörighet gäller både program och människor.
? Hur arbetar du som administratör?
- Inloggad som root hela dagen
+ Med ditt eget konto, och sudo när det behövs
- Med ett konto som alla delar på
= Då visar loggen vem som gjorde vad, och ett vanligt misstag gör mindre skada.
## processes | Processer och signaler | 20
Varje program som körs är en **process** med ett eget nummer, ett PID. `ps` visar dem, och `top` följer dem direkt.
```
ps aux --sort=-%cpu | head -5     # vem använder mest processor?
kill 4211                         # be den avsluta
kill -9 4211                      # tvinga den
```
`kill` skickar en **signal**. Den vanliga, SIGTERM, låter programmet spara och stänga. `-9`, SIGKILL, rycker bort det mitt i det som det gör. Prova alltid den vänliga först.
Lägg till `&` för att köra något i bakgrunden. Ett långt jobb i en fjärrsession bör startas i `tmux`, så att det överlever ett avbrott i anslutningen.
~~~sh Datorn är långsam. Hitta processen som använder processorn och avsluta den, vänligt först.
@cmd ps aux(?: --sort=-%cpu)?
USER   PID   %CPU %MEM COMMAND
kim    4211  98.7  1.2 python3 report.py
root    812   0.3  0.5 /usr/sbin/sshd
www     955   0.2  1.1 nginx: worker process
@cmd kill 4211
@fail kill -9 4211
Ask kindly first: kill 4211
@cmd ps aux(?: --sort=-%cpu)? | after kill 4211
USER   PID   %CPU %MEM COMMAND
kim    4211  99.1  1.2 python3 report.py
root    812   0.3  0.5 /usr/sbin/sshd
@cmd kill -9 4211 | after kill 4211
@cmd ps aux(?: --sort=-%cpu)? | after kill -9 4211
USER   PID   %CPU %MEM COMMAND
root    812   0.3  0.5 /usr/sbin/sshd
www     955   0.2  1.1 nginx: worker process
@fail kill (?:812|955)
Not that one! It is needed by others.
@goal Hitta processen: `ps aux --sort=-%cpu` :: out 98.7
@goal Be den avsluta :: ran ^(sudo )?kill 4211
@goal Den lyssnar inte. Tvinga den :: ran kill -9 4211
@goal Kontrollera att den är borta och att webbservern fortfarande är igång :: ran ps aux
@solution
ps aux --sort=-%cpu
kill 4211
ps aux
kill -9 4211
ps aux
~~~
> Fråga Kim innan du avslutar rapporten, om du kan. Den kan ha körts sedan i går, och då är en timmes väntan bättre än att börja om.
? Varför inte kill -9 direkt?
- Det är långsammare
+ Programmet får ingen chans att spara sin data
- Det behöver ett lösenord
= Särskilt databaser kan behöva en lång reparation efteråt.
? Du startar ett jobb på två timmar över SSH, och nätet bryts. Hur undviker du att förlora det?
- Kör snabbare
+ Startar det i tmux, eller som en tjänst
- Håller locket öppet
= Sessionen lever på servern, och du ansluter till den igen.
? Vad är ett PID?
+ Processens nummer
- Programmets lösenord
- Storleken i minnet
= Du använder numret för att säga exakt vilken process du menar.
@old linux 1 search-the-log
## text-tools | Klipp, räkna och ändra text | 25
Tre verktyg gör text till svar.
```
cut -d';' -f2 data.csv                 # kolumn två
sed 's/old/new/g' file                 # byt ut
awk '{ sum += $2 } END { print sum }' file
```
`awk` delar varje rad i kolumner: `$1`, `$2` och så vidare. Ett mönster före klammern väljer rader, och `END` körs sist.
`awk '$9 >= 500 { n[$7]++ } END { for (p in n) print n[p], p }' access.log` räknar serverfel per sida.
Testa `sed` på skärmen först. När resultatet är rätt lägger du till `-i.bak`. Då ändras filen och en kopia sparas.
~~~sh Filen har maskin, minuter av stopp och orsak. Svara på frågorna.
@file /home/student/stops.txt
press 12 sensor
robot 45 gripper
press 8 sensor
belt 30 motor
robot 5 door
press 20 oil
@goal Visa bara maskinerna, en per rad, utan dubbletter :: only belt|press|robot
@goal Visa hur många minuter det blev totalt :: only 120
@goal Visa hur många minuter som pressen (`press`) stod still :: only 40
@goal Gör `new.txt`, där `press` heter `press-1` :: has /home/student/new.txt press-1 12 sensor
@solution
awk '{ print $1 }' stops.txt | sort -u
awk '{ s += $2 } END { print s }' stops.txt
awk '$1 == "press" { s += $2 } END { print s }' stops.txt
sed 's/press/press-1/' stops.txt > new.txt
~~~
? Vad betyder $NF i awk?
- Första kolumnen
+ Sista kolumnen
- Antalet rader
= NF är antalet kolumner, så $NF är den sista.
? Vad är säkrast när du ändrar en inställningsfil med sed?
- sed -i direkt
+ Testa utan -i, och använd sedan -i.bak
- Öppna den i Word
= Kopian är din väg tillbaka.
? Vilket verktyg summerar en kolumn?
- grep
- sort
+ awk
= grep väljer rader, sort ordnar dem och awk kan räkna.
@old linux 3 scripts-that-warn
## bash-scripts | Skript att lita på | 30
Ett skript är en lista med kommandon i en fil. Första raden säger vilket program som kör det, och den andra skyddar dig:
```
#!/usr/bin/env bash
set -euo pipefail

backup() {
    local from=$1 to=$2
    [ -d "$from" ] || { echo "No folder: $from" >&2; return 1; }
    tar -czf "$to/$(basename "$from")-$(date +%F).tar.gz" "$from"
}

for folder in /etc /srv/app; do
    backup "$folder" /backup
done
```
- `-e` stannar vid första felet
- `-u` stannar när en variabel inte finns
- `pipefail` märker fel mitt i en pipe
Sätt alltid citattecken runt variabler. Annars blir en fil som heter `my report.txt` två ord. Verktyget `shellcheck` hittar det här och många andra fällor.
~~~sh Skriv kommandon med en loop. Varje `.log`-fil ska få en kopia med ändelsen `.bak`, och antalet rader i alla filer tillsammans ska sparas i `total.txt`.
@file /home/student/logs/a.log
1
2
@file /home/student/logs/b.log
1
2
3
@file /home/student/logs/c.log
1
@file /home/student/logs/readme.txt
do not copy
@cwd /home/student/logs
@goal `a.log.bak`, `b.log.bak` och `c.log.bak` finns :: exists /home/student/logs/c.log.bak
@goal Loopen användes :: ran for .*do
@goal `readme.txt` har ingen kopia, och summan 6 står i `total.txt` :: is /home/student/logs/total.txt 6
@solution
for f in *.log; do cp "$f" "$f.bak"; done
cat *.log | wc -l > total.txt
~~~
? Skriptet har rm -rf "$DIR/"* och DIR är tom. Vad gör set -u?
+ Stoppar skriptet, eftersom DIR aldrig har fått något värde
- Inget
- Raderar snabbare
= Utan det blir raden rm -rf /*. Det har hänt på riktigt, på stora företag.
? Varför citattecken runt "$f"?
- De ser bra ut
+ Så att namn med mellanslag förblir ett ord
- De gör det snabbare
= Utan dem går loopen sönder på den första filen med mellanslag i namnet.
? Ett skript fungerar för hand men inte i cron. Vad misstänker du först?
- Att cron är trasigt
+ Att PATH och arbetsmappen är annorlunda
- Att klockan går fel
= Skriv fullständiga sökvägar, och skicka både utdata och fel till en logg.
#! project-log-report | Projekt: nattrapporten | 180
Skriv ett skript som läser loggen från en webbserver och skickar en sammanfattning varje morgon. Du får använda allt från den här nivån.
~~~sh Börja med kärnan. Loggen har adress, sida och statuskod.
@file /home/student/access.log
10.0.0.5 /home 200
10.0.0.9 /login 401
10.0.0.9 /login 401
10.0.0.7 /report 500
10.0.0.9 /login 401
10.0.0.5 /report 500
10.0.0.8 /home 200
@goal Visa antalet anrop per statuskod, till exempel med `cut`, `sort` och `uniq -c` :: out 3 401
@goal Visa adressen med flest 401 :: out 3 10.0.0.9
@goal Skriv `errors: 2` i `report.txt`, där 2 är antalet 500, uträknat av ett kommando :: is /home/student/report.txt errors: 2
@solution
cut -d' ' -f3 access.log | sort | uniq -c
grep ' 401' access.log | cut -d' ' -f1 | sort | uniq -c | sort -rn | head -1
echo "errors: $(grep -c ' 500' access.log)" > report.txt
~~~
~~~do Gör klart det på din egen maskin
- Skriptet tar loggens namn som argument, och förklarar sig om det saknas
- Det använder `set -euo pipefail` och klarar `shellcheck` utan anmärkningar
- Det fungerar med en tom logg och med namn som innehåller mellanslag
- Det körs varje natt med cron eller en systemd-timer, och sparar 30 dagars rapporter
- Det returnerar en annan kod än 0 när något är fel, så att övervakningen kan märka det
- En kollega kan förstå det utan att fråga dig
~~~
=== Tjänster, webbservrar, lagring, SSH och uppdateringar. Du kör servrar som andra är beroende av.
@old linux 2 services
## nginx | Kör en webbserver med Nginx | 30
**Nginx** levererar webbsidor, och är ofta grindvakt framför andra program. Det kallas **reverse proxy** (omvänd proxy): besökaren pratar med Nginx, och Nginx pratar med applikationen på en inre port.
```
server {
    listen 443 ssl;
    server_name app.example.com;
    ssl_certificate     /etc/letsencrypt/live/app.example.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/app.example.com/privkey.pem;

    location / {
        proxy_pass http://127.0.0.1:3000;
        proxy_set_header Host $host;
        proxy_set_header X-Forwarded-For $remote_addr;
    }
}
```
Testa alltid innan du laddar de nya inställningarna: `sudo nginx -t && sudo systemctl reload nginx`. `reload` byter inställningar utan att slänga ut besökarna, vilket `restart` gör.
Läs siffrorna. **502** betyder att Nginx inte når applikationen. **504** betyder att den inte svarar i tid. **403** är ofta filrättigheter.
~~~sh Besökarna får 502 Bad Gateway. Hitta orsaken och åtgärda den.
@file /etc/nginx/sites-enabled/app 644 root
server {
    listen 80;
    server_name app.example.com;
    location / {
        proxy_pass http://127.0.0.1:3001;
    }
}
@file /var/log/nginx/error.log 644 root
connect() failed (111: Connection refused) while connecting to upstream, upstream: "http://127.0.0.1:3001/"
@cmd ss -tlnp
LISTEN 0.0.0.0:80      users:(("nginx",pid=955))
LISTEN 127.0.0.1:3000  users:(("node",pid=1204))
@cmd curl (?:-\w+ )?(?:http://)?localhost/?
HTTP/1.1 502 Bad Gateway
@rootcmd nginx -t
nginx: configuration file /etc/nginx/nginx.conf test is successful
@rootcmd systemctl reload nginx
@cmd curl (?:-\w+ )?(?:http://)?localhost/? | after systemctl reload nginx
HTTP/1.1 200 OK
@goal Läs felloggen i `/var/log/nginx/error.log` :: out Connection refused
@goal Se vilka portar som verkligen används: `ss -tlnp` :: out 127.0.0.1:3000
@goal Rätta porten i `/etc/nginx/sites-enabled/app` med `sudo sed -i` :: has /etc/nginx/sites-enabled/app 127.0.0.1:3000;
@goal Testa inställningarna :: ran nginx -t
@goal Ladda dem och kontrollera med `curl -I localhost` :: out 200 OK
@solution
cat /var/log/nginx/error.log
ss -tlnp
sudo sed -i 's/3001/3000/' /etc/nginx/sites-enabled/app
sudo nginx -t
sudo systemctl reload nginx
curl -I localhost
~~~
? Varför nginx -t före reload?
+ Ett fel i inställningarna hittas innan det drabbar besökarna
- Det gör sidan snabbare
- Det skapar ett certifikat
= Ett enda glömt semikolon kan annars stoppa alla webbplatser på servern.
? Vad säger 502 dig?
- Besökaren har fel lösenord
+ Nginx är igång men når inte applikationen bakom
- Sidan finns inte
= Titta på applikationen: är den igång, och på vilken port?
? Certifikatet går ut var tredje månad. Hur hanterar du det?
- En anteckning i kalendern
+ Automatisk förnyelse, och ett larm när mindre än två veckor återstår
- Stänger av HTTPS
= Automatiken gör jobbet, och larmet berättar när automatiken har misslyckats.
@old linux 6 install-and-update
## storage | Diskar och lagring | 30
I Linux finns inga enhetsbokstäver. En disk **monteras** på en mapp. Ordningen är alltid densamma: hitta disken, gör en partition, skapa ett filsystem, montera det.
```
lsblk                              # vilka diskar finns det?
df -h                              # hur fulla är de?
du -sh /var/* | sort -h            # vad tar plats?
sudo mkfs.ext4 /dev/sdb1           # raderar allt på sdb1!
sudo mount /dev/sdb1 /data
```
För att disken ska komma tillbaka efter en omstart måste den stå i `/etc/fstab`. Använd **UUID**, eftersom namn som `sdb` kan byta plats. Testa med `sudo mount -a` **innan** du startar om. Ett fel i filen kan hindra datorn från att starta.
**LVM** lägger ett lager mellan disken och filsystemet, så att du kan utöka utan att stoppa. **RAID** skyddar mot en trasig disk men är ingen backup.
~~~sh Disken är full och databasen har stannat. Hitta vad som tar plats och frigör utrymmet utan att radera en fil som används.
@cmd df -h(?: /)?
Filesystem  Size  Used  Avail Use%  Mounted on
/dev/sda1    40G   40G     0  100%  /
@cmd du -sh /var(?:/log)?/?
32G   /var/log
@cmd du -sh /var/log/debug\.log /var/log/syslog
12M   /var/log/syslog
31G   /var/log/debug.log
@file /var/log/debug.log 644 root
debug debug debug
@file /var/log/syslog 644 root
Dec 28 03:12 app[1204]: writing debug log, still open
@cmd lsof /var/log/debug\.log
COMMAND  PID   USER  NAME
app      1204  app   /var/log/debug.log
@fail rm (?:-f )?/var/log/debug\.log
Tänk först: programmet har fortfarande filen öppen, så utrymmet frigörs inte. Töm den i stället.
@rootcmd truncate -s 0 /var/log/debug\.log
@cmd df -h(?: /)? | after truncate
Filesystem  Size  Used  Avail Use%  Mounted on
/dev/sda1    40G  9.0G   31G   23%  /
@goal Se hur full den är: `df -h` :: out 100%
@goal Hitta den stora filen med `du -sh /var/log/*` :: out 31G   /var/log/debug.log
@goal Se vem som har den öppen: `lsof /var/log/debug.log` :: out 1204
@goal Töm den: `sudo truncate -s 0 /var/log/debug.log` :: ran truncate -s 0 /var/log/debug.log
@goal Kontrollera att det finns plats :: out 23%
@solution
df -h
du -sh /var/log/*
lsof /var/log/debug.log
sudo truncate -s 0 /var/log/debug.log
df -h
~~~
> Utrymmet är tillbaka, men orsaken finns kvar. Stäng av debugloggningen och ordna `logrotate`, annars sitter du där igen nästa vecka.
? df säger att disken är full, men du hittar bara hälften. Varför?
- du har fel
+ Ett program har en raderad fil öppen, eller så är filerna dolda under en monterad mapp
- Disken är trasig
= Utrymmet frigörs först när programmet stänger filen. lsof +L1 visar sådana filer.
? Varför UUID i fstab?
- Det är kortare
+ Disken hittas även om sda och sdb byter plats
- Det gör disken snabbare
= Namnen delas ut i den ordning som diskarna upptäcks.
? En disk i ett speglat par (RAID 1) går sönder. Vad gäller?
+ Systemet går vidare, men du måste byta den snart
- All data är borta
- Inget behöver göras
= Tills den är bytt har du inget skydd. Övervaka tillståndet i RAID.
@old linux 7 ssh-with-keys
## troubleshoot-performance | Varför är servern långsam? | 30
Långsam är en känsla. Gör den till en siffra, och titta på de fyra resurserna i ordning: **processor, minne, disk och nätverk**. Fråga för var och en: hur mycket används, är det kö och finns det fel?
| Kommando | Titta på |
| `uptime` | Lasten jämfört med antalet kärnor (`nproc`) |
| `free -h` | Kolumnen `available`, inte `free` |
| `vmstat 1 5` | `si` och `so`: växlar den till disk? `wa`: väntar på disken |
| `iostat -x 1` | Hur upptagen disken är |
| `ss -s` | Antalet anslutningar |
Hög last med låg processoranvändning betyder ofta att processer väntar på disken. Mycket använt minne är inget fel i sig: Linux använder ledigt minne som cache och lämnar tillbaka det när det behövs.
~~~sh Webbapplikationen svarar på tio sekunder. Samla fakta och peka ut flaskhalsen.
@cmd uptime
09:14:02 up 41 days, load average: 14.20, 13.80, 9.10
@cmd nproc
4
@cmd free -h
       total  used  free  shared  buff/cache  available
Mem:    16Gi  5.1Gi 0.4Gi 0.1Gi   10Gi        10Gi
Swap:    2Gi  0B    2Gi
@cmd vmstat 1 5
procs  memory   swap    io         cpu
 r  b  free     si  so  bi    bo   us sy id wa
 1 13  412000    0   0  91000  120  6  3  8 83
@cmd iostat -x(?: 1)?
Device  r/s   rkB/s  await  %util
sda     1450  91000  96.4   99.8
@rootcmd iotop -o(?: -b)?(?: -n 1)?
PID   USER      DISK READ  COMMAND
2210  postgres  90 MB/s    postgres: app SELECT * FROM events
@goal Jämför lasten med antalet kärnor: `uptime` och `nproc` :: ran nproc
@goal Uteslut minnet: `free -h` :: out available
@goal Se vad processerna väntar på: `vmstat 1 5` :: out 83
@goal Hitta vem som läser disken: `sudo iotop -o` :: out SELECT * FROM events
@goal Skriv flaskhalsen i `cause.txt`, med ett av orden processor, memory, disk eller network :: is /home/student/cause.txt disk
@solution
uptime
nproc
free -h
vmstat 1 5
sudo iotop -o
echo disk > cause.txt
~~~
? free visar 0,4 GB ledigt av 16, men available är 10 GB. Är minnet slut?
- Ja, köp mer
+ Nej, det mesta är cache som kan lämnas tillbaka
- Starta om servern
= Titta på available. Det är vad programmen faktiskt kan få.
? Last 14 på en server med 4 kärnor och 8 procent idle, 83 procent wa. Vad gör du?
- Lägger till fler kärnor
+ Tar reda på vad som läser disken
- Installerar om
= wa är tid som går åt till att vänta på disken. Fler kärnor skulle bara vänta tillsammans.
? Frågan läser hela tabellen med händelser. Vad är den troliga boten?
- En större server
+ Ett index, eller en fråga som ber om mindre
- Att stoppa databasen
= Åtgärda orsaken först. Ny hårdvara döljer felet tills tabellen har fördubblats igen.
#! project-web-server | Projekt: en server på internet | 360
Sätt upp en server som besökare kan nå, och sköt den i två veckor. En liten hyrd virtuell server kostar mycket lite, och många leverantörer har en provperiod.
~~~do Bygg
- En ny server med den senaste långtidsversionen av Ubuntu
- Ett eget konto med SSH-nyckel. Stäng av inloggning med lösenord och som root
- En brandvägg som bara släpper in 22, 80 och 443
- Nginx med din egen sida, HTTPS och automatisk förnyelse
- En liten applikation bakom Nginx som körs som en tjänst och startar om av sig själv
- Automatiska säkerhetsuppdateringar
~~~
~~~do Kör och bevisa
- Backup varje natt till en annan plats, och en återställning som du har tagit tid på
- Övervakning utifrån som berättar när sidan ligger nere
- Starta om servern. Kommer allt tillbaka av sig själv?
- Ha sönder något med flit och hitta felet bara med hjälp av loggarna
- Skriv en körinstruktion som låter någon annan bygga upp den från ingenting på en timme
~~~
? Servern kommer inte tillbaka helt efter en omstart. Vad har du troligen glömt?
- Att köpa mer minne
+ systemctl enable på en tjänst, eller en rad i fstab
- Att byta lösenord
= start gäller nu, enable gäller efter nästa uppstart. Därför är omstarten en del av testet.
=== Säkerhet, automatisering och många servrar. Du bestämmer hur det ska göras.
@old linux 5 reach-the-plc
## hardening | Härda en server | 35
En ny server på internet utsätts för automatiska angrepp inom några minuter. Minska det som kan angripas, lager för lager.
1. **Färre dörrar.** `ss -tlnp` visar vad som lyssnar. Stäng av det som inte behövs.
2. **En brandvägg** som nekar allt utom det du har valt.
3. **SSH med nycklar.** `PasswordAuthentication no` och `PermitRootLogin no`.
4. **Uppdateringar** som kommer av sig själva för säkerheten.
5. **Lägsta möjliga behörighet.** Tjänster med egna konton, och begränsningar i systemd som `ProtectSystem=strict` och `NoNewPrivileges=true`.
6. **Spår.** Skicka loggarna till en annan maskin. En inkräktare raderar de lokala.
Stäng inte av SELinux eller AppArmor för att något inte fungerar. Läs loggen och ge rätt behörighet i stället.
Ändra SSH-inställningar med **två fönster öppna**. Behåll den gamla sessionen tills du har loggat in med en ny.
~~~sh Gå igenom servern. Stoppa det som inte behövs, stäng av lösenord i SSH och slå på brandväggen i rätt ordning.
@file /etc/ssh/sshd_config 644 root
Port 22
PermitRootLogin yes
PasswordAuthentication yes
@cmd ss -tlnp
LISTEN 0.0.0.0:22   sshd
LISTEN 0.0.0.0:80   nginx
LISTEN 0.0.0.0:23   telnetd
@rootcmd systemctl disable --now telnet(?:d|\.socket)?
@cmd ss -tlnp | after systemctl disable
LISTEN 0.0.0.0:22   sshd
LISTEN 0.0.0.0:80   nginx
@rootcmd sshd -t
@rootcmd systemctl (?:reload|restart) sshd?
@rootcmd ufw allow (?:22|22/tcp|ssh|OpenSSH)
Rules updated
@rootcmd ufw allow (?:80|80/tcp|http)
Rules updated
@fail ufw enable
Stopp! Ingen regel släpper in SSH än. Du skulle låsa ute dig själv.
@rootcmd ufw enable | after ufw allow (22|ssh|OpenSSH)
Firewall is active and enabled on system startup
@goal Se vad som lyssnar: `ss -tlnp` :: out telnetd
@goal Stäng av telnet: `sudo systemctl disable --now telnetd` :: ran systemctl disable --now telnet
@goal Sätt `PasswordAuthentication no` :: has /etc/ssh/sshd_config PasswordAuthentication no
@goal Sätt `PermitRootLogin no` :: has /etc/ssh/sshd_config PermitRootLogin no
@goal Testa inställningarna med `sudo sshd -t` :: ran sshd -t
@goal Släpp in SSH, och slå först därefter på brandväggen :: out Firewall is active
@solution
ss -tlnp
sudo systemctl disable --now telnetd
sudo sed -i 's/PasswordAuthentication yes/PasswordAuthentication no/' /etc/ssh/sshd_config
sudo sed -i 's/PermitRootLogin yes/PermitRootLogin no/' /etc/ssh/sshd_config
sudo sshd -t
sudo systemctl reload ssh
sudo ufw allow 22
sudo ufw allow 80
sudo ufw enable
~~~
? I vilken ordning slår du på en brandvägg över SSH?
- Slår på den, öppnar sedan SSH
+ Öppnar SSH, slår sedan på den
- Ordningen spelar ingen roll
= Annars låser du ute dig själv, och någon måste åka till maskinen.
? Varför skicka loggar till en annan maskin?
- För att spara plats
+ En inkräktare kan radera spåren på maskinen som de styr
- De är lättare att läsa där
= Loggen som inte går att nå från servern är den du kan lita på.
? Du ska ändra SSH-inställningarna på en fjärrserver. Hur undviker du att låsa ute dig själv?
- Arbetar snabbt
+ Behåller en session öppen och loggar in med en ny innan jag stänger den
- Startar om servern efteråt
= Om den nya inloggningen misslyckas har du fortfarande en väg in för att ångra ändringen.
? En applikation nekas av SELinux. Vad är rätt?
- Stänga av SELinux
+ Läsa loggen och ge exakt den behörighet som saknas
- Köra den som root
= Avstängt slutar det också skydda dig mot allt annat.
## ansible | Automatisera med Ansible | 35
En server går att sköta för hand. Med tjugo blir de olika varandra, och ingen vet varför en av dem beter sig konstigt. **Ansible** beskriver hur det ska vara och gör det så, över vanlig SSH.
```
- hosts: web
  become: true
  tasks:
    - name: Nginx is installed
      ansible.builtin.apt:
        name: nginx
        state: present
        update_cache: true
    - name: Our settings are in place
      ansible.builtin.template:
        src: app.conf.j2
        dest: /etc/nginx/conf.d/app.conf
      notify: Reload Nginx
    - name: The settings are valid
      ansible.builtin.command: nginx -t
      changed_when: false
  handlers:
    - name: Reload Nginx
      ansible.builtin.service: { name: nginx, state: reloaded }
```
Nyckelordet är **idempotent**: du kan köra det hundra gånger och resultatet blir detsamma. Första gången säger `changed`, nästa `ok`. Hanteraren (handler) körs bara när något har ändrats.
Steget med `nginx -t` stoppar körningen före omladdningen om inställningarna är fel. `changed_when: false` berättar för Ansible att ett test aldrig ändrar något.
~~~sh Kör din playbook i rätt ordning: kontrollera anslutningen, gör en torrkörning och kör sedan på en server före alla.
@file /home/student/inventory.ini
[web]
web1
web2
web3
@file /home/student/site.yml
- hosts: web
  become: true
  tasks:
    - name: Nginx is installed
      ansible.builtin.apt: { name: nginx, state: present }
@cmd ansible web -i inventory\.ini -m ping
web1 | SUCCESS => pong
web2 | SUCCESS => pong
web3 | SUCCESS => pong
@cmd ansible-playbook -i inventory\.ini site\.yml --check(?: --diff)?
web1: ok=2 changed=1   (torrkörning, inget ändrades)
web2: ok=2 changed=1
web3: ok=2 changed=1
@fail ansible-playbook -i inventory\.ini site\.yml(?: --limit \S+)?
Gör en torrkörning först, med --check.
@cmd ansible-playbook -i inventory\.ini site\.yml --limit web1 | after --check
web1: ok=2 changed=1 failed=0
@fail ansible-playbook -i inventory\.ini site\.yml
Prova en server först, med --limit web1.
@cmd ansible-playbook -i inventory\.ini site\.yml | after --limit web1
web1: ok=2 changed=0 failed=0
web2: ok=2 changed=1 failed=0
web3: ok=2 changed=1 failed=0
@goal Kontrollera anslutningen: `ansible web -i inventory.ini -m ping` :: out web3 | SUCCESS
@goal Gör en torrkörning med `--check` :: ran ansible-playbook .*--check
@goal Kör på en server med `--limit web1` :: ran --limit web1
@goal Kör på alla, och se att web1 inte ändras igen :: out web1: ok=2 changed=0
@solution
ansible web -i inventory.ini -m ping
ansible-playbook -i inventory.ini site.yml --check
ansible-playbook -i inventory.ini site.yml --limit web1
ansible-playbook -i inventory.ini site.yml
~~~
? Vad betyder idempotent?
- Att det är snabbt
+ Att en ny körning ger samma resultat utan nya ändringar
- Att det bara körs en gång
= Det är det som gör att den kan köras när som helst utan risk.
? En uppgift säger changed vid varje körning. Vad gör du?
- Inget
+ Tar reda på varför, för den beskriver inte ett tillstånd
- Tar bort servern
= Det är ofta ett shell-kommando. Använd en riktig modul, eller creates och changed_when.
? Någon ändrar en inställning för hand på web2. Vad händer vid nästa körning?
+ Ansible ändrar tillbaka till det som koden säger
- Ansible stannar
- Ändringen sparas i koden
= Det är själva poängen. Ändringar görs i koden, med granskning, och inte på servern.
## incident-on-linux | När servern beter sig konstigt | 35
En server skickar trafik till en okänd adress på natten. Nu måste du undersöka utan att förstöra spåren.
1. **Stäng inte av den.** Minnet, anslutningarna och programmen som körs försvinner. Isolera den från nätverket i stället, om du får.
2. **Skriv ner** tiden och varje kommando. Spara utdata på en annan maskin.
3. **Samla det mest kortlivade först:** anslutningar (`ss -tnp`), processer (`ps auxf`), inloggade (`w`, `last`).
4. **Se hur det håller sig kvar.** Cron, systemd-timrar, nya konton och nya nycklar i `authorized_keys`.
5. **Bygg om** från en ren avbild och en backup från tiden före intrånget. En städad server går aldrig att lita på helt.
Koppla in den säkerhetsansvariga tidigt. Det kan vara en sak för polisen, och det kan finnas en skyldighet att rapportera inom en viss tid.
~~~sh Undersök servern. Samla fakta och svara: vilket program, hur startar det och vilket konto användes?
@cmd ss -tnp
ESTAB 10.0.0.12:44122  198.51.100.77:4444  users:(("kworkerd",pid=6120))
ESTAB 10.0.0.12:22     10.0.0.40:51200     users:(("sshd",pid=7001))
@cmd ps -fp 6120
UID   PID   CMD
www   6120  /tmp/.cache/kworkerd
@cmd last
kim   pts/0  10.0.0.40       Mon 08:55  still logged in
test  pts/1  198.51.100.77   Sun 02:14 - 02:31
@file /etc/cron.d/system-update 644 root
*/5 * * * * www /tmp/.cache/kworkerd
@file /etc/cron.d/backup 644 root
0 2 * * * root /usr/local/bin/backup.sh
@file /home/student/notes.txt
@goal Se anslutningarna: `ss -tnp` :: out 198.51.100.77:4444
@goal Se vad process 6120 är: `ps -fp 6120` :: out /tmp/.cache/kworkerd
@goal Hitta hur den startar, bland filerna i `/etc/cron.d` :: out */5 * * * * www
@goal Se vem som har varit inloggad: `last` :: out Sun 02:14
@goal Skriv det misstänkta kontot i `account.txt` :: is /home/student/account.txt test
@solution
ss -tnp
ps -fp 6120
grep -r kworkerd /etc/cron.d
last
echo test > account.txt
~~~
? Varför inte starta om direkt?
+ Spår i minnet och öppna anslutningar försvinner
- Det tar för lång tid
- Det är förbjudet
= Isolera, samla in och bestäm sedan.
? Du har tagit bort programmet och raden i cron. Är servern ren?
- Ja
+ Det går inte att veta. Bygg om den från en ren källa
- Ja, om antivirusprogrammet säger det
= Det kan finnas fler bakdörrar än den du hittade.
? Vilken var troligen vägen in här?
- Webbservern
+ Ett gammalt testkonto som kunde logga in från internet
- Backupen
= Konton som heter test, demo eller old är en klassiker. Ta bort dem, och kräv nycklar.
#! project-fleet | Slutprojekt: en serverpark som kod | 900
Tre servrar eller fler, byggda enbart från kod. Du ska kunna radera alla och ha allt tillbaka inom en timme.
~~~do Krav
- Tre maskiner: en lastbalanserare och två webbservrar. En databas är en bonus
- Allt är beskrivet i Ansible eller ett liknande verktyg, i Git, utan lösenord i koden
- Härdade enligt lektionen, kontrollerade med ett granskningsverktyg som Lynis
- Loggar och mätvärden samlas på ett ställe, med en vy och högst fem larm
- Uppdatera en server i taget utan att besökarna märker det
- Backup med ett automatiskt återställningstest varje vecka
~~~
~~~do Provet
- Radera en webbserver under drift. Vad märker besökarna?
- Radera allt och bygg om. Skriv upp tiden
- Låt en kollega orsaka ett fel, och hitta det inom 30 minuter
- Skriv ett beslutsdokument: varför de här verktygen, och vad valde du att inte göra?
- Presentera miljön för någon som skulle behöva ta över i morgon
~~~
? Hur vet du att miljön verkligen är beskriven som kod?
- Koden ser komplett ut
+ Du har raderat den och byggt upp den igen enbart från koden
- Alla säger det
= Allt som gjordes för hand avslöjas när det saknas.
