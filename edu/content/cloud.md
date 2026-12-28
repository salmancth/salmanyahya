title: Cloud
short: Learn Git, web services, Docker, infrastructure as code, Kubernetes and operations. From what the cloud is to services that stay up.
intro: The cloud is other people's computers, rented by the minute. You learn to use it wisely: build once, run anywhere, see what is happening and know what it costs.
need: Only the browser to begin with. Knowing a little Linux and Python helps from the Foundation level.
outcomes: explain what belongs in the cloud and what does not; keep code in Git and work together with others; pack programs in containers and build environments with code; automate the way from code to production; design for faults, security and reasonable costs; run a service with measurable goals
=== What the cloud is, how programs talk on the web, and how to save your work in Git.
## what-is-the-cloud | What is the cloud? | 15
When you save a picture and see it on another device, it has been in **the cloud**: a computer in a data centre that you reach over the internet.
Companies rent the same thing, but choose how much they want to look after themselves. Compare with pizza:
| Model | Pizza | You look after | Example |
| Own server | You bake at home | Everything | A machine in the cellar |
| IaaS | You buy the dough | System, program, data | A virtual server |
| PaaS | You order delivery | Your program and data | A place to run your code |
| SaaS | You eat at a restaurant | Your settings and your data | E-mail in the browser |
Notice what is on every line: **your data is always your responsibility**.
The strength of the cloud is that you can have a thousand computers for an hour, and none the next. The weakness is that you pay for as long as it is running, whether you use it or not.
~~~sort You | The provider
Who may open the company's files = You
A broken disk in the data centre = The provider
Updating the system in a rented virtual server = You
Cooling and power = The provider
Strong passwords and two-step verification = You
~~~
? What is SaaS?
- A rented empty server
+ A finished program that you use over the internet
- A programming language
= You only look after your settings, your accounts and your data.
? Who is responsible for who can read your files in the cloud?
- Always the provider
+ You
- No one
= Many leaks come from a storage area that the customer left open, not from a break-in at the provider.
? When does the cloud suit best?
+ When the need goes up and down
- When the need is exactly the same around the clock for ten years
- When there is no internet
= A steady need can be cheaper with your own machine. Calculate instead of guessing.
@old moln 0 what-belongs-in-the-cloud
## git-basics | Save your work with Git | 30
**Git** remembers every version of your files, who changed what, and why. You can always go back. It is the most used tool among everyone who works with code.
Three places are good to know: the **working folder** where you change things, the **staging area** where you choose what will be saved, and the **history**.
```
git init                    # begin
git status                  # what has changed?
git add index.html          # choose
git commit -m "Add a start page"
git log --oneline           # the history
```
Make small commits that do one thing. Write the message as an order that explains the change: "Fix the price when the basket is empty".
A **branch** is a side track where you can try things without disturbing the others.
~~~sh Save your first version. Create a file, add it and commit it. Then make a branch.
@cmd git init
Initialized empty Git repository in /home/student/.git/
@fail git (?:status|add .*|commit .*|log.*|switch .*|branch.*|checkout .*)
fatal: not a git repository. Start with git init
@cmd git status | after git init
On branch main
Untracked or changed files are waiting. Choose them with git add.
@cmd git add \S+ | after git init
@fail git commit -m .+ | after git init
nothing added to commit. Use git add first.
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
@goal Begin with `git init` :: ran git init
@goal Create `readme.txt` with some text :: has /home/student/readme.txt 
@goal Choose the file with `git add readme.txt` :: ran git add
@goal Save with `git commit -m "..."` :: ran git commit -m
@goal See that everything is saved: `git status` :: out working tree clean
@goal Make a branch: `git switch -c test` :: ran git (switch -c|checkout -b)
@solution
git init
echo "My project" > readme.txt
git add readme.txt
git commit -m "Add a readme"
git status
git switch -c test
~~~
? What does git add do?
- Saves the version for ever
+ Chooses what will be included in the next commit
- Sends the file to GitHub
= The commit is made with git commit, and git push sends it on.
? Which message helps the most in a year?
- update
- asdf
+ Round prices to whole kronor in the receipt
= The reader wants to know what changed and why, without having to read the code.
? You happened to commit a password. Is it enough to delete it in the next commit?
- Yes
+ No, it is still in the history. Change the password at once
= Regard everything that has been in Git as public, and replace the secret first of all.
## web-and-http | How web services talk | 25
Almost everything in the cloud talks **HTTP**: a question and an answer. The question has a method, an address and sometimes a body. The answer has a number, headers and a body.
```
POST /v1/readings HTTP/1.1
Host: api.example.com
Content-Type: application/json

{"sensor": "T1", "value": 21.5}
```
The first digit in the answer says it all: **2** went well, **3** look somewhere else, **4** you did something wrong, **5** the server did something wrong.
**JSON** is the usual format: names and values in curly brackets, lists in square ones.
A good service is built around **things**, not around commands. Write `GET /sensors/T1/readings` and not `/getReadingsForSensor?id=T1`. The method already says what is to be done.
~~~sh Talk to a small service with `curl`. Read, create and read again.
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
@goal Get the list: `curl localhost:8000/sensors` :: out ["T1", "T2"]
@goal Get one of them: `curl localhost:8000/sensors/T1` :: out Kitchen
@goal See what a missing one answers: T9 :: out 404
@goal Create T3: `curl -X POST localhost:8000/sensors -d '{"id": "T3"}'` :: out 201
@goal Get the list again and see T3 :: out ["T1", "T2", "T3"]
@solution
curl localhost:8000/sensors
curl localhost:8000/sensors/T1
curl localhost:8000/sensors/T9
curl -X POST localhost:8000/sensors -d '{"id": "T3"}'
curl localhost:8000/sensors
~~~
? The answer is 503. Whose fault is it?
- Yours
+ The server's
- The browser's
= Everything that begins with 5 is about the server. Try again in a moment.
? Which address is best designed?
+ DELETE /sensors/T1
- GET /deleteSensor?id=T1
- POST /sensors/T1/delete/now
= The address names the thing and the method says what to do. A GET must never change anything, because browsers and robots call it freely.
? What is JSON?
- A programming language
+ A text format for data with names and values
- A database
= Both people and programs can read it, which is why it is everywhere.
@old moln 1 send-a-reading
#! project-web-page | Project: put a page on the web | 120
You publish a page for real, with its history in Git. It costs nothing.
~~~do Do this
- Create an account at a service for Git, with two-step verification
- Make a repository with a simple page, `index.html`, about something you know
- Commit at least five times with messages that explain
- Publish it with a free service for static pages
- Make a change in a branch, and merge it through a pull request, even if you are alone
- Ask a friend to find something to improve and write it as an issue. Fix it
- Check the page on a phone
~~~
? Why use a pull request when you work alone?
- It is mandatory
+ You see the whole change at once and discover mistakes before they are published
- It gives more storage
= Read your own change as if somebody else had written it.
? Which part of the cloud do you use for a static page?
- A virtual server that you update yourself
+ A service that serves files, without a server to look after
- Your own computer
= Choose the simplest thing that does the job. Less to look after means less that can break.
=== Containers, secrets, data and costs. You run your own small services.
@old moln 2 pack-in-docker
@old moln 5 container-that-will-not-start
@old moln 6 secrets-outside-the-code
## storage-and-databases | Choose the right storage | 30
The most important choice in a system is where the data lives, because it is the most difficult to change.
| Kind | Suits | Not for |
| Object storage | Files, images, backups | Searching inside the content |
| Relational database (SQL) | Orders, customers, money: things that are connected | Enormous amounts of measurements |
| Key-value | Sessions, shopping baskets, extremely quick look-ups | Questions you did not plan for |
| Time series | Sensor values over time | Customers and invoices |
| Cache | Answers that are asked for often | The only copy of anything |
Begin with a relational database if you are unsure. It goes further than most people think.
A **cache** is fast but creates a new question: when is the copy too old? Give every entry a lifetime.
Let the provider run the database if you can. Backup, updates and a spare copy in another building are worth more than the price difference.
~~~py Write a cache with a lifetime. `get(key, now)` should return the value if it is younger than `ttl` seconds. Otherwise it calls `fetch(key)`, saves the answer and returns it. The time is sent in so that it can be tested.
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
assert c.get("a", 0) == 1 and c.get("a", 59) == 1, 'After 59 seconds the saved value should still be used.'
assert len(n) == 1, f'The database was asked {len(n)} times instead of once.'
assert c.get("a", 60) == 2, 'After 60 seconds the value is too old and should be fetched again.'
assert c.get("a", 100) == 2, 'The time should be counted from the latest fetch.'
assert c.get("b", 100) == 3, 'Different keys should have their own entries.'
z = []; c = Cache(lambda k: z.append(1), 60); c.get("x", 0); c.get("x", 1); assert len(z) == 1, 'None is also an answer that can be saved. Check if the key exists, not if the value is true.'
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
? You are going to store 40 000 product images. Where?
- In the database
+ In object storage, with the address in the database
- In a container
= Files are cheap in object storage. The database stays small and fast.
? What may never exist only in a cache?
+ Something you cannot recreate
- Something that is read often
- Something small
= A cache may be emptied at any time. That is part of the agreement.
? A new project has customers, orders and invoices. What do you choose?
+ A relational database
- A time series database
- Only files
= Things that are connected, and that must be correct at the same time, are what it is made for.
@old moln 4 when-the-network-goes-down
@old moln 7 what-does-it-cost
## compose | Several containers together | 30
A real service is seldom one container. The web program needs a database, and perhaps a cache. **Docker Compose** describes them in one file, and starts them with one command.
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
The containers find each other **by name**: the web program connects to `db`, not to an address. The database has no `ports`, so it cannot be reached from outside.
The **volume** is what makes the data survive when the container is replaced. A container without a volume forgets everything.
~~~sh The web program cannot find the database. Find the fault in `compose.yaml` and correct it.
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
@goal See the state: `docker compose ps` :: out Restarting
@goal Read the log: `docker compose logs web` :: out Connection refused
@goal Change the host from `localhost` to `db` with `sed -i` :: has /home/student/compose.yaml DATABASE_HOST: db
@goal Start again and check that the web program is healthy :: out Up (healthy)
@solution
docker compose ps
docker compose logs web
sed -i 's/HOST: localhost/HOST: db/' compose.yaml
docker compose up -d
docker compose ps
~~~
? What does localhost mean inside a container?
- Your computer
+ The container itself
- The database
= Every container is its own small computer. Use the name of the service to reach another one.
? The database container is deleted and created again. When does the data remain?
- Always
+ When it is in a volume
- Never
= What is written inside the container itself disappears with it.
? Why does the database have no ports in the file?
- It was forgotten
+ Only the web program needs to reach it
- Databases have no ports
= What is not open cannot be attacked from outside.
#! project-small-service | Project: your own service | 300
Build a service that others can use: a link shortener, a guest book or a collector of sensor values. Small but complete.
~~~do Requirements
- An API with at least four addresses and correct status codes
- Data in a database, in a volume
- Everything starts with `docker compose up` on a computer that has never seen the project
- No secrets in Git, and an example file that shows which settings are needed
- The container does not run as root, and the image is less than 200 MB
- A health check, and logs that say what happened
- Tests that run against the real API
- Backup of the database with a script, and proof that a restore works
~~~
~~~do Then
- Run it at a cloud provider for a week with a budget alarm
- Work out what it would cost with a hundred times as many users
- Take it down completely, and check that nothing remains that costs money
~~~
? You are finished with the test environment. What is the most common mistake?
- To take it down too early
+ To forget disks, addresses or databases that go on costing money
- To save the code
= Go through the invoice the day after. Environments that are created with code are also easy to remove with code.
=== Infrastructure as code, automatic deployment, Kubernetes and networks. As it works in a professional team.
@old moln 3 environment-as-code
## ci-cd | From code to production automatically | 35
In a team that works well, a change goes from idea to production in hours, without drama. The secret is a **pipeline** that does the same thing every time.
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
- **CI:** every change is built and tested at once
- **CD:** what passes is delivered to an environment, and perhaps all the way
**Build once** and move the same package through test to production. If you build again, you have not tested what you deliver.
Release gradually. With **blue-green** there are two environments, and you switch between them. With **canary** five percent of the visitors get the new version first. Both make it possible to go back within a minute.
Let the pipeline sign in with a short-lived identity (OIDC) instead of a saved key.
~~~py Decide if a canary release should go on. `old` and `new` are `(requests, errors)`. Return `"wait"` if the new version has had fewer than 500 requests, `"back"` if its share of errors is more than twice that of the old one **and** above 1 percent, and otherwise `"go"`.
def decide(old, new):
    return "go"

print(decide((95000, 190), (5000, 150)))
--- check
assert decide((95000, 190), (400, 300)) == "wait", 'With 400 requests it is too early. Return wait.'
assert decide((95000, 190), (5000, 150)) == "back", '3 percent errors against 0.2 is clearly worse. Return back.'
assert decide((95000, 190), (5000, 40)) == "go", '0.8 percent is four times as much but below 1 percent, so go on.'
assert decide((1000, 50), (1000, 60)) == "go", '6 percent against 5 is not twice as much.'
assert decide((1000, 0), (1000, 20)) == "back", '2 percent against 0 should go back.'
assert decide((0, 0), (1000, 5)) == "go", 'The old version may have had no requests. Avoid dividing by zero.'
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
? Why build only once?
- It is cheaper
+ So that what is tested is exactly what is delivered
- The servers require it
= Between two builds a dependency may have changed.
? The tests take 50 minutes. What happens in the team?
- They become more careful
+ They collect large changes and stop waiting for the tests
- Nothing
= Aim for under ten minutes: run in parallel, and leave slow tests for later.
? A release fails on a Friday afternoon. What is the first action?
- To find the bug
+ To go back to the previous version
- To go home
= First working users, then fault finding in peace and quiet.
## kubernetes | Kubernetes | 40
With containers on many machines, someone has to decide where they run, start new ones when they crash and share out the traffic. That is what **Kubernetes** does. You describe the desired state, and it works all the time to get there.
| Part | Job |
| Pod | One or a few containers that live together |
| Deployment | Keeps the right number of pods and changes version step by step |
| Service | A fixed name and address in front of pods that come and go |
| Ingress or Gateway | Lets in traffic from outside |
| ConfigMap, Secret | Settings and secrets |
Two **probes** are often confused. `readiness` asks: can it take traffic? If not, it gets none. `liveness` asks: has it got stuck? If so, it is restarted. Never let liveness depend on the database. Then all pods are restarted when the database is slow, and it gets worse.
Always set `requests` and `limits` for memory. Otherwise one greedy pod can knock out its neighbours.
Do you need it? For three services, a simpler platform is almost always better.
~~~sh The new version does not come up. Find the cause with `kubectl`, correct it and follow the rollout.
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
@goal See the pods: `kubectl get pods` :: out ImagePullBackOff
@goal Find the cause: `kubectl describe pod web-5d2-x` :: out not found
@goal Go back to a version that works: `kubectl rollout undo deployment/web` :: ran kubectl (rollout undo|set image)
@goal Check: `kubectl rollout status deployment/web` :: out successfully rolled out
@solution
kubectl get pods
kubectl describe pod web-5d2-x
kubectl rollout undo deployment/web
kubectl rollout status deployment/web
~~~
> Did the visitors notice anything? No. The old pods were kept until the new ones were ready. That is why the readiness probe is the most important line in the file.
? The liveness probe asks the database. The database becomes slow. What happens?
- Nothing
+ All pods are restarted at the same time, and the outage grows
- The database becomes faster
= Liveness should only check the program itself. Let readiness take care of the rest.
? What does a Service do?
- Builds images
+ Gives a fixed name in front of pods that change
- Saves data
= Pods get new addresses all the time. The Service always leads to those that are ready.
? A company has two small web services and one technician. What do you recommend?
- Its own Kubernetes cluster
+ A simpler managed platform for containers
- Five clusters
= The time for running a cluster must be worth it. Begin simply and change when you hit a real limit.
## cloud-network-and-identity | Networks and identities in the cloud | 35
In the cloud, **identity** is the new outer wall. Somebody with the right key is let in, wherever they are.
**Identity**
- People sign in through the company's ordinary account, with two-step verification, and get higher permissions only for a limited time.
- Programs use a **managed identity**, not a key in a file.
- Begin with no permissions and add those that are needed. `*` in a policy is a question you have not answered.
**Network**
- Put databases in a **private subnet** without a way in from the internet.
- Only the load balancer has a public address.
- Security groups can refer to each other: "the database accepts traffic from the group web", instead of from an address.
**Traces.** Turn on logging of all administration from the first day, and send it to a separate account that nobody can delete from.
~~~py Review a policy. Return a sorted list of the names of rules that are dangerous: `Allow` with `*` as action, or as resource together with an action that does not begin with `Get`, `List` or `Describe`, or a rule that is open to everyone (`principal` is `*`).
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
assert "block" not in r, 'A Deny rule closes. It is not dangerous.'
assert "read-logs" not in r, 'Reading with * as resource is accepted here.'
assert r == ["admin", "delete-any", "public"], f'It should be admin, delete-any and public, but you got {r}.'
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
? A program in the cloud must read from a storage area. What is best?
- A key in the code
- A key in a file on the server
+ A managed identity with permission to read exactly that area
= There is no key to steal, forget or replace.
? Where does the database belong?
- With a public address and a strong password
+ In a private network that only the application can reach
- In the same container as the web
= Then a leaked password is not enough to get in.
? Why send the administration log to another account?
+ An attacker who has taken over the first cannot erase the traces
- It is cheaper
- It is faster to read
= It must also be impossible to change, for as long as you need it.
## observability | See what is happening | 35
When a service consists of twenty parts, you cannot log in and look around. It must tell you how it is. There are three kinds of signals:
- **Metrics:** numbers over time. Cheap. They say **that** something is wrong.
- **Traces:** the way of one request through all the services. They say **where**.
- **Logs:** events with details. They say **why**.
Give every request an **identity** that is included in all logs. Then you can follow one customer through the whole system. **OpenTelemetry** is the open standard for all three.
For services, four numbers are enough to begin with: traffic, errors, response time and how full it is.
Never look at the mean response time. If 99 out of 100 get an answer in 50 ms and one waits for ten seconds, the mean is 150 ms and looks good. Look at **percentiles**: p95 is the time that 95 percent are faster than.
~~~py Write `percentile(values, p)` with the simplest method: sort, and take the value at place `ceil(p / 100 × n)`, counted from 1. Then compare the mean and p99 in the example.
import math

def percentile(values, p):
    return sum(values) / len(values)

times = [50] * 98 + [4000, 9000]
print("mean", sum(times) / len(times))
print("p50 ", percentile(times, 50))
print("p99 ", percentile(times, 99))
--- check
t = [50] * 98 + [4000, 9000]
assert percentile(t, 50) == 50, 'Half of them got an answer in 50 ms.'
assert percentile(t, 99) == 4000, f'p99 should be 4000 ms, but you got {percentile(t, 99)}.'
assert percentile([3, 1, 2], 100) == 3 and percentile([3, 1, 2], 1) == 1, 'Sort first. p100 is the largest value.'
assert percentile([5], 95) == 5, 'It should work with one single value.'
v = [9, 1]; percentile(v, 50); assert v == [9, 1], 'The function must not change the list. Use sorted().'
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
? A customer says that it is slow, but the mean is 120 ms. What do you look at?
- Nothing, the customer is wrong
+ p95 and p99, and the trace of that customer's request
- The processor of the database
= The mean hides the few who suffer, and they are often your largest customers with the most data.
? What do traces show that metrics do not?
+ In which part of the chain the time disappeared
- How many visitors there are
- What the server costs
= One request is followed step by step, with a time for each step.
? What must never be in a log?
- Time stamps
+ Card numbers, passwords and unnecessary personal data
- Error codes
= Logs are spread to many systems and people. Clean before you write.
#! project-platform | Project: a platform from code | 600
Build an environment where a new version goes from commit to production by itself, and where the whole environment can be deleted and recreated.
~~~do Build
- Network, database, application and permissions as code, with a separate state for test and production
- A pipeline: test, build once, scan for known holes, deploy to test, approve, deploy to production
- Short-lived sign-in from the pipeline. No saved keys
- Gradual release, and a way back that takes less than two minutes
- Metrics, traces and logs in one view, and an alarm when customers are affected
- Budget alarm and tags that show what each part costs
~~~
~~~do Prove it
- Delete the test environment and recreate it. Time it
- Release a version with a fault on purpose. How fast is it noticed, and how fast is it back?
- Let a colleague release their first change on the first day, only with your documentation
- Write a decision document about one choice you hesitated over
~~~
? Someone changed a security group by hand in the console. What happens at the next run?
- Nothing
+ The tool shows the difference and restores what the code says
- Everything is deleted
= Read the plan before you approve it. Put the change in the code if it was right.
=== Reliability, architecture for events, recovery and economy. For those who are responsible for the whole.
## reliability-goals | Goals for reliability | 35
"It must always work" is not a goal but a wish. 100 percent is infinitely expensive, and nobody notices the difference when their own phone network is worse.
- **SLI:** what you measure, for example the share of requests that succeed within 300 ms
- **SLO:** your goal, such as 99.9 percent over 30 days
- **SLA:** what you have promised the customer, with a penalty. Always lower than the SLO
The difference up to 100 is your **error budget**. 99.9 percent over 30 days gives 43 minutes. If there is budget left, you may take risks and release new things. If it is used up, you work on stability instead. The discussion between "faster" and "safer" becomes a number instead of a quarrel.
In a chain the values are multiplied. Three services in a row with 99.9 percent each give 99.7 together. Two **independent** copies next to each other with 99 percent give 99.99.
~~~drill uptime
~~~
~~~py Write `burn(slo, total, errors, days, period=30)`. It returns how many days the whole budget lasts at the present pace, or `None` when there are no errors. `slo` is for example 0.999, and `total` and `errors` are from the last `days` days. The traffic is assumed to be even.
def burn(slo, total, errors, days, period=30):
    return period

print(burn(0.999, 1_000_000, 5_000, 1))
--- check
assert abs(burn(0.999, 1_000_000, 5_000, 1) - 6) < 1e-6, f'0.5 percent errors is five times too fast, so 30 days of budget lasts 6 days. You got {burn(0.999, 1_000_000, 5_000, 1)}.'
assert abs(burn(0.99, 100_000, 1_000, 7) - 30) < 1e-6, 'Exactly at the goal the budget lasts the whole period of 30 days.'
assert burn(0.999, 1000, 0, 1) is None, 'Without errors the budget is never used up. Return None.'
--- solution
def burn(slo, total, errors, days, period=30):
    if errors == 0:
        return None
    rate = (errors / total) / (1 - slo)
    return period / rate

print(burn(0.999, 1_000_000, 5_000, 1))
~~~
? The error budget is used up on the tenth. What do you do?
- Raise the goal
+ Pause risky releases and work on what caused the errors
- Nothing
= The agreement must be made in advance, and the management must stand behind it.
? Two copies of 99 percent each stand in the same rack. Is the total 99.99?
- Yes
+ No, they are not independent: the same power and the same switch
- It becomes 98
= Common causes ruin the calculation. Spread them over zones.
? What should an SLI measure?
- The processor load
+ Something the user notices
- The number of servers
= Happy users on a hot server is success. The other way round is failure.
## event-driven | Systems that talk through events | 40
If service A calls B, which calls C, everything stops when C stops. Instead, A can place an **event** in a queue: "order 71 is created". The others read it when they can.
What you gain: the parts can fail and be updated one at a time, and the queue evens out peaks. What you pay: it is not finished at once, and it is harder to follow.
Three truths about queues:
- **Messages come at least once.** Sometimes twice. The receiver must be **idempotent**: the same message twice has the same effect as once.
- **The order is not guaranteed,** other than perhaps per key.
- **Some messages can never be processed.** Move them to a **dead letter queue** after a few attempts, with an alarm, so that they do not block the rest.
Do not save to the database and send to the queue as two separate steps, because one can fail. Write the event in the **same transaction**, in an *outbox* table, and let another process send it on.
~~~py Write a receiver that endures reality. `handle(messages, work, tries)` runs `work(m)` for each message `{"id", ...}`. The same id must not be done twice. If `work` raises an error, try again up to `tries` times in all, and then put the id in the dead list. Return `(done, dead)` as lists of ids.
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
assert n[1] == 1, f'Message 1 came twice and was carried out {n[1]} times. Remember what has been done.'
assert r == ([1, 2], []), f'You got {r}.'
n.clear(); r = handle([{"id": 5, "fails": 2}, {"id": 6, "bad": True}, {"id": 7}], w)
assert r == ([5, 7], [6]), f'5 succeeds on the third attempt, 6 never succeeds, and 7 must not be stopped by 6. You got {r}.'
assert n[6] == 3, f'Message 6 should be tried 3 times, but was tried {n[6]}.'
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
? The customer was charged twice. What was missing?
- A faster queue
+ An idempotent receiver, for example with a unique key per payment
- More servers
= Assume that every message can come twice, because sooner or later it does.
? When is an ordinary call better than an event?
+ When the user needs the answer now
- Never
- When there is a lot of traffic
= Checking a password cannot wait in a queue. Sending the receipt can.
? What is the dead letter queue for?
- To delete errors
+ To set aside messages that cannot be processed, so that someone can look at them
- To save money
= An alarm is needed. Otherwise it becomes a silent graveyard for customer orders.
## resilience-and-recovery | Design for faults | 40
In a large system something is always broken. The question is not if, but how it is noticed.
- **Zone:** a data centre of its own. Spread over at least two for everything important.
- **Region:** another part of the country or the world. Costs more, and data must be copied.
| Strategy | Back within | Cost |
| Backup in another region | Hours to days | Low |
| Pilot light: the database is copied, the rest is off | Tens of minutes | Medium |
| Warm standby on a small scale | Minutes | High |
| Active in several regions | Seconds | Highest, and most difficult |
In the code you need four protections: a **timeout** on every call, **retries** with growing and random waits, a **circuit breaker** that stops calling something that is down, and **degradation**: show the shop without recommendations rather than not at all.
Test it for real. Turn off a zone in daylight, with everybody informed. Plans that have never been tried do not work.
~~~py Build a circuit breaker. After `limit` errors in a row it opens, and then raises `RuntimeError` at once without calling. When `rest` seconds have passed it lets **one** call through. If it succeeds it closes, otherwise it opens again with a new wait.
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
assert [tr(b, bad, 0), tr(b, bad, 1)] == ["err", "err"], 'The first two errors should come through as they are.'
assert tr(b, bad, 2) == "open" and len(c) == 2, 'After two errors in a row the breaker should be open and not call at all.'
assert tr(b, bad, 31) == "err" and len(c) == 3, 'After 30 seconds from the opening (at time 1) one attempt should be let through.'
assert tr(b, bad, 40) == "open", 'The attempt failed, so it should be open again, for 30 new seconds.'
assert tr(b, lambda: "ok", 62) == "ok" and tr(b, lambda: "ok", 63) == "ok", 'A successful attempt should close the breaker.'
assert tr(b, bad, 64) == "err" and tr(b, lambda: "ok", 65) == "ok" and tr(b, bad, 66) == "err" and tr(b, lambda: "ok", 67) == "ok", 'A success should reset the count. Only errors in a row count.'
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
? Why add randomness to the waits between retries?
- It looks more natural
+ Otherwise all clients come back at the same moment and knock the service out again
- To confuse attackers
= A thousand synchronised attempts are a wave. Spread out they are ordinary traffic.
? The recommendation service is down. What should the shop do?
- Show an error page
+ Show the page without recommendations
- Close
= Decide in advance what is necessary and what is pleasant to have.
? How do you know that the recovery plan works?
- It has been approved
+ You have recovered with it recently, and timed it
- The provider guarantees it
= Everything else is a hope.
## architecture-and-cost | Architecture, cost and choices | 35
A good architect is not the one who knows the most services, but the one who can explain why something was **not** chosen.
Work in this order:
1. **What is most important?** Rank availability, speed, cost, security and time to market. You cannot have all of them at the top.
2. **Which decisions are hard to undo?** Data model, region, provider and identities. Spend the time there. The rest can be changed.
3. **Write it down.** One page per decision: situation, alternatives, choice and consequences.
**Cost** is a property of the design. Work out the **cost per order** or per user, not just the total. Then you can see if growth is good or bad. The usual savings: turn off test environments at night, choose the right size, move old data to cheaper storage and commit only to the base load that you know will remain.
**Data protection.** Know which personal data you have, where it is and why. The choice of region is a matter of law as well as technology. Ask a lawyer when in doubt.
~~~py Find the cheapest way to cover the need. The load per hour is given in number of servers. A committed server costs `fixed` per hour whether it is used or not, and an extra one costs `ondemand` when it is used. Return the number of committed servers that gives the lowest cost, and the cost. When equal, choose the fewest.
def best(load, fixed, ondemand):
    return 0, 0

load = [2] * 14 + [6] * 8 + [10] * 2
print(best(load, 6, 10))
--- check
def c(n, l, f, o): return sum(n * f + max(0, x - n) * o for x in l)
for l, f, o in (([2] * 14 + [6] * 8 + [10] * 2, 6, 10), ([1, 5, 5, 5], 6, 10), ([0, 0, 9], 6, 10), ([4] * 24, 6, 10)):
    w = min((c(n, l, f, o), n) for n in range(max(l) + 1)); g = best(l, f, o)
    assert tuple(g) == (w[1], w[0]), f'For the load {l[:4]}… the best is {w[1]} committed at a cost of {w[0]}, but you got {g}.'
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
? The cloud bill has doubled. What do you want to know first?
- Who is to blame
+ What it cost per customer or order, before and now
- Which server is the oldest
= Twice the cost with three times as many orders is good news.
? Which decision deserves the most time?
- The name of the servers
+ The data model and where personal data is stored
- The colour of the dashboard
= Those are expensive to change afterwards. Make the easy ones quickly.
? A team wants 30 microservices for a new product with four developers. What do you suggest?
- 60, to be on the safe side
+ A well-divided single application, which can be split when there is a reason
- No code at all
= Every border between services costs network, monitoring and coordination. Buy it when you need it.
#! project-reliable-service | Final project: a service with promises | 1200
Design and run a service with a promised reliability for four weeks. It may be small, but you must keep your word.
~~~do Design
- Requirements with ranked priorities, SLO and an agreement on what happens when the budget is used up
- An architecture on one page, with at least one queue and two zones
- Three decision documents with alternatives you rejected
- A threat model and a data inventory: what, where, why and for how long
- A cost calculation per user, now and with ten times as many
~~~
~~~do Run
- Release at least twice a week during the period
- Hold a game day: turn off a zone, fill a disk, slow down the database
- Write a review without blame after every outage, with actions that get done
- Report every week: SLO, budget, cost and the next improvement
~~~
~~~do Hand over
- Let another person be on call for a week with your runbooks
- Present to a management team in 15 minutes: what do we promise, what does it cost and where is the greatest risk?
~~~
? The review shows that a colleague ran the wrong command. What is the most useful conclusion?
- The colleague should be more careful
+ The system made it easy to do the wrong thing. Change the tool or the permissions
- Nobody may run commands
= People will always make mistakes. Good systems make them small and possible to undo.
