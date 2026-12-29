# full-quality fight: frames (resumable), composite, sound, assembly
. ~/w/v/bin/activate; cd ~/w/proj/demo; export FG=fin
r(){ for k in 1 2 3; do python fight.py $1 fg $2 $3 1 100 8 fin >> fight/log/$1$2.log 2>&1; grep -q "^DONE" fight/log/$1$2.log && break; done; }
(r W 0 50) & (r Y 0 38; r W 50 54) & (r X 0 36; r V 0 20) & wait
for s in W V X Y; do echo $s; done | xargs -P4 -I{} python fightpost.py {}
python fightaudio.py; cd fight; for s in W V X Y; do echo "file '$s.mp4'"; done > list.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i list.txt -i mix.wav -map 0:v -map 1:a -af "loudnorm=I=-15:TP=-1:LRA=14" -ar 48000 -c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p -c:a aac -b:a 256k -shortest -movflags +faststart volt_fight_v1.mp4
ffprobe -v error -count_frames -show_entries stream=nb_read_frames,duration -of csv volt_fight_v1.mp4
