# renders every Chapter 1 frame (resumable), composites, assembles
. ~/w/v/bin/activate; cd ~/w/proj/demo
r(){ for k in 1 2 3; do python ch1.py $1 fg 0 999 1 $2 $3 >> ch1/r_$1.log 2>&1; grep -q "^DONE $1" ch1/r_$1.log && break; done; nice python ch1post.py $1; }
(for s in I M K A F; do r $s 100 7; done) & (for s in J B C E H L; do r $s 100 7; done; r D 80 3) & wait
python ch1post.py G; python ch1audio.py
cd ch1; for s in A B C D E F G H I J K L M; do echo "file '$s.mp4'"; done > list.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i list.txt -i mix.wav -map 0:v -map 1:a -af "loudnorm=I=-15:TP=-1:LRA=14" -ar 48000 -c:v libx264 -preset slow -crf 17 -pix_fmt yuv420p -c:a aac -b:a 256k -shortest -movflags +faststart volt_ch1_late.mp4
ffprobe -v error -count_frames -show_entries stream=nb_read_frames,duration -of csv volt_ch1_late.mp4
