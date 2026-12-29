. ~/w/v/bin/activate; cd ~/w/proj/demo; export PD=p
(python ch1.py I fg 0 84 1 100 6 fg4 > ch1/r4_Ia.log 2>&1) & (python ch1.py I fg 84 168 1 100 6 fg4 > ch1/r4_Ib.log 2>&1) & wait
python ch1.py I fg 0 168 1 100 6 fg4 >> ch1/r4_Ia.log 2>&1; ls ch1/fg4/I/*.png | wc -l
FG=fg4 python ch1post.py I
cd ch1; for l in 0.6 0.5 0.42; do
ffmpeg -y -loglevel error -i mix.wav -af "loudnorm=I=-14:TP=-1:LRA=14,aresample=192000,alimiter=limit=$l:level=false,aresample=48000" -c:a aac -b:a 256k a4.m4a
p=$(ffmpeg -i a4.m4a -af ebur128=peak=true -f null - 2>&1 | tail -12 | grep -E "I:|Peak:" | tr -d '\n'); echo "limit $l $p"
echo "$p" | grep -q "Peak: *-[1-9]" && break; done
ffmpeg -y -loglevel error -f concat -safe 0 -i list.txt -i a4.m4a -map 0:v -map 1:a -c:v libx264 -preset slow -crf 17 -pix_fmt yuv420p -c:a copy -shortest -movflags +faststart volt_ch1_late_v5.mp4
ffprobe -v error -count_frames -show_entries stream=nb_read_frames,duration -of csv volt_ch1_late_v5.mp4
O=/tmp/claude-0/s/052164549991/scratchpad/chk
ffmpeg -y -loglevel error -i I.mp4 -vf "select='eq(n,20)+eq(n,60)+eq(n,95)+eq(n,120)+eq(n,142)+eq(n,167)',scale=632:-1,tile=3x2" -frames:v 1 $O/I5.png
ffmpeg -y -loglevel error -i volt_ch1_late_v5.mp4 -vf "fps=1/2,scale=316:-1,tile=6x5" -frames:v 1 $O/v4.png
cp volt_ch1_late_v5.mp4 /tmp/claude-0/s/052164549991/scratchpad/
