. ~/w/v/bin/activate; cd ~/w/proj/demo; export PD=p PS=1
echo $1 | tr ' ' '\n' | xargs -P${2:-3} -I{} sh -c 'python ch1.py {} plate 2>&1 | grep -v EGL | grep "PLATE\|Error\|line [0-9]"'
