# relance le serveur d'essai complet, sans pack de textures imposé (les robots ne savent pas l'accepter)
cd /home/user/srv2; H=/home/user/hz/horizon-server-linux-x86_64/horizon-server
$H --dir "$PWD" stop >/dev/null 2>&1; for i in $(seq 60); do $H --dir "$PWD" cmd list 2>&1 | grep -q "no server" && break; sleep .5; done
sed 's/"resource-pack": json.dumps(adresse), "resource-pack-sha1": json.dumps(sha), "require-resource-pack": "true"/"resource-pack": "\\"\\"", "resource-pack-sha1": "\\"\\"", "require-resource-pack": "false"/' programme/donjons.py > programme/essai_donjons.py
nohup python3 programme/essai_donjons.py > /tmp/srv2.log 2>&1 & echo $! > /tmp/srv2.pid
for i in $(seq 400); do sleep .5; kill -0 $(cat /tmp/srv2.pid) || break; grep -q 'Tout est en place' /tmp/srv2.log && break; done
grep "Donjons\]" /tmp/srv2.log | tail -3
