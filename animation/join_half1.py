# Joins the first half of the film on the PC.   python join_half1.py redo | join <minutes> | check
import json, os, subprocess, sys, time
H = 'C:/claude folder/volt_render/'; D = H + 'w/proj/demo/'; C2 = H + 'n2/w/proj/demo/ch2/'; K = H + 'half1/'; X = ['-v', 'error', '-y']
if sys.argv[1] == 'redo':                      # four older shots again, captions now match the recorded voice
    s = open(D + 'ch1post.py', encoding='utf-8').read()
    a = s.index('K=[(1.4,3.05'); b = s.index('\n', a)
    s = s[:a] + "K=[(1.4,2.6,\"You're late.\"),(3.45,5.2,'And she signs for the parcel.')],L=[(.05,2.8,'Inside is one pair of rubber boots.'),(2.9,3.9,'Your size.')],M=[])" + s[b:]
    s = s.replace("O+s+'.mp4'", "O+s+'_v.mp4'"); open(D + 'ch1post_v.py', 'w', encoding='utf-8').write(s)
    s = open(D + 'cpost2.py', encoding='utf-8').read(); q = "(.2,2.25,'The army threw everything at it.'),"
    assert s.count(q) == 1; s = s.replace(q, '').replace("O+s+'.mp4'", "O+s+'_v.mp4'"); open(D + 'cpost2_v.py', 'w', encoding='utf-8').write(s)
    env = dict(os.environ, FG='fg16', PD='p', PYTHONIOENCODING='utf-8'); t = time.time()
    P = [(n, z, subprocess.Popen([sys.executable, D + n + '.py', z], cwd=D, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)) for n, z in (('ch1post_v', 'K'), ('ch1post_v', 'L'), ('ch1post_v', 'M'), ('cpost2_v', 'B'))]
    for n, z, p in P: o = p.communicate()[0]; print(n, z, p.returncode, o[-300:].strip(), round(time.time() - t), 's', flush=True)
    sys.exit()
import cv2, numpy as np
J = json.load(open(K + 'pk/list.json')); T = J['T']
def path(g, s):
    if g == 'ch2': return C2 + ('f17/SD2.mp4' if s == 'SD' else 'f16/%s.mp4' % s)
    return D + g + '/' + s + ('_v' if (g, s) in (('ch1', 'K'), ('ch1', 'L'), ('ch1', 'M'), ('cold2', 'B')) else '') + '.mp4'
LHX, LHY = (0, 1.0, 4.55, 5.1, 7.05, 7.6, 10.85), (0, 1.0, 2.5, 3.05, 4.95, 5.5, 10.8)
ez = lambda u: (lambda x: x * x * (3 - 2 * x))(min(1, max(0, u)))
G = [E for E in J['E']]; SEG = [G[i:i + 13] for i in range(0, len(G), 13)]
_im = {}
def ov(fr, t):
    for n, a, b, x, y, m in J['O']:
        if a <= t < b:
            if n not in _im: p = cv2.imread(K + 'pk/' + n, -1).astype(np.float32); p[..., 3] /= 255; _im[n] = p
            p = _im[n]; h, w = p.shape[:2]
            if m == 'cap': u = min(1, (t - a) / .12); al = ez(u) * (1 - ez((t - b + .07) / .07)); y += int(round(12 * (1 - ez(u))))
            elif m == 'hud': al = ez((t - a) / .15) * (1 - ez((t - b + .1) / .1))
            else: al = 1.
            if al <= 0: continue
            y1 = min(1080, y + h); r = fr[y:y1, x:x + w].astype(np.float32); A = p[:y1 - y, :, 3:] * al; fr[y:y1, x:x + w] = (r * (1 - A) + p[:y1 - y, :, :3] * A).round().astype(np.uint8)
    return fr
def seg(i):
    out = K + 's%02d.mp4' % i; n = sum(e[3] - e[2] for e in SEG[i])
    e = subprocess.Popen(['ffmpeg', *X, '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '1920x1080', '-r', '24', '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-g', '48', '-threads', '3', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-video_track_timescale', '24000', K + 'tmp%02d.mp4' % i], stdin=subprocess.PIPE)
    for g, s, a, b, t0 in SEG[i]:
        c = cv2.VideoCapture(path(g, s)); k = w = 0
        while k < b:
            ok, f = c.read()
            assert ok, (g, s, k, b)
            if s == 'LH':          # each letter lands as its age is said
                while w < b and round(float(np.interp(w / 24, LHX, LHY)) * 24) <= k: e.stdin.write(ov(f.copy(), (t0 + w) / 24).tobytes()); w += 1
            elif k >= a: e.stdin.write(ov(f, (t0 + k - a) / 24).tobytes())
            k += 1
        c.release()
    e.stdin.close(); assert e.wait() == 0; os.replace(K + 'tmp%02d.mp4' % i, out); return n
if sys.argv[1] == 'seg': print('part', sys.argv[2], seg(int(sys.argv[2])), 'frames'); sys.exit()
if sys.argv[1] == 'join':
    t0 = time.time(); lim = float(sys.argv[2]) * 60; run = []; todo = [i for i in range(len(SEG)) if not os.path.exists(K + 's%02d.mp4' % i)]; bad = 0
    miss = [path(*e[:2]) for e in G if not os.path.exists(path(*e[:2]))]; assert not miss, miss
    while todo or run:
        while todo and len(run) < 2 and time.time() - t0 < lim - 150: run.append(subprocess.Popen([sys.executable, __file__, 'seg', str(todo.pop(0))]))
        if not run: break
        time.sleep(1); bad += sum(p.poll() not in (None, 0) for p in run); run = [p for p in run if p.poll() is None]
    left = [i for i in range(len(SEG)) if not os.path.exists(K + 's%02d.mp4' % i)]; print('parts left', left, 'failed', bad, round(time.time() - t0), 's')
    if left: sys.exit()
    open(K + 'l.txt', 'w').write(''.join("file 's%02d.mp4'\n" % i for i in range(len(SEG))))
    F = H + 'VOLT_first_half.mp4'; r = subprocess.call(['ffmpeg', *X, '-f', 'concat', '-safe', '0', '-i', K + 'l.txt', '-i', K + 'half1.m4a', '-map', '0:v', '-map', '1:a', '-c', 'copy', '-movflags', '+faststart', F]); print('joined', r)
    print(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_type,nb_frames,duration,width,height:format=size', '-of', 'csv=p=0', F], capture_output=True, text=True).stdout, 'should be', T, 'frames')
