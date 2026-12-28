title: Linux
short: Learn Linux in a terminal in your browser. From the first command to secure servers, Nginx, storage and automation with Ansible.
intro: Most servers on the internet run Linux, and so do phones, robots and factory computers. You type real commands from the first lesson, in a terminal where nothing can break.
need: Only the browser. From the Professional level it helps to have an old computer or a virtual machine with Ubuntu.
outcomes: move around and handle files confidently in the terminal; search and summarise logs in seconds; manage users, permissions and services; write scripts that others can trust; run a web server with HTTPS; secure, monitor and automate many servers
=== The terminal, files and folders. You write your first commands within a minute.
@old linux 0 find-your-way
## create-and-move | Create, copy and move | 20
Looking around is safe. Now you change things. Four commands do almost everything:
```
mkdir photos              # make a folder
cp plan.txt copy.txt      # copy
mv copy.txt photos/       # move, or give a new name
rm photos/copy.txt        # delete
```
`rm` has no recycle bin. What is deleted is gone. So first run `ls` with the same pattern, look at the list, and then replace `ls` with `rm`.
The star `*` matches anything. `*.jpg` means all files that end with .jpg.
Use the arrow keys and the Tab key. Arrow up brings back the last command, and Tab finishes the file name. Professionals type much less than it looks like.
~~~sh Tidy up a messy folder. Collect the pictures in one folder and the notes in another, and delete the temporary file.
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
@goal Make the folders `pictures` and `notes` :: exists /home/student/mess/notes
@goal Move the pictures to `pictures` :: exists /home/student/mess/pictures/beach.jpg
@goal Move the text files to `notes` :: exists /home/student/mess/notes/todo.txt
@goal Delete `old.tmp` :: gone /home/student/mess/old.tmp
@goal Give `ideas.txt` the new name `robot.txt` :: exists /home/student/mess/notes/robot.txt
@solution
mkdir pictures notes
mv *.jpg pictures/
mv *.txt notes/
rm old.tmp
mv notes/ideas.txt notes/robot.txt
~~~
? Which command gives a file a new name?
- rename
+ mv
- cp
= Moving a file to a new name in the same folder is the same thing as renaming it.
? What do you do before rm *.log?
- Nothing
+ Run ls *.log and check the list
- Restart
= Then you see exactly what will disappear.
? What does Tab do in the terminal?
- Four spaces
+ It finishes the name of the file or command
- It changes window
= It saves time and protects against spelling mistakes.
## pipes-and-redirection | Connect commands together | 20
The strength of Linux is many small tools that can be connected. The sign `|` is called a **pipe**. It sends the answer from one command straight into the next.
```
cat visitors.txt | sort | uniq -c | sort -rn | head -3
```
Read it as a sentence: take the file, sort it, count the equal lines, sort with the largest number first, and show the three first.
You can also send the answer to a file. `>` writes a **new** file and erases what was there. `>>` adds at the end.
```
echo "Monday" > week.txt
echo "Tuesday" >> week.txt
```
~~~sh The file `votes.txt` has one vote per line. Count the votes and find the winner.
@file /home/student/votes.txt
robot
drone
robot
rover
robot
drone
@goal Show how many votes there are in all: `wc -l votes.txt` :: ran wc -l
@goal Save the votes in alphabetical order in `sorted.txt` :: is /home/student/sorted.txt drone\ndrone\nrobot\nrobot\nrobot\nrover
@goal Show how many votes each one got :: out 3 robot
@goal Add the line `winner: robot` at the end of `sorted.txt` :: has /home/student/sorted.txt winner: robot
@solution
wc -l votes.txt
sort votes.txt > sorted.txt
sort votes.txt | uniq -c | sort -rn
echo "winner: robot" >> sorted.txt
~~~
? What is the difference between > and >>?
- None
+ > erases the old content, >> adds at the end
- >> is faster
= One single > in the wrong place can empty an important file.
? Why must you sort before uniq -c?
- It looks nicer
+ uniq only compares lines that are next to each other
- uniq only works with numbers
= Equal lines must come one after the other to be counted together.
? What does the pipe do?
+ It sends the output of one command into the next
- It copies a file
- It pauses the command
= Many small tools together solve problems that no single one can.
## read-and-search | Read and search in files | 20
A log can have a million lines. You never read it all. You choose what to look at.
| Command | Does |
| `head -5 file` | The first five lines |
| `tail -5 file` | The last five, where the news is |
| `tail -f file` | Follows the file live |
| `grep word file` | The lines that contain the word |
| `grep -i`, `-v`, `-c`, `-n` | Ignore case, exclude, count, show line numbers |
| `find . -name "*.conf"` | Searches for files by name |
`less` opens a long file so that you can scroll. Press `q` to leave and `/` to search.
~~~sh Somebody has hidden a key in one of the files under `house`. Find it.
@file /home/student/house/kitchen/list.txt
milk
bread
@file /home/student/house/attic/box.txt
old photos
the KEY is under the red stone
@file /home/student/house/garage/tools.txt
hammer
saw
@goal Show all files under `house` with `find` :: out house/attic/box.txt
@goal Find the line with the word key, whether in capitals or not: `grep -ri key house` :: out the KEY is under the red stone
@goal Write the colour of the stone in `answer.txt` :: is /home/student/answer.txt red
@solution
find house -type f
grep -ri key house
echo red > answer.txt
~~~
? Which command shows the latest events in a log?
- head
+ tail
- sort
= New lines are added at the end of the file.
? What does grep -v error log.txt show?
- Only lines with error
+ All lines without error
- The number of errors
= -v turns the search around. Useful for removing noise.
? What does -r do in grep -r?
+ It searches in all files in the folder and below
- It sorts in reverse
- It deletes the hits
= r stands for recursive: down through all the folders.
#! project-first-server | Project: your own Linux computer | 120
It is time to do it for real. An old laptop, a small single-board computer or a virtual machine works equally well.
~~~do Do this
- Download Ubuntu from ubuntu.com and check the checksum of the file
- Install it in a virtual machine, or on an old computer where nothing needs to be kept
- Update: `sudo apt update && sudo apt upgrade`
- Make the folders `projects`, `notes` and `backup` with one single command
- Find the IP address with `ip a` and the free space with `df -h`
- Write a note about every command you learn, in a text file, only with the terminal
- Shut it down and start it again. Find your notes
~~~
~~~sh Warm up here. Build the folders and write the first note.
@goal The folders `projects`, `notes` and `backup` exist :: exists /home/student/backup
@goal `notes/commands.txt` contains a line about `ls` :: has /home/student/notes/commands.txt ls
@goal There is a copy of the note in `backup` :: exists /home/student/backup/commands.txt
@solution
mkdir projects notes backup
echo "ls shows files" > notes/commands.txt
cp notes/commands.txt backup/
~~~
? Why check the checksum of a file you have downloaded?
- To make it smaller
+ To see that it is complete and has not been changed
- It is needed to start the installation
= If one single bit differs, the checksum is completely different.
? What does sudo do?
- Speeds up the command
+ Runs the command as administrator
- Undoes the last command
= With sudo you can break the system. Read the line once more before you press Enter.
? sudo apt update && sudo apt upgrade. What does && mean?
- Run both at the same time
+ Run the second only if the first succeeded
- Run the second only if the first failed
= It protects you from going on when something has already gone wrong.
=== Users, permissions, processes and scripts. You take care of one computer.
@old linux 4 permissions
## users-and-groups | Users and groups | 20
Linux is made for many users at the same time. Every person and every service has its own account, and `root` may do everything.
```
sudo useradd -m -s /bin/bash kim      # new user with a home folder
sudo passwd kim                       # choose a password
sudo usermod -aG developers kim       # add to a group
id kim
```
The `a` in `-aG` is important. It means **add**. Without it Kim is thrown out of all other groups.
Services such as web servers have their own accounts without a login. If someone breaks into the web server, they only get what that account may touch.
~~~sh Kim is new. Create the account, add it to the group `developers`, and check it.
@cmd id kim
id: 'kim': no such user
@rootcmd useradd (?:-m |-s \S+ )*kim
@fail usermod -aG developers kim
usermod: user 'kim' does not exist
@rootcmd usermod -aG developers kim | after useradd
@fail usermod -G developers kim
Careful: without -a Kim would lose all other groups. Use -aG.
@cmd id kim | after useradd
uid=1002(kim) gid=1002(kim) groups=1002(kim)
@cmd id kim | after usermod -aG
uid=1002(kim) gid=1002(kim) groups=1002(kim),1500(developers)
@rootcmd groupadd developers
@goal Create the user `kim` with a home folder and `/bin/bash` :: ran useradd.*-m.*kim
@goal Add Kim to `developers` without removing other groups :: ran usermod -aG developers kim
@goal Check with `id kim` :: out 1500(developers)
@solution
sudo useradd -m -s /bin/bash kim
sudo usermod -aG developers kim
id kim
~~~
? What happens with usermod -G docker kim, without a?
- Nothing special
+ Kim is removed from all other extra groups
- Kim becomes root
= If the lost group was sudo, Kim can no longer administer the machine.
? Why does the web server have its own account?
+ So that a break-in there does not give access to everything else
- It starts faster
- So that it can have a password
= Least privilege applies to programs as well as to people.
? How do you work as an administrator?
- Signed in as root all day
+ With your own account, and sudo when it is needed
- With an account that everyone shares
= The log then shows who did what, and an ordinary mistake does less damage.
## processes | Processes and signals | 20
Every running program is a **process** with its own number, a PID. `ps` shows them, and `top` follows them live.
```
ps aux --sort=-%cpu | head -5     # who uses the most processor?
kill 4211                         # ask it to finish
kill -9 4211                      # force it
```
`kill` sends a **signal**. The usual one, SIGTERM, lets the program save and close. `-9`, SIGKILL, tears it away in the middle of what it is doing. Always try the friendly one first.
Add `&` to run something in the background. A long job in a remote session should be started in `tmux`, so that it survives a broken connection.
~~~sh The computer is slow. Find the process that uses the processor and finish it, kindly first.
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
@goal Find the process: `ps aux --sort=-%cpu` :: out 98.7
@goal Ask it to finish :: ran ^(sudo )?kill 4211
@goal It does not listen. Force it :: ran kill -9 4211
@goal Check that it is gone and the web server is still running :: ran ps aux
@solution
ps aux --sort=-%cpu
kill 4211
ps aux
kill -9 4211
ps aux
~~~
> Ask Kim before you end the report, if you can. It may have been running since yesterday, and then an hour of waiting is better than starting again.
? Why not kill -9 directly?
- It is slower
+ The program gets no chance to save its data
- It needs a password
= Databases in particular may need a long repair afterwards.
? You start a two-hour job over SSH, and the network breaks. How do you avoid losing it?
- Run faster
+ Start it in tmux, or as a service
- Keep the lid open
= The session lives on the server, and you connect to it again.
? What is a PID?
+ The number of the process
- The password of the program
- The size in memory
= You use the number to say exactly which process you mean.
@old linux 1 search-the-log
## text-tools | Cut, count and change text | 25
Three tools turn text into answers.
```
cut -d';' -f2 data.csv                 # column two
sed 's/old/new/g' file                 # replace
awk '{ sum += $2 } END { print sum }' file
```
`awk` splits every line into columns: `$1`, `$2` and so on. A pattern before the bracket chooses lines, and `END` runs last.
`awk '$9 >= 500 { n[$7]++ } END { for (p in n) print n[p], p }' access.log` counts server errors per page.
Test `sed` on the screen first. When the result is right, add `-i.bak`. It changes the file and keeps a copy.
~~~sh The file has machine, minutes of stop and cause. Answer the questions.
@file /home/student/stops.txt
press 12 sensor
robot 45 gripper
press 8 sensor
belt 30 motor
robot 5 door
press 20 oil
@goal Show only the machines, one per line, without duplicates :: only belt|press|robot
@goal Show how many minutes there were in all :: only 120
@goal Show how many minutes the press stood still :: only 40
@goal Make `new.txt`, where `press` is called `press-1` :: has /home/student/new.txt press-1 12 sensor
@solution
awk '{ print $1 }' stops.txt | sort -u
awk '{ s += $2 } END { print s }' stops.txt
awk '$1 == "press" { s += $2 } END { print s }' stops.txt
sed 's/press/press-1/' stops.txt > new.txt
~~~
? What does $NF mean in awk?
- The first column
+ The last column
- The number of lines
= NF is the number of columns, so $NF is the last one.
? What is safest when you change a configuration with sed?
- sed -i directly
+ Test without -i, and then use -i.bak
- Open it in Word
= The copy is your way back.
? Which tool sums a column?
- grep
- sort
+ awk
= grep chooses lines, sort arranges them and awk can calculate.
@old linux 3 scripts-that-warn
## bash-scripts | Scripts you can trust | 30
A script is a list of commands in a file. The first line says which program runs it, and the second protects you:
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
- `-e` stops at the first error
- `-u` stops when a variable does not exist
- `pipefail` notices errors in the middle of a pipe
Always put quotation marks around variables. Otherwise a file called `my report.txt` becomes two words. The tool `shellcheck` finds this and many other traps.
~~~sh Write commands with a loop. Every `.log` file should get a copy with the ending `.bak`, and the number of lines in all files together should be saved in `total.txt`.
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
@goal `a.log.bak`, `b.log.bak` and `c.log.bak` exist :: exists /home/student/logs/c.log.bak
@goal The loop was used :: ran for .*do
@goal `readme.txt` has no copy, and the total 6 is in `total.txt` :: is /home/student/logs/total.txt 6
@solution
for f in *.log; do cp "$f" "$f.bak"; done
cat *.log | wc -l > total.txt
~~~
? The script has rm -rf "$DIR/"* and DIR is empty. What does set -u do?
+ It stops the script, because DIR has never been given a value
- Nothing
- It deletes faster
= Without it the line becomes rm -rf /*. This has really happened, at large companies.
? Why quotation marks around "$f"?
- They look good
+ So that names with spaces remain one word
- They make it faster
= Without them the loop breaks on the first file with a space in its name.
? A script works by hand but not in cron. What do you suspect first?
- That cron is broken
+ That PATH and the working folder are different
- That the clock is wrong
= Write full paths, and send both output and errors to a log.
#! project-log-report | Project: the nightly report | 180
Write a script that reads the log of a web server and sends a summary every morning. You get to use everything from this level.
~~~sh Begin with the core. The log has address, page and status code.
@file /home/student/access.log
10.0.0.5 /home 200
10.0.0.9 /login 401
10.0.0.9 /login 401
10.0.0.7 /report 500
10.0.0.9 /login 401
10.0.0.5 /report 500
10.0.0.8 /home 200
@goal Show the number of requests per status code, for example with `cut`, `sort` and `uniq -c` :: out 3 401
@goal Show the address with the most 401 :: out 3 10.0.0.9
@goal Write `errors: 2` in `report.txt`, where 2 is the number of 500, calculated by a command :: is /home/student/report.txt errors: 2
@solution
cut -d' ' -f3 access.log | sort | uniq -c
grep ' 401' access.log | cut -d' ' -f1 | sort | uniq -c | sort -rn | head -1
echo "errors: $(grep -c ' 500' access.log)" > report.txt
~~~
~~~do Finish it on your own machine
- The script takes the name of the log as an argument, and explains itself if it is missing
- It uses `set -euo pipefail` and passes `shellcheck` without remarks
- It works with an empty log and with names that contain spaces
- It runs every night with cron or a systemd timer, and saves 30 days of reports
- It returns a code other than 0 when something is wrong, so that monitoring can notice it
- A colleague can understand it without asking you
~~~
=== Services, web servers, storage, SSH and updates. You run servers that others depend on.
@old linux 2 services
## nginx | Run a web server with Nginx | 30
**Nginx** serves web pages, and it is often the gatekeeper in front of other programs. That is called a **reverse proxy**: the visitor talks to Nginx, and Nginx talks to the application on an inner port.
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
Always test before you load the new settings: `sudo nginx -t && sudo systemctl reload nginx`. `reload` changes the settings without throwing out the visitors, which `restart` does.
Read the numbers. **502** means that Nginx cannot reach the application. **504** means that it does not answer in time. **403** is often file permissions.
~~~sh Visitors get 502 Bad Gateway. Find the cause and fix it.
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
@goal Read the error log in `/var/log/nginx/error.log` :: out Connection refused
@goal See which ports are really in use: `ss -tlnp` :: out 127.0.0.1:3000
@goal Correct the port in `/etc/nginx/sites-enabled/app` with `sudo sed -i` :: has /etc/nginx/sites-enabled/app 127.0.0.1:3000;
@goal Test the settings :: ran nginx -t
@goal Load them and check with `curl -I localhost` :: out 200 OK
@solution
cat /var/log/nginx/error.log
ss -tlnp
sudo sed -i 's/3001/3000/' /etc/nginx/sites-enabled/app
sudo nginx -t
sudo systemctl reload nginx
curl -I localhost
~~~
? Why nginx -t before reload?
+ An error in the settings is found before it affects visitors
- It makes the page faster
- It creates a certificate
= One missing semicolon can otherwise stop every site on the server.
? What does 502 tell you?
- The visitor has the wrong password
+ Nginx is running but does not reach the application behind it
- The page does not exist
= Look at the application: is it running, and on which port?
? The certificate runs out every third month. How do you handle it?
- A note in the calendar
+ Automatic renewal, and an alarm when less than two weeks remain
- Turn off HTTPS
= Automation does the job, and the alarm tells you when the automation has failed.
@old linux 6 install-and-update
## storage | Disks and storage | 30
In Linux there are no drive letters. A disk is **mounted** on a folder. The order is always the same: find the disk, make a partition, create a file system, mount it.
```
lsblk                              # which disks are there?
df -h                              # how full are they?
du -sh /var/* | sort -h            # what takes up the space?
sudo mkfs.ext4 /dev/sdb1           # erases everything on sdb1!
sudo mount /dev/sdb1 /data
```
For the disk to return after a restart it must be in `/etc/fstab`. Use the **UUID**, because names such as `sdb` can change places. Test with `sudo mount -a` **before** you restart. An error in the file can stop the computer from starting.
**LVM** puts a layer between the disk and the file system, so you can enlarge without stopping. **RAID** protects against a broken disk but is not a backup.
~~~sh The disk is full and the database has stopped. Find what takes up the space and clear it without deleting a file that is in use.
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
Think first: the program still has the file open, so the space is not freed. Empty it instead.
@rootcmd truncate -s 0 /var/log/debug\.log
@cmd df -h(?: /)? | after truncate
Filesystem  Size  Used  Avail Use%  Mounted on
/dev/sda1    40G  9.0G   31G   23%  /
@goal See how full it is: `df -h` :: out 100%
@goal Find the large file with `du -sh /var/log/*` :: out 31G   /var/log/debug.log
@goal See who has it open: `lsof /var/log/debug.log` :: out 1204
@goal Empty it: `sudo truncate -s 0 /var/log/debug.log` :: ran truncate -s 0 /var/log/debug.log
@goal Check that there is space :: out 23%
@solution
df -h
du -sh /var/log/*
lsof /var/log/debug.log
sudo truncate -s 0 /var/log/debug.log
df -h
~~~
> The space is back, but the cause is not gone. Turn off debug logging and set up `logrotate`, otherwise you will be sitting there again next week.
? df says that the disk is full, but du only finds half. Why?
- du is wrong
+ A program has a deleted file open, or the files are hidden under a mounted folder
- The disk is broken
= The space is freed only when the program closes the file. lsof +L1 shows such files.
? Why UUID in fstab?
- It is shorter
+ The disk is found even if sda and sdb change places
- It makes the disk faster
= The names are given in the order the disks are discovered.
? One disk in a mirrored pair (RAID 1) breaks. What applies?
+ The system goes on, but you must replace it soon
- All data is gone
- Nothing needs to be done
= Until it is replaced you have no protection. Monitor the state of the RAID.
@old linux 7 ssh-with-keys
## troubleshoot-performance | Why is the server slow? | 30
Slow is a feeling. Make it a number, and look at the four resources in order: **processor, memory, disk and network**. For each one ask: how much is used, is there a queue, and are there errors?
| Command | Look at |
| `uptime` | Load compared with the number of cores (`nproc`) |
| `free -h` | The column `available`, not `free` |
| `vmstat 1 5` | `si` and `so`: does it swap? `wa`: waiting for the disk |
| `iostat -x 1` | How busy the disk is |
| `ss -s` | The number of connections |
High load with a low processor often means that processes are waiting for the disk. Much used memory is not a fault in itself: Linux uses free memory as a cache and gives it back when it is needed.
~~~sh The web application answers in ten seconds. Collect facts and name the bottleneck.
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
@goal Compare the load with the number of cores: `uptime` and `nproc` :: ran nproc
@goal Rule out memory: `free -h` :: out available
@goal See what the processes wait for: `vmstat 1 5` :: out 83
@goal Find who reads the disk: `sudo iotop -o` :: out SELECT * FROM events
@goal Write the bottleneck (processor, memory, disk or network) in `cause.txt` :: is /home/student/cause.txt disk
@solution
uptime
nproc
free -h
vmstat 1 5
sudo iotop -o
echo disk > cause.txt
~~~
? free shows 0.4 GB free of 16, but available is 10 GB. Is the memory finished?
- Yes, buy more
+ No, most of it is a cache that can be given back
- Restart the server
= Look at available. It is what programs can actually get.
? Load 14 on a server with 4 cores and 8 percent idle, 83 percent wa. What do you do?
- Add more cores
+ Find out what is reading the disk
- Reinstall
= wa is time spent waiting for the disk. More cores would only wait together.
? The query reads the whole table of events. What is the likely cure?
- A larger server
+ An index, or a query that asks for less
- To stop the database
= Fix the cause first. New hardware hides the fault until the table has doubled again.
#! project-web-server | Project: a server on the internet | 360
Set up a server that visitors can reach, and look after it for two weeks. A small rented virtual server costs very little, and many providers have a trial period.
~~~do Build
- A new server with the latest long-term version of Ubuntu
- Your own account with an SSH key. Turn off login with a password and as root
- A firewall that only lets in 22, 80 and 443
- Nginx with your own page, HTTPS and automatic renewal
- A small application behind Nginx that runs as a service and starts again by itself
- Automatic security updates
~~~
~~~do Run and prove it
- Backup every night to another place, and one restore that you have timed
- Monitoring from outside that tells you when the page is down
- Restart the server. Does everything come back by itself?
- Break something on purpose and find the fault only with the logs
- Write a runbook that lets another person rebuild it from nothing in an hour
~~~
? The server does not come back completely after a restart. What did you probably forget?
- To buy more memory
+ systemctl enable on a service, or a line in fstab
- To change the password
= start works now, enable works after the next start. That is why the restart is part of the test.
=== Security, automation and many servers. You decide how it should be done.
@old linux 5 reach-the-plc
## hardening | Harden a server | 35
A new server on the internet is tried by automatic attacks within minutes. Reduce what can be attacked, layer by layer.
1. **Fewer doors.** `ss -tlnp` shows what is listening. Turn off what is not needed.
2. **A firewall** that refuses everything except what you have chosen.
3. **SSH with keys.** `PasswordAuthentication no` and `PermitRootLogin no`.
4. **Updates** that come by themselves for security.
5. **Least privilege.** Services with their own accounts, and limits in systemd such as `ProtectSystem=strict` and `NoNewPrivileges=true`.
6. **Traces.** Send the logs to another machine. An intruder deletes local ones.
Do not turn off SELinux or AppArmor because something does not work. Read the log and give the right permission instead.
Change SSH settings with **two windows open**. Keep the old session until you have signed in with a new one.
~~~sh Go through the server. Stop what is not needed, turn off passwords in SSH and turn on the firewall in the right order.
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
Stop! No rule lets SSH in yet. You would lock yourself out.
@rootcmd ufw enable | after ufw allow (22|ssh|OpenSSH)
Firewall is active and enabled on system startup
@goal See what is listening: `ss -tlnp` :: out telnetd
@goal Turn off telnet: `sudo systemctl disable --now telnetd` :: ran systemctl disable --now telnet
@goal Set `PasswordAuthentication no` :: has /etc/ssh/sshd_config PasswordAuthentication no
@goal Set `PermitRootLogin no` :: has /etc/ssh/sshd_config PermitRootLogin no
@goal Test the settings with `sudo sshd -t` :: ran sshd -t
@goal Let in SSH, and only then turn on the firewall :: out Firewall is active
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
? In which order do you turn on a firewall over SSH?
- Turn it on, then open SSH
+ Open SSH, then turn it on
- The order does not matter
= Otherwise you lock yourself out, and somebody has to go to the machine.
? Why send logs to another machine?
- To save space
+ An intruder can delete the traces on the machine they control
- They are easier to read there
= The log that cannot be reached from the server is the one you can trust.
? You are going to change the SSH settings on a remote server. How do you avoid locking yourself out?
- Work quickly
+ Keep one session open and sign in with a new one before you close it
- Restart the server afterwards
= If the new sign-in fails, you still have a way in to undo the change.
? An application is refused by SELinux. What is right?
- Turn off SELinux
+ Read the log and give exactly the permission that is missing
- Run it as root
= Turned off, it also stops protecting you from everything else.
## ansible | Automate with Ansible | 35
One server can be looked after by hand. With twenty, they become different from each other, and nobody knows why one of them behaves strangely. **Ansible** describes how it should be and makes it so, over ordinary SSH.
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
The key word is **idempotent**: you can run it a hundred times and the result is the same. The first time says `changed`, the next `ok`. The handler only runs when something has been changed.
The step with `nginx -t` stops the run before the reload if the settings are wrong. `changed_when: false` tells Ansible that a test never changes anything.
~~~sh Run the playbook in the right order: check the connection, make a dry run, and then run on one server before all of them.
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
web1: ok=2 changed=1   (dry run, nothing was changed)
web2: ok=2 changed=1
web3: ok=2 changed=1
@fail ansible-playbook -i inventory\.ini site\.yml(?: --limit \S+)?
Make a dry run first, with --check.
@cmd ansible-playbook -i inventory\.ini site\.yml --limit web1 | after --check
web1: ok=2 changed=1 failed=0
@fail ansible-playbook -i inventory\.ini site\.yml
Try one server first, with --limit web1.
@cmd ansible-playbook -i inventory\.ini site\.yml | after --limit web1
web1: ok=2 changed=0 failed=0
web2: ok=2 changed=1 failed=0
web3: ok=2 changed=1 failed=0
@goal Check the connection: `ansible web -i inventory.ini -m ping` :: out web3 | SUCCESS
@goal Make a dry run with `--check` :: ran ansible-playbook .*--check
@goal Run on one server with `--limit web1` :: ran --limit web1
@goal Run on all, and see that web1 does not change again :: out web1: ok=2 changed=0
@solution
ansible web -i inventory.ini -m ping
ansible-playbook -i inventory.ini site.yml --check
ansible-playbook -i inventory.ini site.yml --limit web1
ansible-playbook -i inventory.ini site.yml
~~~
? What does idempotent mean?
- That it is fast
+ That running it again gives the same result without new changes
- That it only runs once
= That is what makes it safe to run at any time.
? A task says changed at every run. What do you do?
- Nothing
+ Find out why, because it does not describe a state
- Remove the server
= It is often a shell command. Use a proper module, or creates and changed_when.
? Somebody changes a setting by hand on web2. What happens at the next run?
+ Ansible changes it back to what the code says
- Ansible stops
- The change is saved in the code
= That is the point. Changes are made in the code, with a review, and not on the server.
## incident-on-linux | When the server behaves strangely | 35
A server sends traffic to an unknown address at night. Now you must examine without destroying the traces.
1. **Do not switch it off.** The memory, connections and running programs disappear. Isolate it from the network instead, if you may.
2. **Write down** the time and every command. Save the output on another machine.
3. **Collect the most short-lived first:** connections (`ss -tnp`), processes (`ps auxf`), logged in (`w`, `last`).
4. **Look at how it stays.** Cron, systemd timers, new accounts and new keys in `authorized_keys`.
5. **Rebuild** from a clean image and a backup from before the break-in. A cleaned server can never be fully trusted.
Bring in the person responsible for security early. It may be a matter for the police, and there may be a duty to report within a certain time.
~~~sh Examine the server. Collect facts and answer: which program, how does it start, and which account was used?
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
@goal See the connections: `ss -tnp` :: out 198.51.100.77:4444
@goal See what process 6120 is: `ps -fp 6120` :: out /tmp/.cache/kworkerd
@goal Find how it starts, among the files in `/etc/cron.d` :: out */5 * * * * www
@goal See who has been logged in: `last` :: out Sun 02:14
@goal Write the suspected account in `account.txt` :: is /home/student/account.txt test
@solution
ss -tnp
ps -fp 6120
grep -r kworkerd /etc/cron.d
last
echo test > account.txt
~~~
? Why not restart directly?
+ Traces in the memory and open connections disappear
- It takes too long
- It is forbidden
= Isolate, collect and then decide.
? You have removed the program and the cron line. Is the server clean?
- Yes
+ You cannot know. Rebuild it from a clean source
- Yes, if the antivirus says so
= There may be more back doors than the one you found.
? What was probably the way in here?
- The web server
+ An old test account that could sign in from the internet
- The backup
= Accounts called test, demo or old are a classic. Remove them, and require keys.
#! project-fleet | Final project: a fleet of servers as code | 900
Three servers or more, built only from code. You should be able to delete all of them and have everything back within an hour.
~~~do Requirements
- Three machines: a load balancer and two web servers. A database is a bonus
- Everything is described in Ansible or a similar tool, in Git, without passwords in the code
- Hardened according to the lesson, checked with a scanning tool such as Lynis
- Logs and measurements are collected in one place, with a view and at most five alarms
- Update one server at a time without visitors noticing
- Backup with an automatic restore test every week
~~~
~~~do The examination
- Delete one web server during use. What do the visitors notice?
- Delete everything and rebuild. Write down the time
- Let a colleague cause a fault, and find it within 30 minutes
- Write a decision document: why these tools, and what did you choose not to do?
- Present the environment to someone who would have to take over tomorrow
~~~
? How do you know that the environment really is described as code?
- The code looks complete
+ You have deleted it and built it again from the code alone
- Everyone says so
= Everything that was done by hand is revealed when it is missing.
