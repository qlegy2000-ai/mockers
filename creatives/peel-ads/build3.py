"""Batch 2 peel videos with THEMED music (music3.py). Reuses the retouched clip + end card
cached by build2.py (scratchpad peel2/work/<name>/). Usage: python3 build3.py <id|all>"""
import os, sys, subprocess
from build2 import V, WD, END  # noqa
here = os.path.dirname(os.path.abspath(__file__)); os.makedirs(f'{here}/out3', exist_ok=True)
THEME = {'same-shit_sw_black': 'xmas', 'illegal_sw_beetroot': 'crime', 'booooobs_sw_darkblue': 'spooky',
         'therapist_tee_blue': 'soap', 'process_tee_white': 'phone', 'send-help_tee_white': 'seduce',
         'comma-sutra_tee_black': 'sitar', 'friendly-wife_tee_black': 'wedding', 'try-me_sw_white': 'western',
         'must-be-ai_tee_red': 'robot'}
def build(v):
    name, src, R, CLIP = v[:4]; w = f'{WD}/{name}'; TOT = CLIP + END
    subprocess.run(['python3', f'{here}/music3.py', THEME[name], str(R), str(TOT), f'{w}/music3.wav'], check=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{w}/clip.mp4', '-i', f'{w}/end.mp4', '-i', f'{w}/music3.wav',
        '-filter_complex', '[0:v][1:v]concat=n=2:v=1:a=0[v]', '-map', '[v]', '-map', '2:a', '-c:v', 'libx264', '-crf', '19',
        '-preset', 'slow', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-t', str(TOT), '-movflags', '+faststart',
        f'{here}/out3/{name}.mp4'], check=True)
    print('done', name, THEME[name], flush=True)
if __name__ == '__main__':
    for v in V:
        if sys.argv[1] in ('all', v[0]): build(v)
