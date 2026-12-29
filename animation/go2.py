# Renders the new first-half scenes on this PC.   python go2.py test  |  python go2.py <minutes>
# Finished frames are skipped, so it can be stopped and started again.  Works only inside this folder.
import os, sys, glob, time, hashlib, zipfile, subprocess, urllib.request
H = os.path.dirname(os.path.abspath(__file__)).replace('\\', '/')
R = H + '/n2'
URL = 'https://raw.githubusercontent.com/adityaraajsingh2000-oss/Genki/46bc0c4e43c0e7824319cf93c24fb0a06e953b78/animation/volt_new_scenes_kit.zip'
SHA = '56220b864baf626a26e5e7bdf13fca1ae255a0cb29d843bac868012578083070'
B = sorted(glob.glob('C:/Program Files/Blender Foundation/Blender*/blender.exe'))[-1]
JOBS = [('ch2.py', 'A', 112), ('ch2.py', 'B', 196), ('ch2.py', 'C', 158), ('ch2.py', 'D', 74), ('ch2.py', 'E', 112), ('day.py', 'F', 89), ('day.py', 'G', 132), ('day.py', 'GB', 93), ('day.py', 'HB', 172), ('tea.py', 'IA', 119), ('tea.py', 'IB', 97), ('tea.py', 'IC', 111), ('tea.py', 'ID', 37), ('tea.py', 'IE', 88), ('doc.py', 'DA', 109), ('doc.py', 'DB', 73), ('doc.py', 'DC', 122), ('doc.py', 'DD', 57), ('doc.py', 'DE', 123), ('party.py', 'PA', 189), ('party.py', 'PB', 132), ('party.py', 'PC', 48), ('party.py', 'PD', 127), ('party.py', 'PE', 50), ('lesson.py', 'LA', 40), ('lesson.py', 'LB', 152), ('lesson.py', 'LC', 53), ('lesson.py', 'LD', 73), ('lesson.py', 'LE', 99), ('lesson.py', 'LF', 81), ('lesson.py', 'LG', 50), ('lesson.py', 'LH', 261), ('lesson.py', 'LI', 82), ('lesson.py', 'LJ', 214), ('lesson.py', 'LK', 125), ('lesson.py', 'LL', 83), ('lesson.py', 'LM', 85), ('lesson.py', 'LN', 161), ('lesson.py', 'LO', 105), ('lesson.py', 'LP', 185), ('lesson.py', 'LQ', 126), ('shop.py', 'SA', 35), ('shop.py', 'SB', 66), ('shop.py', 'SC', 164), ('shop.py', 'SD', 119), ('shop.py', 'SE', 57), ('shop.py', 'SF', 70), ('shop.py', 'SG', 145), ('shop.py', 'SI', 88), ('shop.py', 'SJ', 212), ('shop.py', 'SK', 56), ('shop.py', 'SL', 115), ('shop.py', 'SM', 41), ('town.py', 'RA', 79), ('town.py', 'RB', 67), ('town.py', 'RC', 102), ('town.py', 'RD', 59), ('town.py', 'RE', 84), ('town.py', 'RF', 60), ('town.py', 'RG', 62), ('town.py', 'VA', 66), ('town.py', 'VB', 53), ('town.py', 'VC', 51), ('town.py', 'VD', 46), ('town.py', 'VE', 137), ('town.py', 'VF', 99), ('town.py', 'VG', 37), ('gym.py', 'MA', 115), ('gym.py', 'MB', 113), ('gym.py', 'MC', 94), ('gym.py', 'MD', 93), ('gym.py', 'ME', 80), ('gym.py', 'MF', 80), ('gym.py', 'MG', 71), ('gym.py', 'MH', 43), ('gym.py', 'MI', 74), ('day.py', 'H', 164)]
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
if test and len(sys.argv) > 2: JOBS = [j for j in JOBS if j[1] in sys.argv[2].split(',')]
END = time.time() + (540 if test else 60 * float(sys.argv[1]))
F16 = R + '/w/proj/demo/ch2/f16/'
clip = lambda j: F16 + j[1] + '.mp4'
done = lambda j: j[2] if os.path.exists(clip(j)) else sum(os.path.getsize(p) > 1000 for p in glob.glob(F16 + j[1] + '/*.png'))
def pack(j):
    """a finished scene becomes one very high quality clip; its big picture files go only after the clip is counted and complete"""
    fr = sorted(glob.glob(F16 + j[1] + '/*.png')); tmp = F16 + j[1] + '.part.mp4'
    if len(fr) != j[2] or os.path.basename(fr[0]) != '0000.png': return print(j[1], 'frames missing, kept as pictures', len(fr), flush=True)
    r = subprocess.call(['ffmpeg', '-v', 'error', '-y', '-framerate', '24', '-i', F16 + j[1] + '/%04d.png', '-c:v', 'libx264', '-crf', '8', '-preset', 'medium', '-pix_fmt', 'yuv444p', tmp])
    if r: return print(j[1], 'clip failed, kept as pictures', flush=True)
    n = subprocess.run(['ffprobe', '-v', 'error', '-count_frames', '-select_streams', 'v', '-show_entries', 'stream=nb_read_frames', '-of', 'csv=p=0', tmp], capture_output=True, text=True).stdout.strip().strip(',')
    if n != str(j[2]): return print(j[1], 'clip has', n, 'frames, kept as pictures', flush=True)
    os.replace(tmp, clip(j))
    for p in fr: os.remove(p)
if not test and len(sys.argv) > 2: JOBS = [j for j in JOBS if j[1] in sys.argv[2].split(',')]
for j in JOBS:
    left = END - time.time()
    if left < 45: break
    if not test and done(j) >= j[2]:
        if not os.path.exists(clip(j)): pack(j)
        continue
    t = time.time(); a = done(j); m = str(j[2] // 2)
    log = open('%s/log_%s.txt' % (R, j[1]), 'a')
    p = subprocess.Popen([B, '-b', '--factory-startup', '--python-exit-code', '1', '--python', R + '/wrap.py', '--', j[0], j[1], m if test else '0', m if test else '999', '1', '100', '16', 'test' if test else 'f16'], stdout=log, stderr=log)
    try: r = p.wait(timeout=left)
    except subprocess.TimeoutExpired: p.kill(); p.wait(); r = 'time'
    if not test and done(j) >= j[2]: pack(j)
    print(j[1], 'test' if test else '%d / %d' % (done(j), j[2]), 'ok' if r == 0 else r, '%d s' % (time.time() - t), flush=True)
print('TOTAL', sum(map(done, JOBS)), '/', sum(j[2] for j in JOBS))
