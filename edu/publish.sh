#!/bin/bash
# Uploads edu/dist to the eight addresses. Run build.py, test.py and audit.py first.  bash edu/publish.sh
# Only the files are sent, never the folder itself, so its permissions and .well-known stay as they are.
cd "$(dirname "$0")" && . ./.env.publish && cd dist || exit 1   # .env.publish is not in git: SSH_KEY=... SSH_PORT=... SSH_TO=user@server
S="ssh -q -i $SSH_KEY -o IdentitiesOnly=yes -o BatchMode=yes -o ConnectTimeout=15 -p $SSH_PORT $SSH_TO"
one() { h=$([ "$1" = edu ] && echo edu || echo "$1.edu").salmanyahya.com
  rm -f "$1.md5" "$1.live"   # results from last time must not be compared if the upload fails
  (cd "$1" && find . -type f | sed 's|^\./||' | sort > "../$1.list" && tar --mode=644 --owner=0 --group=0 -czf - -T "../$1.list") | $S "cd ~/$h && tar --no-same-owner --no-overwrite-dir -xzf -" &&
  (cd "$1" && xargs md5sum < "../$1.list" | tr -d '*' | tr -s ' ') > "$1.md5" && $S "cd ~/$h && xargs md5sum | tr -s ' '" < "$1.list" > "$1.live"
  [ -s "$1.md5" ] && cmp -s "$1.md5" "$1.live" && echo "$h: $(wc -l < "$1.list") files, all the same as here" || echo "$h: DIFFERENT, look at $1.md5 and $1.live"; }
# The server sometimes refuses a connection, so each address gets four tries, half a minute apart. Name addresses to send only those: publish.sh edu it
for d in ${@:-edu it python linux automation robotics cloud cybersecurity}; do
  for try in 1 2 3 4; do r=$(one "$d"); case "$r" in *DIFFERENT*) sleep 30;; *) break;; esac; done; echo "$r"
done
