title: Moln
short: Lär dig Git, webbtjänster, Docker, infrastruktur som kod, Kubernetes och drift. Från vad molnet är till tjänster som håller sig uppe.
intro: Molnet är andras datorer, hyrda per minut. Du lär dig att använda det klokt: bygg en gång, kör var som helst, se vad som händer och vet vad det kostar.
need: Bara webbläsaren till att börja med. Lite Linux och Python är bra att kunna från nivån Grund.
outcomes: förklara vad som hör hemma i molnet och inte; ha kod i Git och arbeta tillsammans med andra; packa program i containrar och bygga miljöer med kod; automatisera vägen från kod till drift; konstruera för fel, säkerhet och rimliga kostnader; driva en tjänst med mätbara mål
=== Vad molnet är, hur program pratar på webben och hur du sparar ditt arbete i Git.
## what-is-the-cloud | Vad är molnet? | 15
När du sparar en bild och ser den på en annan enhet har den varit i **molnet**: en dator i ett datacenter som du når över internet.
Företag hyr samma sak, men väljer hur mycket de vill sköta själva. Jämför med pizza:
| Modell | Pizza | Du sköter | Exempel |
| Egen server | Du bakar hemma | Allt | En maskin i källaren |
| IaaS | Du köper degen | System, program, data | En virtuell server |
| PaaS | Du beställer hem | Ditt program och din data | En plats där din kod körs |
| SaaS | Du äter på restaurang | Dina inställningar och din data | E-post i webbläsaren |
Lägg märke till vad som står på varje rad: **din data är alltid ditt ansvar**.
Molnets styrka är att du kan ha tusen datorer i en timme, och inga den nästa. Svagheten är att du betalar så länge det är igång, vare sig du använder det eller inte.
~~~sort Du | Leverantören
Vem som får öppna företagets filer = Du
En trasig disk i datacentret = Leverantören
Uppdatera systemet i en hyrd virtuell server = Du
Kylning och el = Leverantören
Starka lösenord och tvåstegsverifiering = Du
~~~
? Vad är SaaS?
- En hyrd tom server
+ Ett färdigt program som du använder över internet
- Ett programspråk
= Du sköter bara dina inställningar, dina konton och din data.
? Vem ansvarar för vem som kan läsa dina filer i molnet?
- Alltid leverantören
+ Du
- Ingen
= Många läckor kommer från en lagringsyta som kunden lämnade öppen, inte från ett intrång hos leverantören.
? När passar molnet bäst?
+ När behovet går upp och ner
- När behovet är exakt detsamma dygnet runt i tio år
- När det inte finns internet
= Ett jämnt behov kan bli billigare med en egen maskin. Räkna i stället för att gissa.
@old moln 0 what-belongs-in-the-cloud
## git-basics | Spara ditt arbete med Git | 30
**Git** minns varje version av dina filer, vem som ändrade vad och varför. Du kan alltid gå tillbaka. Det är det mest använda verktyget bland alla som arbetar med kod.
Tre platser är bra att känna till: **arbetsmappen** där du ändrar saker, **staging** där du väljer vad som ska sparas, och **historiken**.
```
git init                    # börja
git status                  # vad har ändrats?
git add index.html          # välj
git commit -m "Add a start page"
git log --oneline           # historiken
```
Gör små commits som gör en sak. Skriv meddelandet som en uppmaning som förklarar ändringen: "Rätta priset när korgen är tom".
En **branch** (gren) är ett sidospår där du kan prova saker utan att störa de andra.
~~~sh Spara din första version. Skapa en fil, lägg till den och gör en commit. Gör sedan en branch.
@cmd git init
Initialized empty Git repository in /home/student/.git/
@fail git (?:status|add .*|commit .*|log.*|switch .*|branch.*|checkout .*)
fatal: not a git repository. Börja med git init
@cmd git status | after git init
On branch main
Nya eller ändrade filer väntar. Välj dem med git add.
@cmd git add \S+ | after git init
@fail git commit -m .+ | after git init
nothing added to commit. Använd git add först.
@cmd git commit -m .+ | after git add
[main (root-commit) 4f2a91c] saved
 1 file changed, 1 insertion(+)
@cmd git status | after git commit
On branch main
nothing to commit, working tree clean
@cmd git log(?: --oneline)? | after git commit
4f2a91c (HEAD -> main) your first commit
@cmd git (?:switch -c|checkout -b) \S+ | after git commit
Switched to a new branch
@goal Börja med `git init` :: ran git init
@goal Skapa `readme.txt` med lite text :: has /home/student/readme.txt 
@goal Välj filen med `git add readme.txt` :: ran git add
@goal Spara med `git commit -m "..."` :: ran git commit -m
@goal Se att allt är sparat: `git status` :: out working tree clean
@goal Gör en branch: `git switch -c test` :: ran git (switch -c|checkout -b)
@solution
git init
echo "My project" > readme.txt
git add readme.txt
git commit -m "Add a readme"
git status
git switch -c test
~~~
? Vad gör git add?
- Sparar versionen för alltid
+ Väljer vad som ska vara med i nästa commit
- Skickar filen till GitHub
= Själva sparandet görs med git commit, och git push skickar det vidare.
? Vilket meddelande hjälper mest om ett år?
- uppdatering
- asdf
+ Avrunda priser till hela kronor på kvittot
= Läsaren vill veta vad som ändrades och varför, utan att behöva läsa koden.
? Du råkade göra en commit med ett lösenord. Räcker det att ta bort det i nästa commit?
- Ja
+ Nej, det finns kvar i historiken. Byt lösenordet direkt
= Betrakta allt som har varit i Git som offentligt, och byt hemligheten allra först.
## web-and-http | Så pratar webbtjänster | 25
Nästan allt i molnet pratar **HTTP**: en fråga och ett svar. Frågan har en metod, en adress och ibland ett innehåll. Svaret har en siffra, huvuden (headers) och ett innehåll.
```
POST /v1/readings HTTP/1.1
Host: api.example.com
Content-Type: application/json

{"sensor": "T1", "value": 21.5}
```
Första siffran i svaret säger allt: **2** gick bra, **3** titta någon annanstans, **4** du gjorde fel, **5** servern gjorde fel.
**JSON** är det vanliga formatet: namn och värden inom klammerparenteser, listor inom hakparenteser.
En bra tjänst är byggd kring **saker**, inte kring kommandon. Skriv `GET /sensors/T1/readings` och inte `/getReadingsForSensor?id=T1`. Metoden säger redan vad som ska göras.
~~~sh Prata med en liten tjänst med `curl`. Läs, skapa och läs igen.
@cmd curl (?:-\w+ )?(?:http://)?localhost:8000/sensors
["T1", "T2"]
@cmd curl (?:-\w+ )?(?:http://)?localhost:8000/sensors/T1
{"id": "T1", "place": "Kitchen", "value": 21.5}
@cmd curl (?:-\w+ )?(?:http://)?localhost:8000/sensors/T9
HTTP 404 {"error": "no such sensor"}
@cmd curl -X POST .*localhost:8000/sensors.*
HTTP 400 {"error": "send JSON like {\"id\": \"T3\"} with -d"}
@cmd curl (?=.*-X POST)(?=.*localhost:8000/sensors)(?=.*-d .*T3).*
HTTP 201 {"id": "T3"}
@cmd curl (?:-\w+ )?(?:http://)?localhost:8000/sensors | after curl .*T3
["T1", "T2", "T3"]
@goal Hämta listan: `curl localhost:8000/sensors` :: out ["T1", "T2"]
@goal Hämta en av dem: `curl localhost:8000/sensors/T1` :: out Kitchen
@goal Se vad en som saknas svarar: T9 :: out 404
@goal Skapa T3: `curl -X POST localhost:8000/sensors -d '{"id": "T3"}'` :: out 201
@goal Hämta listan igen och se T3 :: out ["T1", "T2", "T3"]
@solution
curl localhost:8000/sensors
curl localhost:8000/sensors/T1
curl localhost:8000/sensors/T9
curl -X POST localhost:8000/sensors -d '{"id": "T3"}'
curl localhost:8000/sensors
~~~
? Svaret är 503. Vems fel är det?
- Ditt
+ Serverns
- Webbläsarens
= Allt som börjar med 5 handlar om servern. Försök igen om en stund.
? Vilken adress är bäst utformad?
+ DELETE /sensors/T1
- GET /deleteSensor?id=T1
- POST /sensors/T1/delete/now
= Adressen namnger saken och metoden säger vad som ska göras. En GET får aldrig ändra något, för webbläsare och robotar anropar den fritt.
? Vad är JSON?
- Ett programspråk
+ Ett textformat för data med namn och värden
- En databas
= Både människor och program kan läsa det, och därför finns det överallt.
@old moln 1 send-a-reading
#! project-web-page | Projekt: lägg ut en sida på webben | 120
Du publicerar en sida på riktigt, med historiken i Git. Det kostar inget.
~~~do Gör så här
- Skapa ett konto hos en tjänst för Git, med tvåstegsverifiering
- Gör ett repo med en enkel sida, `index.html`, om något du kan
- Gör minst fem commits med meddelanden som förklarar
- Publicera den med en gratis tjänst för statiska sidor
- Gör en ändring i en branch, och slå ihop den genom en pull request, även om du är ensam
- Be en kompis hitta något att förbättra och skriva det som ett ärende (issue). Åtgärda det
- Kontrollera sidan i en telefon
~~~
? Varför använda en pull request när du arbetar ensam?
- Det är obligatoriskt
+ Du ser hela ändringen på en gång och upptäcker misstag innan de publiceras
- Det ger mer lagring
= Läs din egen ändring som om någon annan hade skrivit den.
? Vilken del av molnet använder du för en statisk sida?
- En virtuell server som du uppdaterar själv
+ En tjänst som levererar filer, utan server att sköta
- Din egen dator
= Välj det enklaste som gör jobbet. Mindre att sköta betyder mindre som kan gå sönder.
=== Containrar, hemligheter, data och kostnader. Du kör egna små tjänster.
@old moln 2 pack-in-docker
@old moln 5 container-that-will-not-start
@old moln 6 secrets-outside-the-code
## storage-and-databases | Välj rätt lagring | 30
Det viktigaste valet i ett system är var datan bor, för det är det svåraste att ändra.
| Sort | Passar | Inte för |
| Objektlagring | Filer, bilder, backuper | Sökning inuti innehållet |
| Relationsdatabas (SQL) | Order, kunder, pengar: saker som hör ihop | Enorma mängder mätvärden |
| Nyckel-värde | Sessioner, varukorgar, extremt snabba uppslag | Frågor du inte planerade för |
| Tidsserie | Givarvärden över tid | Kunder och fakturor |
| Cache | Svar som efterfrågas ofta | Den enda kopian av något |
Börja med en relationsdatabas om du är osäker. Den räcker längre än de flesta tror.
En **cache** är snabb men skapar en ny fråga: när är kopian för gammal? Ge varje post en livslängd.
Låt leverantören driva databasen om du kan. Backup, uppdateringar och en reservkopia i en annan byggnad är värda mer än prisskillnaden.
~~~py Skriv en cache med livslängd. `get(key, now)` ska returnera värdet om det är yngre än `ttl` sekunder. Annars anropar den `fetch(key)`, sparar svaret och returnerar det. Tiden skickas in så att det går att testa.
class Cache:
    def __init__(self, fetch, ttl):
        self.fetch, self.ttl = fetch, ttl

    def get(self, key, now):
        return self.fetch(key)

c = Cache(lambda k: print("  asks the database for", k) or k.upper(), 60)
for t in (0, 30, 59, 60, 61):
    print(t, c.get("price", t))
--- check
n = []
c = Cache(lambda k: n.append(k) or len(n), 60)
assert c.get("a", 0) == 1 and c.get("a", 59) == 1, 'Efter 59 sekunder ska det sparade värdet fortfarande användas.'
assert len(n) == 1, f'Databasen tillfrågades {len(n)} gånger i stället för en.'
assert c.get("a", 60) == 2, 'Efter 60 sekunder är värdet för gammalt och ska hämtas igen.'
assert c.get("a", 100) == 2, 'Tiden ska räknas från den senaste hämtningen.'
assert c.get("b", 100) == 3, 'Olika nycklar ska ha egna poster.'
z = []; c = Cache(lambda k: z.append(1), 60); c.get("x", 0); c.get("x", 1); assert len(z) == 1, 'None är också ett svar som kan sparas. Kontrollera om nyckeln finns, inte om värdet är sant.'
--- solution
class Cache:
    def __init__(self, fetch, ttl):
        self.fetch, self.ttl = fetch, ttl
        self.saved = {}

    def get(self, key, now):
        if key in self.saved:
            value, when = self.saved[key]
            if now - when < self.ttl:
                return value
        value = self.fetch(key)
        self.saved[key] = (value, now)
        return value

c = Cache(lambda k: print("  asks the database for", k) or k.upper(), 60)
for t in (0, 30, 59, 60, 61):
    print(t, c.get("price", t))
~~~
? Du ska lagra 40 000 produktbilder. Var?
- I databasen
+ I objektlagring, med adressen i databasen
- I en container
= Filer är billiga i objektlagring. Databasen förblir liten och snabb.
? Vad får aldrig finnas enbart i en cache?
+ Något som du inte kan återskapa
- Något som läses ofta
- Något litet
= En cache får tömmas när som helst. Det ingår i avtalet.
? Ett nytt projekt har kunder, order och fakturor. Vad väljer du?
+ En relationsdatabas
- En tidsseriedatabas
- Bara filer
= Saker som hör ihop, och som måste stämma samtidigt, är vad den är gjord för.
@old moln 4 when-the-network-goes-down
@old moln 7 what-does-it-cost
## compose | Flera containrar tillsammans | 30
En riktig tjänst är sällan en enda container. Webbprogrammet behöver en databas, och kanske en cache. **Docker Compose** beskriver dem i en fil och startar dem med ett kommando.
```
services:
  web:
    build: .
    ports: ["8080:8000"]
    environment:
      DATABASE_URL: postgres://app@db/app
    depends_on:
      db: { condition: service_healthy }
  db:
    image: postgres:17
    environment:
      POSTGRES_PASSWORD_FILE: /run/secrets/db_password
    secrets: [db_password]
    volumes: ["data:/var/lib/postgresql/data"]
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U postgres"]
      interval: 5s
secrets:
  db_password: { file: ./db_password.txt }
volumes:
  data:
```
Containrarna hittar varandra **på namn**: webbprogrammet ansluter till `db`, inte till en adress. Databasen har inga `ports`, så den går inte att nå utifrån.
**Volymen** är det som får datan att överleva när containern byts ut. En container utan volym glömmer allt.
~~~sh Webbprogrammet hittar inte databasen. Hitta felet i `compose.yaml` och rätta det.
@file /home/student/compose.yaml
services:
  web:
    build: .
    ports: ["8080:8000"]
    environment:
      DATABASE_HOST: localhost
  db:
    image: postgres:17
    volumes: ["data:/var/lib/postgresql/data"]
volumes:
  data:
@cmd docker compose up -d
Started web, db
@cmd docker compose ps
NAME  STATUS
web   Restarting (1)
db    Up
@cmd docker compose logs web
connection to "localhost" port 5432 failed: Connection refused
@cmd docker compose ps | after docker compose up -d
NAME  STATUS
web   Restarting (1)
db    Up
@cmd docker compose ps | after sed.*(localhost/db|HOST: db).*
NAME  STATUS
web   Up (healthy)
db    Up
@goal Se tillståndet: `docker compose ps` :: out Restarting
@goal Läs loggen: `docker compose logs web` :: out Connection refused
@goal Ändra värdnamnet från `localhost` till `db` med `sed -i` :: has /home/student/compose.yaml DATABASE_HOST: db
@goal Starta igen och kontrollera att webbprogrammet mår bra :: out Up (healthy)
@solution
docker compose ps
docker compose logs web
sed -i 's/HOST: localhost/HOST: db/' compose.yaml
docker compose up -d
docker compose ps
~~~
? Vad betyder localhost inuti en container?
- Din dator
+ Containern själv
- Databasen
= Varje container är sin egen lilla dator. Använd tjänstens namn för att nå en annan.
? Databascontainern raderas och skapas igen. När finns datan kvar?
- Alltid
+ När den ligger i en volym
- Aldrig
= Det som skrivs inuti själva containern försvinner med den.
? Varför har databasen inga ports i filen?
- Det glömdes bort
+ Bara webbprogrammet behöver nå den
- Databaser har inga portar
= Det som inte är öppet kan inte angripas utifrån.
#! project-small-service | Projekt: din egen tjänst | 300
Bygg en tjänst som andra kan använda: en länkförkortare, en gästbok eller en insamlare av givarvärden. Liten men komplett.
~~~do Krav
- Ett API med minst fyra adresser och korrekta statuskoder
- Data i en databas, i en volym
- Allt startar med `docker compose up` på en dator som aldrig har sett projektet
- Inga hemligheter i Git, och en exempelfil som visar vilka inställningar som behövs
- Containern körs inte som root, och avbilden är mindre än 200 MB
- En hälsokontroll, och loggar som säger vad som hände
- Tester som körs mot det riktiga API:et
- Backup av databasen med ett skript, och bevis på att en återställning fungerar
~~~
~~~do Sedan
- Kör den hos en molnleverantör i en vecka med ett budgetlarm
- Räkna ut vad den skulle kosta med hundra gånger så många användare
- Ta ner den helt, och kontrollera att inget som kostar pengar finns kvar
~~~
? Du är klar med testmiljön. Vilket är det vanligaste misstaget?
- Att ta ner den för tidigt
+ Att glömma diskar, adresser eller databaser som fortsätter att kosta pengar
- Att spara koden
= Gå igenom fakturan dagen efter. Miljöer som skapas med kod är också lätta att ta bort med kod.
=== Infrastruktur som kod, automatisk driftsättning, Kubernetes och nätverk. Som det fungerar i ett professionellt team.
@old moln 3 environment-as-code
## ci-cd | Från kod till drift automatiskt | 35
I ett team som fungerar bra går en ändring från idé till drift på några timmar, utan drama. Hemligheten är en **pipeline** som gör samma sak varje gång.
```
on:
  pull_request:
  push: { branches: [main] }
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: pip install -r requirements.txt
      - run: pytest
  deploy:
    needs: test
    if: github.ref == 'refs/heads/main'
    runs-on: ubuntu-latest
    environment: production
    steps:
      - run: ./deploy.sh
```
- **CI:** varje ändring byggs och testas direkt
- **CD:** det som godkänns levereras till en miljö, och kanske hela vägen
**Bygg en gång** och flytta samma paket genom test till drift. Om du bygger igen har du inte testat det du levererar.
Släpp gradvis. Med **blue-green** finns två miljöer, och du växlar mellan dem. Med **canary** får fem procent av besökarna den nya versionen först. Båda gör det möjligt att backa inom en minut.
Låt pipelinen logga in med en kortlivad identitet (OIDC) i stället för en sparad nyckel.
~~~py Avgör om ett canary-släpp ska fortsätta. `old` och `new` är `(requests, errors)`. Returnera `"wait"` om den nya versionen har haft färre än 500 anrop, `"back"` om dess andel fel är mer än dubbelt så hög som den gamlas **och** över 1 procent, och annars `"go"`.
def decide(old, new):
    return "go"

print(decide((95000, 190), (5000, 150)))
--- check
assert decide((95000, 190), (400, 300)) == "wait", 'Med 400 anrop är det för tidigt. Returnera wait.'
assert decide((95000, 190), (5000, 150)) == "back", '3 procent fel mot 0.2 är klart sämre. Returnera back.'
assert decide((95000, 190), (5000, 40)) == "go", '0.8 procent är fyra gånger så mycket men under 1 procent, så fortsätt.'
assert decide((1000, 50), (1000, 60)) == "go", '6 procent mot 5 är inte dubbelt så mycket.'
assert decide((1000, 0), (1000, 20)) == "back", '2 procent mot 0 ska backa.'
assert decide((0, 0), (1000, 5)) == "go", 'Den gamla versionen kan ha haft noll anrop. Undvik att dela med noll.'
--- solution
def decide(old, new):
    requests, errors = new
    if requests < 500:
        return "wait"
    before = old[1] / old[0] if old[0] else 0
    now = errors / requests
    if now > 2 * before and now > 0.01:
        return "back"
    return "go"

print(decide((95000, 190), (5000, 150)))
~~~
? Varför bygga bara en gång?
- Det är billigare
+ Så att det som testas är exakt det som levereras
- Servrarna kräver det
= Mellan två byggen kan ett beroende ha ändrats.
? Testerna tar 50 minuter. Vad händer i teamet?
- De blir försiktigare
+ De samlar på sig stora ändringar och slutar vänta på testerna
- Inget
= Sikta på under tio minuter: kör parallellt, och låt långsamma tester vänta till senare.
? Ett släpp misslyckas en fredagseftermiddag. Vad är första åtgärden?
- Att hitta buggen
+ Att gå tillbaka till föregående version
- Att gå hem
= Först fungerande användare, sedan felsökning i lugn och ro.
## kubernetes | Kubernetes | 40
Med containrar på många maskiner måste någon bestämma var de körs, starta nya när de kraschar och fördela trafiken. Det gör **Kubernetes**. Du beskriver det önskade tillståndet, och det arbetar hela tiden för att komma dit.
| Del | Jobb |
| Pod | En eller några containrar som lever tillsammans |
| Deployment | Håller rätt antal poddar och byter version steg för steg |
| Service | Ett fast namn och en fast adress framför poddar som kommer och går |
| Ingress eller Gateway | Släpper in trafik utifrån |
| ConfigMap, Secret | Inställningar och hemligheter |
Två **prober** blandas ofta ihop. `readiness` frågar: kan den ta emot trafik? Om inte får den ingen. `liveness` frågar: har den hängt sig? I så fall startas den om. Låt aldrig liveness vara beroende av databasen. Då startas alla poddar om när databasen är långsam, och det blir värre.
Sätt alltid `requests` och `limits` för minne. Annars kan en girig podd slå ut sina grannar.
Behöver du det? För tre tjänster är en enklare plattform nästan alltid bättre.
~~~sh Den nya versionen kommer inte upp. Hitta orsaken med `kubectl`, rätta den och följ utrullningen.
@cmd kubectl get pods
NAME        READY  STATUS            RESTARTS
web-7c9-a   1/1    Running           0
web-7c9-b   1/1    Running           0
web-5d2-x   0/1    ImagePullBackOff  0
@cmd kubectl describe pod web-5d2-x
Image:   registry.example.com/web:1.5
Events:
  Failed  Failed to pull image "registry.example.com/web:1.5": not found
@cmd kubectl logs web-5d2-x
container "web" is waiting to start: trying and failing to pull image
@cmd kubectl rollout history deployment/web
REVISION  IMAGE
1         web:1.4
2         web:1.5
@cmd kubectl set image deployment/web web=registry\.example\.com/web:1\.5\.0
deployment.apps/web image updated
@cmd kubectl rollout undo deployment/web
deployment.apps/web rolled back
@cmd kubectl rollout status deployment/web
Waiting for rollout to finish: 1 out of 3 new replicas have been updated...
@cmd kubectl rollout status deployment/web | after kubectl (set image|rollout undo)
deployment "web" successfully rolled out
@goal Se poddarna: `kubectl get pods` :: out ImagePullBackOff
@goal Hitta orsaken: `kubectl describe pod web-5d2-x` :: out not found
@goal Gå tillbaka till en version som fungerar: `kubectl rollout undo deployment/web` :: ran kubectl (rollout undo|set image)
@goal Kontrollera: `kubectl rollout status deployment/web` :: out successfully rolled out
@solution
kubectl get pods
kubectl describe pod web-5d2-x
kubectl rollout undo deployment/web
kubectl rollout status deployment/web
~~~
> Märkte besökarna något? Nej. De gamla poddarna fanns kvar tills de nya var klara. Därför är readiness-proben den viktigaste raden i filen.
? Liveness-proben frågar databasen. Databasen blir långsam. Vad händer?
- Inget
+ Alla poddar startas om samtidigt, och avbrottet växer
- Databasen blir snabbare
= Liveness ska bara kontrollera själva programmet. Låt readiness ta hand om resten.
? Vad gör en Service?
- Bygger avbilder
+ Ger ett fast namn framför poddar som byts ut
- Sparar data
= Poddar får nya adresser hela tiden. En Service leder alltid till dem som är redo.
? Ett företag har två små webbtjänster och en tekniker. Vad rekommenderar du?
- Ett eget Kubernetes-kluster
+ En enklare hanterad plattform för containrar
- Fem kluster
= Tiden för att driva ett kluster måste vara värd det. Börja enkelt och byt när du når en verklig gräns.
## cloud-network-and-identity | Nätverk och identiteter i molnet | 35
I molnet är **identiteten** den nya yttermuren. Den som har rätt nyckel släpps in, var de än är.
**Identitet**
- Människor loggar in genom företagets vanliga konto, med tvåstegsverifiering, och får högre behörighet bara under en begränsad tid.
- Program använder en **hanterad identitet** (managed identity), inte en nyckel i en fil.
- Börja utan behörigheter och lägg till dem som behövs. `*` i en policy är en fråga du inte har svarat på.
**Nätverk**
- Lägg databaser i ett **privat subnät** utan väg in från internet.
- Bara lastbalanseraren har en publik adress.
- Säkerhetsgrupper kan hänvisa till varandra: "databasen tar emot trafik från gruppen web", i stället för från en adress.
**Spår.** Slå på loggning av all administration från första dagen, och skicka den till ett separat konto där ingen kan radera.
~~~py Granska en policy. Returnera en sorterad lista med namnen på regler som är farliga: `Allow` med `*` som action, eller som resource tillsammans med en action som inte börjar med `Get`, `List` eller `Describe`, eller en regel som är öppen för alla (`principal` är `*`).
rules = [
    {"name": "read-logs", "effect": "Allow", "action": "GetLogs", "resource": "*"},
    {"name": "admin", "effect": "Allow", "action": "*", "resource": "bucket/a"},
    {"name": "delete-any", "effect": "Allow", "action": "DeleteObject", "resource": "*"},
    {"name": "public", "effect": "Allow", "action": "GetObject", "resource": "bucket/a", "principal": "*"},
    {"name": "block", "effect": "Deny", "action": "*", "resource": "*", "principal": "*"},
]

def dangerous(rules):
    return []

print(dangerous(rules))
--- check
r = dangerous(rules)
assert "block" not in r, 'En Deny-regel stänger. Den är inte farlig.'
assert "read-logs" not in r, 'Läsning med * som resource accepteras här.'
assert r == ["admin", "delete-any", "public"], f'Det ska vara admin, delete-any och public, men du fick {r}.'
--- solution
rules = [
    {"name": "read-logs", "effect": "Allow", "action": "GetLogs", "resource": "*"},
    {"name": "admin", "effect": "Allow", "action": "*", "resource": "bucket/a"},
    {"name": "delete-any", "effect": "Allow", "action": "DeleteObject", "resource": "*"},
    {"name": "public", "effect": "Allow", "action": "GetObject", "resource": "bucket/a", "principal": "*"},
    {"name": "block", "effect": "Deny", "action": "*", "resource": "*", "principal": "*"},
]

def dangerous(rules):
    found = []
    for r in rules:
        if r["effect"] != "Allow":
            continue
        reads = r["action"].startswith(("Get", "List", "Describe"))
        if r["action"] == "*" or r.get("principal") == "*" or (r["resource"] == "*" and not reads):
            found.append(r["name"])
    return sorted(found)

print(dangerous(rules))
~~~
? Ett program i molnet måste läsa från en lagringsyta. Vad är bäst?
- En nyckel i koden
- En nyckel i en fil på servern
+ En hanterad identitet med behörighet att läsa just den ytan
= Det finns ingen nyckel att stjäla, glömma eller byta.
? Var hör databasen hemma?
- Med en publik adress och ett starkt lösenord
+ I ett privat nät som bara applikationen når
- I samma container som webben
= Då räcker det inte med ett läckt lösenord för att komma in.
? Varför skicka administrationsloggen till ett annat konto?
+ En angripare som har tagit över det första kan inte sudda ut spåren
- Det är billigare
- Det går snabbare att läsa
= Den måste också vara omöjlig att ändra, så länge du behöver den.
## observability | Se vad som händer | 35
När en tjänst består av tjugo delar kan du inte logga in och se dig omkring. Den måste berätta hur den mår. Det finns tre sorters signaler:
- **Mätvärden** (metrics): tal över tid. Billiga. De säger **att** något är fel.
- **Spår** (traces): ett anrops väg genom alla tjänster. De säger **var**.
- **Loggar** (logs): händelser med detaljer. De säger **varför**.
Ge varje anrop en **identitet** som är med i alla loggar. Då kan du följa en kund genom hela systemet. **OpenTelemetry** är den öppna standarden för alla tre.
För tjänster räcker fyra siffror att börja med: trafik, fel, svarstid och hur fullt det är.
Titta aldrig på medelvärdet av svarstiden. Om 99 av 100 får svar på 50 ms och en väntar i tio sekunder är medelvärdet 150 ms och ser bra ut. Titta på **percentiler**: p95 är tiden som 95 procent är snabbare än.
~~~py Skriv `percentile(values, p)` med den enklaste metoden: sortera, och ta värdet på plats `ceil(p / 100 × n)`, räknat från 1. Jämför sedan medelvärdet och p99 i exemplet.
import math

def percentile(values, p):
    return sum(values) / len(values)

times = [50] * 98 + [4000, 9000]
print("mean", sum(times) / len(times))
print("p50 ", percentile(times, 50))
print("p99 ", percentile(times, 99))
--- check
t = [50] * 98 + [4000, 9000]
assert percentile(t, 50) == 50, 'Hälften av dem fick svar på 50 ms.'
assert percentile(t, 99) == 4000, f'p99 ska vara 4000 ms, men du fick {percentile(t, 99)}.'
assert percentile([3, 1, 2], 100) == 3 and percentile([3, 1, 2], 1) == 1, 'Sortera först. p100 är det största värdet.'
assert percentile([5], 95) == 5, 'Det ska fungera med ett enda värde.'
v = [9, 1]; percentile(v, 50); assert v == [9, 1], 'Funktionen får inte ändra listan. Använd sorted().'
--- solution
import math

def percentile(values, p):
    place = max(1, math.ceil(p / 100 * len(values)))
    return sorted(values)[place - 1]

times = [50] * 98 + [4000, 9000]
print("mean", sum(times) / len(times))
print("p50 ", percentile(times, 50))
print("p99 ", percentile(times, 99))
~~~
? En kund säger att det är långsamt, men medelvärdet är 120 ms. Vad tittar du på?
- Inget, kunden har fel
+ p95 och p99, och spåret för just den kundens anrop
- Databasens processor
= Medelvärdet döljer de få som drabbas, och de är ofta dina största kunder med mest data.
? Vad visar spår som mätvärden inte gör?
+ I vilken del av kedjan tiden försvann
- Hur många besökare det finns
- Vad servern kostar
= Ett anrop följs steg för steg, med en tid för varje steg.
? Vad får aldrig finnas i en logg?
- Tidsstämplar
+ Kortnummer, lösenord och onödiga personuppgifter
- Felkoder
= Loggar sprids till många system och människor. Rensa innan du skriver.
#! project-platform | Projekt: en plattform från kod | 600
Bygg en miljö där en ny version går från commit till drift av sig själv, och där hela miljön kan raderas och återskapas.
~~~do Bygg
- Nätverk, databas, applikation och behörigheter som kod, med separat state för test och drift
- En pipeline: testa, bygg en gång, sök efter kända hål, driftsätt i test, godkänn, driftsätt skarpt
- Kortlivad inloggning från pipelinen. Inga sparade nycklar
- Gradvis släpp, och en väg tillbaka som tar mindre än två minuter
- Mätvärden, spår och loggar i en vy, och ett larm när kunder drabbas
- Budgetlarm och taggar som visar vad varje del kostar
~~~
~~~do Bevisa det
- Radera testmiljön och återskapa den. Ta tid
- Släpp en version med ett fel med flit. Hur snabbt märks det, och hur snabbt är ni tillbaka?
- Låt en kollega släppa sin första ändring första dagen, bara med hjälp av din dokumentation
- Skriv ett beslutsdokument om ett val som du tvekade om
~~~
? Någon ändrade en säkerhetsgrupp för hand i konsolen. Vad händer vid nästa körning?
- Inget
+ Verktyget visar skillnaden och återställer det som koden säger
- Allt raderas
= Läs planen innan du godkänner den. Lägg in ändringen i koden om den var rätt.
=== Tillförlitlighet, arkitektur för händelser, återställning och ekonomi. För dig som ansvarar för helheten.
## reliability-goals | Mål för tillförlitlighet | 35
"Det måste alltid fungera" är inget mål utan en önskan. 100 procent är oändligt dyrt, och ingen märker skillnaden när deras eget mobilnät är sämre.
- **SLI:** det du mäter, till exempel andelen anrop som lyckas inom 300 ms
- **SLO:** ditt mål, till exempel 99,9 procent över 30 dagar
- **SLA:** det du har lovat kunden, med ett vite. Alltid lägre än SLO
Skillnaden upp till 100 är din **felbudget**. 99,9 procent över 30 dagar ger 43 minuter. Om det finns budget kvar får du ta risker och släppa nytt. Om den är slut arbetar du med stabilitet i stället. Diskussionen mellan "snabbare" och "säkrare" blir en siffra i stället för ett gräl.
I en kedja multipliceras värdena. Tre tjänster i rad med 99,9 procent var ger 99,7 tillsammans. Två **oberoende** kopior bredvid varandra med 99 procent ger 99,99.
~~~drill uptime
~~~
~~~py Skriv `burn(slo, total, errors, days, period=30)`. Den returnerar hur många dagar hela budgeten räcker i nuvarande takt, eller `None` när det inte finns några fel. `slo` är till exempel 0.999, och `total` och `errors` är från de senaste `days` dagarna. Trafiken antas vara jämn.
def burn(slo, total, errors, days, period=30):
    return period

print(burn(0.999, 1_000_000, 5_000, 1))
--- check
assert abs(burn(0.999, 1_000_000, 5_000, 1) - 6) < 1e-6, f'0.5 procent fel är fem gånger för snabbt, så 30 dagars budget räcker i 6 dagar. Du fick {burn(0.999, 1_000_000, 5_000, 1)}.'
assert abs(burn(0.99, 100_000, 1_000, 7) - 30) < 1e-6, 'Exakt på målet räcker budgeten hela perioden på 30 dagar.'
assert burn(0.999, 1000, 0, 1) is None, 'Utan fel tar budgeten aldrig slut. Returnera None.'
--- solution
def burn(slo, total, errors, days, period=30):
    if errors == 0:
        return None
    rate = (errors / total) / (1 - slo)
    return period / rate

print(burn(0.999, 1_000_000, 5_000, 1))
~~~
? Felbudgeten är slut den tionde i månaden. Vad gör ni?
- Höjer målet
+ Pausar riskabla släpp och arbetar med det som orsakade felen
- Inget
= Överenskommelsen måste göras i förväg, och ledningen måste stå bakom den.
? Två kopior på 99 procent var står i samma rack. Är summan 99,99?
- Ja
+ Nej, de är inte oberoende: samma ström och samma switch
- Det blir 98
= Gemensamma orsaker förstör beräkningen. Sprid dem över zoner.
? Vad ska en SLI mäta?
- Processorlasten
+ Något som användaren märker
- Antalet servrar
= Nöjda användare på en varm server är framgång. Tvärtom är ett misslyckande.
## event-driven | System som pratar genom händelser | 40
Om tjänst A anropar B, som anropar C, stannar allt när C stannar. I stället kan A lägga en **händelse** i en kö: "order 71 är skapad". De andra läser den när de kan.
Det du vinner: delarna kan fallera och uppdateras en i taget, och kön jämnar ut toppar. Det du betalar: det är inte klart på en gång, och det är svårare att följa.
Tre sanningar om köer:
- **Meddelanden kommer minst en gång.** Ibland två. Mottagaren måste vara **idempotent**: samma meddelande två gånger har samma effekt som en gång.
- **Ordningen är inte garanterad,** möjligen per nyckel.
- **Vissa meddelanden går aldrig att behandla.** Flytta dem till en **dead letter queue** efter några försök, med ett larm, så att de inte blockerar resten.
Spara inte i databasen och skicka till kön som två separata steg, för det ena kan misslyckas. Skriv händelsen i **samma transaktion**, i en *outbox*-tabell, och låt en annan process skicka den vidare.
~~~py Skriv en mottagare som tål verkligheten. `handle(messages, work, tries)` kör `work(m)` för varje meddelande `{"id", ...}`. Samma id får inte utföras två gånger. Om `work` ger ett fel försöker du igen, högst `tries` gånger totalt, och lägger sedan id:t i listan dead. Returnera `(done, dead)` som listor med id.
def handle(messages, work, tries=3):
    done, dead = [], []
    for m in messages:
        work(m)
        done.append(m["id"])
    return done, dead

print(handle([{"id": 1}, {"id": 2}, {"id": 1}], lambda m: print("order", m["id"])))
--- check
n = {}
def w(m):
    i = m["id"]; n[i] = n.get(i, 0) + 1
    if m.get("bad") or n[i] <= m.get("fails", 0): raise RuntimeError("x")
r = handle([{"id": 1}, {"id": 2}, {"id": 1}], w)
assert n[1] == 1, f'Meddelande 1 kom två gånger och utfördes {n[1]} gånger. Kom ihåg vad som har gjorts.'
assert r == ([1, 2], []), f'Du fick {r}.'
n.clear(); r = handle([{"id": 5, "fails": 2}, {"id": 6, "bad": True}, {"id": 7}], w)
assert r == ([5, 7], [6]), f'5 lyckas på tredje försöket, 6 lyckas aldrig, och 7 får inte stoppas av 6. Du fick {r}.'
assert n[6] == 3, f'Meddelande 6 ska provas 3 gånger, men provades {n[6]}.'
--- solution
def handle(messages, work, tries=3):
    done, dead = [], []
    for m in messages:
        if m["id"] in done or m["id"] in dead:
            continue
        for attempt in range(tries):
            try:
                work(m)
                done.append(m["id"])
                break
            except Exception:
                continue
        else:
            dead.append(m["id"])
    return done, dead

print(handle([{"id": 1}, {"id": 2}, {"id": 1}], lambda m: print("order", m["id"])))
~~~
? Kunden debiterades två gånger. Vad saknades?
- En snabbare kö
+ En idempotent mottagare, till exempel med en unik nyckel per betalning
- Fler servrar
= Anta att varje meddelande kan komma två gånger, för förr eller senare gör det det.
? När är ett vanligt anrop bättre än en händelse?
+ När användaren behöver svaret nu
- Aldrig
- När det är mycket trafik
= Att kontrollera ett lösenord kan inte vänta i en kö. Att skicka kvittot kan det.
? Vad är en dead letter queue till för?
- Att radera fel
+ Att lägga undan meddelanden som inte går att behandla, så att någon kan titta på dem
- Att spara pengar
= Det behövs ett larm. Annars blir den en tyst kyrkogård för kundernas order.
## resilience-and-recovery | Konstruera för fel | 40
I ett stort system är alltid något trasigt. Frågan är inte om, utan hur det märks.
- **Zon:** ett eget datacenter. Sprid allt viktigt över minst två.
- **Region:** en annan del av landet eller världen. Kostar mer, och data måste kopieras.
| Strategi | Tillbaka inom | Kostnad |
| Backup i en annan region | Timmar till dagar | Låg |
| Pilotlåga: databasen kopieras, resten är avstängt | Tiotals minuter | Medel |
| Varm reserv i liten skala | Minuter | Hög |
| Aktiv i flera regioner | Sekunder | Högst, och svårast |
I koden behöver du fyra skydd: en **tidsgräns** på varje anrop, **nya försök** med växande och slumpvis väntan, en **kretsbrytare** (circuit breaker) som slutar anropa det som ligger nere, och **nedtrappning**: visa butiken utan rekommendationer hellre än inte alls.
Testa det på riktigt. Stäng av en zon mitt på dagen, när alla är informerade. Planer som aldrig har provats fungerar inte.
~~~py Bygg en kretsbrytare. Efter `limit` fel i rad öppnar den, och ger då `RuntimeError` direkt utan att anropa. När `rest` sekunder har gått släpper den igenom **ett** anrop. Om det lyckas stänger den, annars öppnar den igen med en ny väntan.
class Breaker:
    def __init__(self, limit, rest):
        self.limit, self.rest = limit, rest

    def call(self, function, now):
        return function()

b = Breaker(2, 30)
print(b.call(lambda: "ok", 0))
--- check
c = []
def bad(): c.append(1); raise OSError("down")
def tr(b, f, t):
    try: return b.call(f, t)
    except OSError: return "err"
    except RuntimeError: return "open"
b = Breaker(2, 30)
assert [tr(b, bad, 0), tr(b, bad, 1)] == ["err", "err"], 'De två första felen ska komma igenom som de är.'
assert tr(b, bad, 2) == "open" and len(c) == 2, 'Efter två fel i rad ska brytaren vara öppen och inte anropa alls.'
assert tr(b, bad, 31) == "err" and len(c) == 3, 'Efter 30 sekunder från öppningen (vid tiden 1) ska ett försök släppas igenom.'
assert tr(b, bad, 40) == "open", 'Försöket misslyckades, så den ska vara öppen igen, i 30 nya sekunder.'
assert tr(b, lambda: "ok", 62) == "ok" and tr(b, lambda: "ok", 63) == "ok", 'Ett lyckat försök ska stänga brytaren.'
assert tr(b, bad, 64) == "err" and tr(b, lambda: "ok", 65) == "ok" and tr(b, bad, 66) == "err" and tr(b, lambda: "ok", 67) == "ok", 'Ett lyckat anrop ska nollställa räknaren. Bara fel i rad räknas.'
--- solution
class Breaker:
    def __init__(self, limit, rest):
        self.limit, self.rest = limit, rest
        self.errors, self.opened = 0, None

    def call(self, function, now):
        if self.opened is not None and now - self.opened < self.rest:
            raise RuntimeError("open")
        try:
            result = function()
        except Exception:
            self.errors += 1
            if self.errors >= self.limit:
                self.opened = now
            raise
        self.errors, self.opened = 0, None
        return result

b = Breaker(2, 30)
print(b.call(lambda: "ok", 0))
~~~
? Varför lägga till slump i väntan mellan nya försök?
- Det ser naturligare ut
+ Annars kommer alla klienter tillbaka i samma ögonblick och slår ut tjänsten igen
- För att förvirra angripare
= Tusen samtidiga försök är en våg. Utspridda är de vanlig trafik.
? Rekommendationstjänsten ligger nere. Vad ska butiken göra?
- Visa en felsida
+ Visa sidan utan rekommendationer
- Stänga
= Bestäm i förväg vad som är nödvändigt och vad som är trevligt att ha.
? Hur vet du att återställningsplanen fungerar?
- Den har godkänts
+ Du har nyligen återställt med den, och tagit tid
- Leverantören garanterar det
= Allt annat är en förhoppning.
## architecture-and-cost | Arkitektur, kostnad och val | 35
En bra arkitekt är inte den som kan flest tjänster, utan den som kan förklara varför något **inte** valdes.
Arbeta i den här ordningen:
1. **Vad är viktigast?** Rangordna tillgänglighet, snabbhet, kostnad, säkerhet och tid till marknaden. Du kan inte ha alla överst.
2. **Vilka beslut är svåra att ångra?** Datamodell, region, leverantör och identiteter. Lägg tiden där. Resten går att ändra.
3. **Skriv ner det.** En sida per beslut: läge, alternativ, val och konsekvenser.
**Kostnaden** är en egenskap hos konstruktionen. Räkna ut **kostnaden per order** eller per användare, inte bara totalen. Då ser du om tillväxten är bra eller dålig. De vanliga besparingarna: stäng av testmiljöer på natten, välj rätt storlek, flytta gammal data till billigare lagring och bind dig bara för den grundlast som du vet finns kvar.
**Dataskydd.** Vet vilka personuppgifter du har, var de finns och varför. Valet av region är en fråga om lag lika mycket som om teknik. Fråga en jurist när du är osäker.
~~~py Hitta det billigaste sättet att täcka behovet. Lasten per timme anges i antal servrar. En bunden server kostar `fixed` per timme vare sig den används eller inte, och en extra kostar `ondemand` när den används. Returnera antalet bundna servrar som ger lägst kostnad, och kostnaden. Välj det minsta antalet när det är lika.
def best(load, fixed, ondemand):
    return 0, 0

load = [2] * 14 + [6] * 8 + [10] * 2
print(best(load, 6, 10))
--- check
def c(n, l, f, o): return sum(n * f + max(0, x - n) * o for x in l)
for l, f, o in (([2] * 14 + [6] * 8 + [10] * 2, 6, 10), ([1, 5, 5, 5], 6, 10), ([0, 0, 9], 6, 10), ([4] * 24, 6, 10)):
    w = min((c(n, l, f, o), n) for n in range(max(l) + 1)); g = best(l, f, o)
    assert tuple(g) == (w[1], w[0]), f'För lasten {l[:4]}… är det bästa {w[1]} bundna till kostnaden {w[0]}, men du fick {g}.'
--- solution
def best(load, fixed, ondemand):
    options = []
    for n in range(max(load) + 1):
        cost = sum(n * fixed + max(0, x - n) * ondemand for x in load)
        options.append((cost, n))
    cost, n = min(options)
    return n, cost

load = [2] * 14 + [6] * 8 + [10] * 2
print(best(load, 6, 10))
~~~
? Molnräkningen har fördubblats. Vad vill du veta först?
- Vems fel det är
+ Vad det kostade per kund eller order, före och nu
- Vilken server som är äldst
= Dubbla kostnaden med tre gånger så många order är goda nyheter.
? Vilket beslut förtjänar mest tid?
- Servrarnas namn
+ Datamodellen och var personuppgifter lagras
- Färgen på instrumentpanelen
= De är dyra att ändra i efterhand. Ta de enkla snabbt.
? Ett team vill ha 30 mikrotjänster för en ny produkt med fyra utvecklare. Vad föreslår du?
- 60, för säkerhets skull
+ En enda väl uppdelad applikation, som kan delas när det finns skäl
- Ingen kod alls
= Varje gräns mellan tjänster kostar nätverk, övervakning och samordning. Köp det när du behöver det.
#! project-reliable-service | Slutprojekt: en tjänst med löften | 1200
Konstruera och driv en tjänst med en utlovad tillförlitlighet i fyra veckor. Den får vara liten, men du måste hålla ditt ord.
~~~do Konstruera
- Krav med rangordnade prioriteringar, SLO och en överenskommelse om vad som händer när budgeten är slut
- En arkitektur på en sida, med minst en kö och två zoner
- Tre beslutsdokument med alternativ som du valde bort
- En hotmodell och en datainventering: vad, var, varför och hur länge
- En kostnadsberäkning per användare, nu och med tio gånger så många
~~~
~~~do Driv
- Släpp minst två gånger i veckan under perioden
- Håll en övningsdag: stäng av en zon, fyll en disk, gör databasen långsam
- Skriv en genomgång utan skuld efter varje avbrott, med åtgärder som blir gjorda
- Rapportera varje vecka: SLO, budget, kostnad och nästa förbättring
~~~
~~~do Lämna över
- Låt någon annan ha jour i en vecka med dina körinstruktioner
- Presentera för en ledningsgrupp på 15 minuter: vad lovar vi, vad kostar det och var är den största risken?
~~~
? Genomgången visar att en kollega körde fel kommando. Vad är den mest användbara slutsatsen?
- Kollegan borde vara försiktigare
+ Systemet gjorde det lätt att göra fel. Ändra verktyget eller behörigheterna
- Ingen får köra kommandon
= Människor kommer alltid att göra misstag. Bra system gör dem små och möjliga att ångra.
