export IN=.8 BF=1
for r in "$@"; do set -- $r; /opt/voix/bin/python -I ../net/sr/sr.py c.mp4 hc $1 $2 1440 2; done
