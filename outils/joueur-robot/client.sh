# client.sh NOM : vrai client Horizon hors écran, relié au serveur d'essai
N=$1; D=/home/user/cl/jeu_$N; mkdir -p $D; cd /home/user/cl/horizon-linux-x86_64
pgrep Xvfb >/dev/null || (nohup Xvfb :9 -screen 0 1280x720x24 >/tmp/xvfb.log 2>&1 &) ; sleep 1
[ -f $D/options.txt ] || printf 'renderDistance:6\nsimulationDistance:5\nsoundCategory_master:0.0\nmaxFps:60\npauseOnLostFocus:false\ngraphicsMode:0\nao:false\nparticles:2\nenableVsync:false\nentityShadows:false\nrenderClouds:"false"\n' > $D/options.txt
DISPLAY=:9 HORIZON_NO_AUDIO=1 nohup ./horizon-client --width ${2:-480} --height ${3:-270} --render-distance 6 --control-socket /tmp/$N.sock --server 127.0.0.1:${PORT:-25598} --name $N --game-dir $D --home $D > /tmp/cl_$N.log 2>&1 &
echo $! > /tmp/cl_$N.pid
