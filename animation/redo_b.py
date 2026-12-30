# frames 0-55 of the explosion shot with the right caption, in four parts, then joined to the original from frame 56
import os, subprocess, sys, time
H = 'C:/claude folder/volt_render/'; D = H + 'w/proj/demo/'; O = D + 'cold2/'
if len(sys.argv) > 1:
    k = int(sys.argv[1]); sys.argv = ['x']; os.chdir(D); sys.path.insert(0, D); os.environ.update(FG='fg16', PD='p')
    import cv2; cv2.setNumThreads(2); import cpost2_v as P
    os.makedirs(O + 'bv', exist_ok=True)
    for f in range(k, 56, 4):
        q = O + 'bv/%04d.png' % f
        if not os.path.exists(q): cv2.imwrite(O + 'bv/t%d.png' % k, P.fin(P.frame('B', f), f)); os.replace(O + 'bv/t%d.png' % k, q)
    sys.exit()
t = time.time(); R = [subprocess.Popen([sys.executable, __file__, str(k)]) for k in range(4)]
while any(p.poll() is None for p in R):
    time.sleep(1)
    if time.time() - t > 500: [p.kill() for p in R]
n = len([x for x in os.listdir(O + 'bv') if x[0] == '0']); print(n, 'of 56', round(time.time() - t), 's')
if n == 56:
    print(subprocess.call(['ffmpeg', '-v', 'error', '-y', '-framerate', '24', '-i', O + 'bv/%04d.png', '-i', O + 'B.mp4', '-filter_complex', '[0]format=yuv444p,setsar=1[a];[1]trim=start_frame=56,setpts=PTS-STARTPTS,format=yuv444p,setsar=1[b];[a][b]concat=n=2:v=1', '-r', '24', '-c:v', 'libx264', '-crf', '10', '-preset', 'veryfast', O + 'B_v.mp4']))
    print(subprocess.run(['ffprobe', '-v', 'error', '-count_frames', '-show_entries', 'stream=nb_read_frames', '-of', 'csv=p=0', O + 'B_v.mp4'], capture_output=True, text=True).stdout)
