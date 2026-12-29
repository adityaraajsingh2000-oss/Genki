# Renders the new first-half scenes on this PC.   python go2.py test  |  python go2.py <minutes>
# Finished frames are skipped, so it can be stopped and started again.  Works only inside this folder.
import os, sys, glob, time, hashlib, zipfile, subprocess, urllib.request
H = os.path.dirname(os.path.abspath(__file__)).replace('\\', '/')
R = H + '/n2'
URL = 'https://raw.githubusercontent.com/adityaraajsingh2000-oss/Genki/5e7fec6c7da381689527bc52f0ca95e20e9d1bb3/animation/volt_new_scenes_kit.zip'
SHA = 'ca8391c95872bde041e143b7e7b549e293eca6bebac01777cc6ee493ce1e5328'
B = sorted(glob.glob('C:/Program Files/Blender Foundation/Blender*/blender.exe'))[-1]
JOBS = [('ch2.py', s, n) for s, n in dict(A=112, B=196, C=158, D=74, E=112).items()] + [('day.py', s, n) for s, n in dict(F=89, G=132, GB=93, HB=172).items()] + [('tea.py', s, n) for s, n in dict(IA=119, IB=97, IC=111, ID=37, IE=88).items()] + [('day.py', 'H', 164)]
if not os.path.exists(R + '/ready_' + SHA[:8]):
    z = H + '/new_scenes_kit.zip'
    urllib.request.urlretrieve(URL, z)
    assert hashlib.sha256(open(z, 'rb').read()).hexdigest() == SHA, 'the zip is not the expected one'
    with zipfile.ZipFile(z) as q:
        assert all(n.startswith('w/') and '..' not in n for n in q.namelist())
        q.extractall(R)
    for p in glob.glob(R + '/w/proj/**/*.py', recursive=True):
        s = open(p, encoding='utf-8').read()
        open(p, 'w', encoding='utf-8').write(s.replace('/root/w/', R + '/w/'))
    open(R + '/wrap.py', 'w').write(open(H + '/wrap.py').read())
    open(R + '/ready_' + SHA[:8], 'w').write('ok')
    print('new scenes ready', flush=True)
test = sys.argv[1] == 'test'
END = time.time() + (540 if test else 60 * float(sys.argv[1]))
done = lambda j: sum(os.path.getsize(p) > 1000 for p in glob.glob('%s/w/proj/demo/ch2/f16/%s/*.png' % (R, j[1])))
for j in JOBS:
    left = END - time.time()
    if left < 45: break
    if not test and done(j) >= j[2]: continue
    t = time.time(); a = done(j); m = str(j[2] // 2)
    log = open('%s/log_%s.txt' % (R, j[1]), 'a')
    p = subprocess.Popen([B, '-b', '--factory-startup', '--python-exit-code', '1', '--python', R + '/wrap.py', '--', j[0], j[1], m if test else '0', m if test else '999', '1', '100', '16', 'test' if test else 'f16'], stdout=log, stderr=log)
    try: r = p.wait(timeout=left)
    except subprocess.TimeoutExpired: p.kill(); p.wait(); r = 'time'
    print(j[1], 'test' if test else '%d / %d' % (done(j), j[2]), 'ok' if r == 0 else r, '%d s' % (time.time() - t), flush=True)
print('TOTAL', sum(map(done, JOBS)), '/', sum(j[2] for j in JOBS))
