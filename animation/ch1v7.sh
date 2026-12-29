. ~/w/v/bin/activate; cd ~/w/proj/demo; export PD=p FG=fg7; F=fg7
r(){ for k in 1 2 3; do python ch1.py $1 fg 0 999 1 $2 $3 $F >> ch1/r7_$1.log 2>&1; grep -q "^DONE $1" ch1/r7_$1.log && break; done; nice python ch1post.py $1; }
todo(){ for s in $*; do grep -q "^DONE $s" ch1/r7_$s.log 2>/dev/null && [ -e ch1/v7_$s ] && continue; if [ $s = D ]; then r D 75 4; else r $s 100 6; fi; touch ch1/v7_$s; done; }
todo B I M K A F & todo C J E H L D & wait
python ch1post.py G
cd ch1; ffmpeg -y -loglevel error -f concat -safe 0 -i list.txt -i a4.m4a -map 0:v -map 1:a -c:v libx264 -preset slow -crf 17 -pix_fmt yuv420p -c:a copy -shortest -movflags +faststart volt_ch1_late_v7.mp4
ffprobe -v error -count_frames -show_entries stream=nb_read_frames,duration -of csv volt_ch1_late_v7.mp4
