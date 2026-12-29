. ~/w/v/bin/activate; cd ~/w/proj/demo
printf '%s\n' ${1:-A B C E F H I J K L M} | xargs -P3 -I{} sh -c 'timeout 900 python ch1.py {} plate 2>&1 | grep -v EGL | grep "^PLATE\|Error\|Segm\|line [0-9]"'
