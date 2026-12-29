cd /home/user
for I in "$@"; do sh niveau.sh $I 1500; python3 -c "
from ile import *
if mort(): renaitre()
print(sortir())" >> /tmp/chaine.log 2>&1; done
