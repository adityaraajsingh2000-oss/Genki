. ~/w/v/bin/activate; cd ~/w/proj; export RAW=pre STEP=3 FPS=20; rm -rf demo/pre demo/pre_out
printf '%s\n' ${@:-A B C D E F G H I J K} | xargs -P4 -I{} sh -c 'python demo/shots.py {} anim 0-999 33 1 2>&1 | grep "DONE\|Error:"; python demo/post.py {}'
