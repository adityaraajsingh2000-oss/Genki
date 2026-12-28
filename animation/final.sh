. ~/w/v/bin/activate; cd ~/w/proj
for s in I D A F G H E J K B C; do for k in 1 2; do python demo/shots.py $s anim 0-999 100 7 2>&1 | grep --line-buffered "DONE\|Error:\|^F"; done; nice python demo/post.py $s & done; wait
