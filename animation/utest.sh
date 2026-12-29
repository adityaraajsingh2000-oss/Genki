# look test: utest.sh "J I" "J:90 I:60"  -> small plates (q) + 50 % frames (u)
. ~/w/v/bin/activate; cd ~/w/proj/demo; export PD=q PS=${PS:-.45}; mkdir -p ch1/u
(for s in $1; do echo "$s plate"; done; for x in $2; do f=${x##*:}; echo "${x%%:*} fg $f $((f+1)) 1 50 5 u"; done) | xargs -P4 -I{} sh -c 'timeout 250 python ch1.py {} 2>&1 | grep -v EGL | grep "^F \|PLATE\|Error\|Segm\|line [0-9]"'
