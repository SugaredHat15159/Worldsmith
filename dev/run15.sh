cd /home/claude/worldsmith; O=/tmp/final220.txt; : > $O
r(){ n=$1; shift; "$@" > /tmp/f220_$n.txt 2>&1; echo "$n exit $?" >> $O; }
r test npm test
r sea node /tmp/w/deep3.js fathom 6
r s13 python3 /tmp/w/s13.py
r mp python3 /tmp/w/mp.py
r mp2 python3 /tmp/w/mp2.py
r el python3 /tmp/w/el.py
r drag python3 /tmp/ph/drag.py
r ctl python3 /tmp/ph/ctl.py
r soak python3 /tmp/ph/soak.py
r nui python3 /tmp/ph/nui.py
echo ALLDONE >> $O
node /tmp/w/pace2.js /home/claude/worldsmith 4 > /tmp/f220_pace.txt 2>&1; echo PACEDONE >> /tmp/final220.txt
