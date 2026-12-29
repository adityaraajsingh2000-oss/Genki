# test frames: ch1test.sh "A:20 A:110 ..."  (50 %, 4 samples)
. ~/w/v/bin/activate; cd ~/w/proj/demo
for x in $1; do echo $x; done | xargs -P${2:-4} -I{} sh -c 's=${1%%:*}; f=${1##*:}; rm -f ch1/t/$s/$(printf %04d $f).*; timeout 200 python ch1.py $s fg $f $((f+1)) 1 50 4 t 2>&1 | grep -v EGL | grep "^F \|Error\|Segm\|line [0-9]"' _ {}
