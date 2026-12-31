#!/bin/bash
# Uploads edu/dist to the ten addresses. Run build.py, test.py and audit.py first.  bash edu/publish.sh
# Only the files are sent, never the folder itself, so its permissions and .well-known stay as they are.
cd "$(dirname "$0")" && . ./.env.publish && cd dist || exit 1   # .env.publish is not in git: SSH_KEY=... SSH_PORT=... SSH_TO=user@server
S="ssh -q -i $SSH_KEY -o IdentitiesOnly=yes -o BatchMode=yes -o ConnectTimeout=15 -p $SSH_PORT $SSH_TO"
one() { h=$([ "$1" = edu ] && echo edu || echo "$1.edu").salmanyahya.com
  rm -f "$1.md5" "$1.live"   # results from last time must not be compared if the upload fails
  (cd "$1" && find . -type f | sed 's|^\./||' | sort > "../$1.list" && xargs md5sum < "../$1.list" | tr -d '*' | tr -s ' ' > "../$1.md5"
   cp "../$1.list" .files; tar --mode=644 --owner=0 --group=0 -czf - .files -T "../$1.list"; rm -f .files) | $S "cd ~/$h && tar --no-same-owner --no-overwrite-dir -xzf - && xargs md5sum < .files | tr -s ' '; rm -f .files" > "$1.live"   # one connection for both, the server refuses many
  [ -s "$1.md5" ] && cmp -s "$1.md5" "$1.live" && echo "$h: $(wc -l < "$1.list") files, all the same as here" || echo "$h: DIFFERENT, look at $1.md5 and $1.live"; }
# The account server: only the three files, never the register beside them. Tested first in another folder name so that a half file is never used.
if [ "$1" = account ]; then shift; cd ../account; [ -s exam.json ] || { echo 'exam.json is missing, see README'; exit 1; }; a=$(md5sum app.php rules.json exam.json | tr -d '*' | tr -s ' ')
  for try in 1 2 3 4 5 6; do b=$(tar --mode=600 --owner=0 --group=0 -czf - app.php rules.json exam.json 2>/dev/null | $S "umask 077; mkdir -p ~/edu-account/new && cd ~/edu-account/new && tar --no-same-owner --no-overwrite-dir -xzf - && php -l app.php >/dev/null && md5sum app.php rules.json exam.json | tr -s ' ' && mv app.php rules.json exam.json .. && cd .. && rmdir new"); [ "$a" = "$b" ] && break; sleep 15; done
  [ "$a" = "$b" ] && echo "edu-account: the same as here" || { echo "edu-account: DIFFERENT"; exit 1; }; cd ../dist; [ $# = 0 ] && exit; fi
# The server sometimes refuses a connection, so each address gets four tries, half a minute apart. Name addresses to send only those: publish.sh edu it
for d in ${@:-edu it python linux network automation robotics cloud cybersecurity itsm}; do
  for try in 1 2 3 4; do r=$(one "$d"); case "$r" in *DIFFERENT*) sleep 30;; *) break;; esac; done; echo "$r"
done
