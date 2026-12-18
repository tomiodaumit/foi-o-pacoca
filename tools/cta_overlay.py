"""End-of-episode follow reminder ("Segue o Paçoca!" / "Se inscreve no Paçoca!").

Draws a pill-shaped badge in the show's brand look (yellow fill, dark-green outline, Lilita One,
green paw badge with a "+") and adds it as a short closing shot after a finished episode: Paçoca sitting on the sofa giving a\nthumbs up, the badge popping in above him.

  python3 tools/cta_overlay.py frames <variant> <width> <height> <outdir>   # RGBA PNG frames of the pop
  python3 tools/cta_overlay.py build <variant> <in.mp4> <out.mp4>    # episode + 2.2 s closing shot
  python3 tools/cta_overlay.py end <variant> <out.mp4>               # the closing shot alone
  python3 tools/cta_overlay.py base <width> <height> <out.png>        # the closing shot's still (sofa + Paçoca)
  python3 tools/cta_overlay.py preview <variant> <background.png> <out.png>

variant: segue (TikTok / Instagram / Facebook / Kwai) or inscreve (YouTube).
No platform logos, no time of day, no request for likes (Meta demotes like-bait).
"""
import math, os, subprocess, sys, json, shutil, tempfile
import cairocffi as cairo
from collections import namedtuple
Ext = namedtuple('Ext', 'x_bearing y_bearing width height x_advance y_advance')

TEXT = {'segue': 'Segue o Paçoca!', 'inscreve': 'Se inscreve no Paçoca!'}
FILL, LINE, GREEN, WHITE = (1, .824, .247), (.071, .231, .137), (.122, .627, .333), (1, 1, 1)
FPS = 30
POP = 0.40          # seconds for the pop-in
Y_FRAC = 0.33       # badge centre, fraction of frame height: above Paçoca on the sofa, clear of captions


def _paw(cr, cx, cy, s):
    cr.save(); cr.translate(cx, cy); cr.scale(s, s)
    cr.set_source_rgb(*WHITE)
    cr.save(); cr.translate(0, 0.22); cr.scale(0.42, 0.34); cr.arc(0, 0, 1, 0, 2 * math.pi); cr.restore(); cr.fill()
    for x, y, r in ((-0.42, -0.18, 0.15), (-0.15, -0.40, 0.16), (0.15, -0.40, 0.16), (0.42, -0.18, 0.15)):
        cr.save(); cr.translate(x, y); cr.scale(r, r * 1.2); cr.arc(0, 0, 1, 0, 2 * math.pi); cr.restore(); cr.fill()
    cr.restore()


def badge(variant, W, H, scale=1.0, alpha=1.0):
    """Full-frame transparent surface with the badge drawn at `scale` (pop) and `alpha`."""
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    cr = cairo.Context(surf)
    u = W / 1080.0                               # design units: 1080-wide frame
    fs = 74 * u
    cr.select_font_face('Lilita One', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    cr.set_font_size(fs)
    ext = Ext(*cr.text_extents(TEXT[variant]))
    icon_d = 118 * u
    pad, gap = 22 * u, 26 * u
    h = 150 * u
    w = pad + icon_d + gap + ext.x_advance + 46 * u
    if w > W * 0.86:                             # keep inside the safe area on narrow text
        k = W * 0.86 / w; fs *= k; w *= k; h *= k; icon_d *= k; pad *= k; gap *= k
        cr.set_font_size(fs); ext = Ext(*cr.text_extents(TEXT[variant]))
    cx, cy = W / 2, H * Y_FRAC
    cr.push_group()
    cr.translate(cx, cy); cr.scale(scale, scale); cr.translate(-w / 2, -h / 2)
    r = h / 2
    def pill(dx=0, dy=0):
        cr.new_path()
        cr.arc(r + dx, r + dy, r, math.pi / 2, 3 * math.pi / 2)
        cr.arc(w - r + dx, r + dy, r, -math.pi / 2, math.pi / 2)
        cr.close_path()
    pill(0, 9 * u); cr.set_source_rgba(0, 0, 0, 0.28); cr.fill()          # soft drop shadow
    pill(); cr.set_source_rgb(*FILL); cr.fill_preserve()
    cr.set_line_width(7 * u); cr.set_source_rgb(*LINE); cr.stroke()
    ix, iy = pad + icon_d / 2, h / 2                                     # paw badge
    cr.arc(ix, iy, icon_d / 2, 0, 2 * math.pi); cr.set_source_rgb(*GREEN); cr.fill_preserve()
    cr.set_line_width(6 * u); cr.set_source_rgb(*LINE); cr.stroke()
    _paw(cr, ix - 3 * u, iy + 2 * u, icon_d * 0.46)
    bx, by, br = ix + icon_d * 0.36, iy + icon_d * 0.34, icon_d * 0.19   # "+" bubble
    cr.arc(bx, by, br, 0, 2 * math.pi); cr.set_source_rgb(*FILL); cr.fill_preserve()
    cr.set_line_width(5 * u); cr.set_source_rgb(*LINE); cr.stroke()
    cr.set_line_width(br * 0.34); cr.set_line_cap(cairo.LINE_CAP_ROUND)
    cr.move_to(bx - br * 0.5, by); cr.line_to(bx + br * 0.5, by)
    cr.move_to(bx, by - br * 0.5); cr.line_to(bx, by + br * 0.5); cr.stroke()
    tx = pad + icon_d + gap                                              # text
    ty = h / 2 - (ext.y_bearing + ext.height / 2)
    cr.move_to(tx, ty); cr.text_path(TEXT[variant])
    cr.set_line_join(cairo.LINE_JOIN_ROUND)
    cr.set_source_rgb(*LINE); cr.fill()
    cr.pop_group_to_source(); cr.paint_with_alpha(alpha)
    return surf


def _ease(t):  # ease-out-back: overshoots a little, then settles
    c1 = 1.70158; c3 = c1 + 1
    return 1 + c3 * (t - 1) ** 3 + c1 * (t - 1) ** 2


def frames(variant, W, H, outdir):
    os.makedirs(outdir, exist_ok=True)
    n = int(round(POP * FPS))
    for i in range(n + 1):
        t = i / n
        badge(variant, W, H, 0.55 + 0.45 * _ease(t), min(1.0, t * 2.2)).write_to_png(f'{outdir}/f{i:03d}.png')
    return n + 1


def probe(path):
    o = subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries',
                                 'stream=width,height,r_frame_rate:format=duration', '-of', 'json', path])
    j = json.loads(o); s = j['streams'][0]
    num, den = map(int, s['r_frame_rate'].split('/'))
    return s['width'], s['height'], num / den, float(j['format']['duration'])


SET = 'public/kit3/src/set_sofa.png'
PAC = 'public/kit3/pacoca_thumbsup_key.png'      # Canva MAHeFktOVRM, keyed with tools/key_static.py
MUSIC = 'public/audio/music/music_pacoca.wav'
END_SECS = 2.2      # length of the closing shot
POP_AT = 0.25       # badge pops in this long after the cut


def base_frame(W, H, out):
    """Sofa set with Paçoca sitting on the middle cushion, thumbs up."""
    import cv2, numpy as np
    bg = cv2.resize(cv2.imread(SET), (W, H), interpolation=cv2.INTER_AREA)
    d = cv2.imread(PAC, cv2.IMREAD_UNCHANGED)
    h = int(H * 0.323); w = int(d.shape[1] * h / d.shape[0])
    d = cv2.resize(d, (w, h), interpolation=cv2.INTER_AREA)
    x, y = W // 2 - w // 2, int(H * 0.75) - h
    al = d[:, :, 3:] / 255.0
    roi = bg[y:y + h, x:x + w].astype(float)
    bg[y:y + h, x:x + w] = (roi * (1 - al) + d[:, :, :3] * al).astype(np.uint8)
    cv2.imwrite(out, bg)


def _rms(path, ss=None, t=None):
    a = ['ffmpeg', '-v', 'error']
    if ss is not None: a += ['-ss', str(ss)]
    a += ['-i', path]
    if t is not None: a += ['-t', str(t)]
    a += ['-ac', '1', '-ar', '16000', '-f', 's16le', '-']
    import numpy as np
    x = np.frombuffer(subprocess.check_output(a), np.int16).astype(float)
    return float(np.sqrt((x ** 2).mean())) if len(x) else 0.0


def endshot(variant, out, W=1080, H=1920, fps=30, moff=0.0, gain=0.55, tmp=None):
    """The closing shot alone (2.2 s): sofa + Paçoca thumbs up, badge pops in, music bed fades out."""
    own = tmp is None
    tmp = tmp or tempfile.mkdtemp()
    global FPS; FPS = round(fps)
    n = frames(variant, W, H, tmp)
    base_frame(W, H, f'{tmp}/base.png')
    D = END_SECS
    flt = (f"[1:v]setpts=PTS-STARTPTS+{POP_AT}/TB,format=rgba[pop];[2:v]format=rgba[hold];"
           f"[0:v][pop]overlay=0:0:eof_action=pass:enable='between(t,{POP_AT},{POP_AT + POP})'[a];"
           f"[a][hold]overlay=0:0:enable='gte(t,{POP_AT + POP})',format=yuv420p[v];"
           f"[3:a]volume={gain:.3f},afade=t=out:st={D - 0.6}:d=0.6,aformat=sample_rates=48000:channel_layouts=stereo[m];"
           f"[4:a]adelay={int(POP_AT * 1000)}|{int(POP_AT * 1000)},volume=0.5,aformat=sample_rates=48000:channel_layouts=stereo[c];"
           f"[m][c]amix=inputs=2:normalize=0[aud]")
    subprocess.run(['ffmpeg', '-y', '-v', 'error',
                    '-loop', '1', '-framerate', str(FPS), '-t', str(D), '-i', f'{tmp}/base.png',
                    '-framerate', str(FPS), '-i', f'{tmp}/f%03d.png',
                    '-loop', '1', '-framerate', str(FPS), '-t', str(D), '-i', f'{tmp}/f{n - 1:03d}.png',
                    '-ss', str(moff), '-t', str(D), '-i', MUSIC,
                    '-i', 'public/audio/click.wav',
                    '-filter_complex', flt, '-map', '[v]', '-map', '[aud]', '-t', str(D),
                    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-r', str(FPS),
                    '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-ac', '2', out], check=True)
    if own: shutil.rmtree(tmp)


def build(variant, src, dst):
    """Episode + a closing shot: Paçoca on the sofa, thumbs up, the follow badge popping in."""
    W, H, fps, dur = probe(src)
    tmp = tempfile.mkdtemp()
    # music bed continues where the episode's loop would be; level matched to the episode's last (wordless) second
    moff = dur % 60.0
    tail, raw = _rms(src, dur - 0.9, 0.8), _rms(MUSIC, moff, END_SECS)
    gain = min(0.6, max(0.4, tail / raw)) if raw > 0 else 0.4   # floor: a near-silent tail made it too quiet
    endshot(variant, f'{tmp}/end.mp4', W, H, FPS, moff, gain, tmp)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', src, '-i', f'{tmp}/end.mp4', '-filter_complex',
                    '[0:v]format=yuv420p,setsar=1[v0];[1:v]setsar=1[v1];'
                    '[0:a]aformat=sample_rates=48000:channel_layouts=stereo[a0];[1:a]anull[a1];'
                    '[v0][a0][v1][a1]concat=n=2:v=1:a=1[v][a]',
                    '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17',
                    '-r', str(FPS), '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k',
                    '-movflags', '+faststart', dst], check=True)
    shutil.rmtree(tmp)


def preview(variant, bg, out):
    src = cairo.ImageSurface.create_from_png(bg)
    W, H = src.get_width(), src.get_height()
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); cr = cairo.Context(surf)
    cr.set_source_surface(src); cr.paint()
    cr.set_source_surface(badge(variant, W, H)); cr.paint()
    surf.write_to_png(out)


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == 'frames':
        frames(a[1], int(a[2]), int(a[3]), a[4])
    elif a[0] == 'build':
        build(a[1], a[2], a[3])
    elif a[0] == 'end':
        endshot(a[1], a[2])
    elif a[0] == 'base':
        base_frame(int(a[1]), int(a[2]), a[3])
    elif a[0] == 'preview':
        preview(a[1], a[2], a[3])
