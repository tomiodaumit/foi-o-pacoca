"""Generic layered-puppet head builder for the human cast (2026-12-14). Same method as kit_pac.py:
cut 12 mouthless heads + 9 mouths from green Canva sheets, put every mouth on every head (only the mouth
changes), write talk frames + contact sheet. Human noses are skin-coloured outlined shapes, so the nose is
found as an enclosed skin-coloured region in the middle of the face.
usage: python3 kit_char.py mae      (config in CHARS below)
Out: public/kit3/<c>_head_<i>.png, <c>_mouth_<V>.png, <c>_meta.json, public/kit2/talk_<c>3h_<expr>_<V>.png, out/<c>_contact.png"""
import json, os, sys, numpy as np
from PIL import Image
from scipy import ndimage as ndi
from kit3_cut import key, parts
from kit_pac_lib import over, resize

S = 'public/kit3/src/'; K3 = 'public/kit3/'; K2 = 'public/kit2/'
EXPR = ['neutral', 'happy', 'scared', 'suspicious', 'sad', 'determined', 'angry', 'shocked', 'smug', 'embarrassed', 'unimpressed', 'excited']
VIS = 'ABCDEFGHX'
CHARS = {
    # heads: Canva MAHdq0ulK8k, mouths: MAHdq9RlLDE (no lips), reference MAHdqs0KIgk
    'mae': dict(heads='mae_heads_all.png', mouths='mae_mouths.png', mouth_w=1.9, mouth_dy=1.1, patch_erode=3, thicken=1,   # heads = Canva MAHd1zNtyhY: her ORIGINAL 12 heads redrawn with thin lines (user 2026-12-15), x1.031
                expr=EXPR + ['blink', 'look_right', 'look_left', 'look_down'], rows=5),   # + derived from her neutral (mae_heads3d.png);
                # Canva heads 2 MAHd1O_EaSI not used: different skin/eyes/no nose (use scared / happy / suspicious instead)
    'mae2': dict(heads='mae2_heads_all.png', mouths='mae_mouths.png', mouth_w=1.9, mouth_dy=1.1, patch_erode=3, thicken=0, nose_min=20,   # her new nose is a tiny circle
                 expr=['neutral', 'smug', 'determined', 'scared', 'embarrassed', 'angry', 'happy', 'suspicious',
                       'blink', 'look_right', 'look_left', 'look_down'], rows=4),
    # new-style Cláudia (user 2026-12-15: old head lines too thick): Canva MAHd12AK89k (thin lines, matches her new
    # bodies) + blink/gaze derived from its neutral head (mae2_heads3d.png). Bodies: kit_char_body 'mae2'.
    # heads MAHdtNqyTLo (mustache kept, no mouth), mouths MAHdtDUbDME (outlined skin patches: erode them away),
    # ref MAHdtFADiXg. Lines come out 4 px -> grow the head outlines by 1 px to match Paçoca's 6 px.
    # rotating cast (light puppet): 4 heads (2x2), shared mouth sheet. Dirce: ref MAHdtYYabD4, heads MAHdtbtMPTM
    # dirce heads_all = old + MAHdzLQBVH8 (x1.066)
    'dirce': dict(heads='dirce_heads_all.png', mouths='mae_mouths.png', mouth_w=1.9, mouth_dy=1.1, patch_erode=3,
                  thicken=1, head_thicken=1, expr=['neutral', 'suspicious', 'shocked', 'smug', 'blink', 'look_right', 'whisper', 'furious',
                       'reading', 'at_left', 'eyes_up', 'at_right'], rows=6),   # last 4 derived (dirce_heads3d.png)
    # Neide: ref MAHdtaIYc-M, heads MAHdtXAVsMM (outlines already 6 px)
    # neide heads_all = old + neide_heads2d.png: blink/gaze heads DERIVED from her neutral head by tools/derive_eyes.py
    # (the Canva extra heads MAHdzLVQ1es had different eyes: user "they don't match")
    'neide': dict(heads='neide_heads_all.png', mouths='mae_mouths.png', mouth_w=1.9, mouth_dy=1.1, patch_erode=3,
                  thicken=1, expr=['neutral', 'suspicious', 'shocked', 'smug', 'blink', 'look_left', 'innocent', 'look_right'], rows=4),
    # Jurandir (Ep. 3 flanelinha): whole drawings only (tools/whole_puppet.py), Canva MAHd_USCWJw + MAHd_T2S2Ys, ref MAHd_GkB8DQ opt 2;
    # mouthless, grey stubble round the mouth area: the mouth goes on the stubble below his nose
    # Seu Nonato (posting nº 10): whole drawings only (MAHeFvET-94, sitting); grey stubble like Jurandir's
    'nonato': dict(mouths='marcao_mouths.png', mouth_w=3.0, mouth_dy=1.1, patch_erode=16, thicken=1, head_thicken=0, head_frac=0.36, nose_close=3, nose_min=150,
                   expr=['neutral'], rows=1),
    'jurandir': dict(mouths='marcao_mouths.png', mouth_w=1.9, mouth_dy=0.42, stubble=True, patch_erode=16, thicken=1, head_thicken=0, head_frac=0.36, nose_close=3, nose_min=150,
                     expr=['neutral'], rows=1),
    # Seu Biscoito (posting nº 11, beach vendor): whole drawings only, Canva MAHeFynqMiM + MAHeFyXO2z4 (design MAHeF4uDmi0 opt 1); grey moustache like Marcão
    'biscoito': dict(mouths='marcao_mouths.png', mouth_w=2.4, mouth_dy=0.45, patch_erode=16, thicken=1, head_thicken=0, mustache=True, mustache_grey=True,
                     expr=['neutral'], rows=1),
    # Jorge: ref MAHdtWs5Sb8, heads MAHdtT6XIik: mouth goes in the bare patch inside the goatee, goatee in front
    'jorge': dict(heads='jorge_heads.png', mouths='marcao_mouths.png', mouth_w=1.9, mouth_dy=1.1, patch_erode=16,
                  thicken=1, head_thicken=1, goatee=True, nose_pick='top', expr=['neutral', 'offended', 'shocked', 'smug'], rows=2),
    # Bia: ref MAHdtaGAWz4, heads MAHdtm8PHd8 (long hair)
    'bia': dict(heads='bia_heads.png', mouths='mae_mouths.png', mouth_w=1.9, mouth_dy=1.1, patch_erode=3,
                thicken=1, nose_pick='top', expr=['bored', 'suspicious', 'shocked', 'smug'], rows=2),
    # Bia ADULT (22, 2026-12-14): ref MAHdvDE6jwU, heads MAHdvWCRozo (long curly brown-to-pink hair, mouthless)
    'bia2': dict(heads='bia2_heads_all.png',  # MAHdvWCRozo + MAHdyz5LzuQ stacked
                 mouths='mae_mouths.png', mouth_w=1.9, mouth_dy=1.1, patch_erode=3,
                 thicken=1, nose_pick='top', expr=['bored', 'suspicious', 'shocked', 'smug', 'blink', 'reading', 'look_right', 'annoyed'], rows=4),
    # Davi: ref MAHdtvFzsEo, heads MAHdtjq62Xo
    'davi': dict(heads='davi_heads.png', mouths='mae_mouths.png', mouth_w=1.9, mouth_dy=1.1, patch_erode=3,
                 thicken=1, head_thicken=1, expr=['innocent', 'suspicious', 'shocked', 'smug'], rows=2),
    # Davi ADULT (19, user-approved 2026-12-14): ref MAHdvBNuU8k, heads MAHdvCLqT2c (thin moustache + stubble)
    # thin moustache: the 'mustache' blob finder grabbed too much and hid the mouth (user 2026-12-14: "he has no mouth"),
    # so the mouth is simply drawn under the moustache line
    'davi2': dict(heads='davi2_heads_all.png',  # MAHdvCLqT2c + MAHdy7-enCg + MAHd4yJzv0M (x0.546) stacked
                  mouths='mae_mouths.png', mouth_w=1.8, mouth_dy=1.3, patch_erode=3,
                  thicken=1, head_thicken=1, expr=['innocent', 'suspicious', 'shocked', 'smug', 'blink', 'look_left', 'calm', 'nervous', 'pleading', 'devastated', 'pleading_l', 'innocent_l'], rows=6),   # _l: pupils moved level-left to look at Cláudia (derive_eyes at_left --hull)
    'marcao': dict(heads='marcao_heads_all.png', expr=EXPR + ['blink', 'look_left', 'look_right', 'look_down'], rows=5,  # + derived from his neutral (marcao_heads3d.png, Ep. 11)
                    mouths='marcao_mouths.png', mouth_w=1.9, mouth_dy=0.45, patch_erode=16,
                   thicken=1, head_thicken=1, mustache=True),
}


def nose(h, pick='centre', min_area=150, close=0):
    """enclosed skin-coloured blob, centred, in the lower middle of the face (not the eyes: they are white)"""
    H, W = h.shape[:2]
    dark = (h[..., :3].max(2) < 70) & (h[..., 3] > 200)
    if close: dark = ndi.binary_closing(dark, iterations=close)     # Jurandir: his nose outline has gaps
    holes = ndi.binary_fill_holes(dark) & ~dark
    c = h[..., :3]
    skin = (c[..., 0] > (170 if close else 180)) & (c[..., 0] - c[..., 2] > 25) & (c.min(2) < 230)
    lab, k = ndi.label(holes & skin)
    best = None
    for i in range(1, k + 1):
        ys, xs = np.nonzero(lab == i); a = len(ys)
        if a < min_area or a > 0.02 * H * W: continue
        cx, cy = xs.mean(), ys.mean()
        if abs(cx - W / 2) > 0.12 * W or not (0.45 * H < cy < 0.8 * H): continue
        cand = (cx, ys.min(), ys.max(), xs.max() - xs.min() + 1)
        if best is None: best = cand
        elif pick == 'top' and cand[1] < best[1]: best = cand          # Jorge: the bare patch in the goatee is lower
        elif pick == 'centre' and abs(cx - W / 2) < abs(best[0] - W / 2): best = cand
    assert best, 'nose not found'
    # include the outline: grow by the line thickness
    return best[0], best[1] - 3, best[2] + 3, best[3] + 6


def mouth_ink(c, erode):
    patch = ndi.binary_fill_holes(c[..., 3] > 128)
    inner = ndi.binary_erosion(patch, iterations=erode)
    skin = np.median(c[inner & (c[..., 3] > 250)][:, :3], 0)
    dist = np.sqrt(((c[..., :3] - skin) ** 2).sum(2))
    ink = np.clip((dist - 30) / 30, 0, 1) * inner
    core = ink > 0.5; lab, k = ndi.label(core)
    sz = ndi.sum(core, lab, range(1, k + 1)); ink *= np.isin(lab, [j + 1 for j in range(k) if sz[j] > 40])
    solid = ndi.binary_fill_holes(ndi.binary_closing(ink > 0.5, iterations=2))
    alpha = np.maximum(ink, ndi.binary_erosion(solid, iterations=1).astype(np.float32))
    m = c.copy(); m[..., 3] = alpha * 255
    ys, xs = np.nonzero(alpha > 0.3)
    return m[ys.min() - 3:ys.max() + 4, xs.min() - 3:xs.max() + 4]


def thicken(ms, px):
    """after scaling down, grow the dark mouth lines back to the head's line weight"""
    if px <= 0: return ms
    d = (ms[..., :3].max(2) < 80) & (ms[..., 3] > 128)
    g = ndi.binary_dilation(d, iterations=px) & ~d
    out = ms.copy(); out[g, :3] = (25, 15, 12); out[g, 3] = 255
    return out


def mustache(h, nbot, nx, grey=False):
    """the big dark blob right under the nose (grey=True: a grey moustache, Seu Biscoito)"""
    H, W = h.shape[:2]
    c = h[..., :3]
    d = ((c.max(2) < 70) if not grey else ((c.max(2) - c.min(2) < 25) & (c.max(2) > 60) & (c.max(2) < 150))) & (h[..., 3] > 200)
    solid = ndi.binary_opening(d, iterations=3)
    lab, k = ndi.label(solid); best = None
    for i in range(1, k + 1):
        ys, xs = np.nonzero(lab == i)
        if ys.max() < nbot + 5 or ys.min() > nbot + 40 or abs(xs.mean() - nx) > 0.15 * W: continue
        if best is None or len(ys) > best[0]: best = (len(ys), i, ys.max())
    assert best, 'mustache not found'
    m = ndi.binary_dilation(lab == best[1], iterations=3) & (h[..., 3] > 0)
    return m, best[2]


def goatee(h, nbot, nx):
    """grey beard ring under the nose and the bare skin patch inside it"""
    c = h[..., :3]; W = h.shape[1]
    grey = (c.max(2) - c.min(2) < 30) & (c.max(2) > 70) & (c.max(2) < 180) & (h[..., 3] > 200)
    lab, k = ndi.label(ndi.binary_closing(grey, iterations=2)); best = None
    for i in range(1, k + 1):
        ys, xs = np.nonzero(lab == i)
        if ys.min() < nbot - 15 or abs(xs.mean() - nx) > 0.15 * W: continue
        if best is None or len(ys) > best[0]: best = (len(ys), i)
    assert best, 'goatee not found'
    g = lab == best[1]
    patch = ndi.binary_fill_holes(g) & ~g
    patch = ndi.binary_opening(patch, iterations=2)
    pl, pk = ndi.label(patch); sz = ndi.sum(patch, pl, range(1, pk + 1)); patch = pl == (1 + int(np.argmax(sz)))
    ys, xs = np.nonzero(patch)
    beard = ndi.binary_dilation(g, iterations=2) & ~patch
    # the beard's dark outline belongs to it too
    dark = (c.max(2) < 70) & (h[..., 3] > 200)
    beard |= dark & ndi.binary_dilation(g, iterations=5) & ~ndi.binary_erosion(patch, iterations=1)
    return beard, (ys.min() + ys.max()) / 2, xs.max() - xs.min()


def thicken_lines(h, px):
    d = (h[..., :3].max(2) < 70) & (h[..., 3] > 200)
    g = ndi.binary_dilation(d, iterations=px) & ~d & (h[..., 3] > 128)
    out = h.copy(); out[g, :3] = (20, 14, 12); return out


def match_skin(h, target_s):
    """recolour skin-tone pixels (orange hue, mid saturation, bright) so their median saturation is target_s;
    shading is kept (saturation scaled), shirt/scrunchie/hair/nose are outside the mask"""
    import cv2
    a = h[..., 3] > 0
    rgb = np.ascontiguousarray(h[..., :3].clip(0, 255).astype(np.uint8))
    hsv = cv2.cvtColor(rgb, cv2.COLOR_RGB2HSV).astype(float)
    m = a & (hsv[..., 0] >= 5) & (hsv[..., 0] <= 20) & (hsv[..., 1] > 30) & (hsv[..., 1] < 175) & (hsv[..., 2] > 170)
    if m.sum() < 50: return h
    k = target_s / np.median(hsv[..., 1][m])
    hsv[..., 1][m] = (hsv[..., 1][m] * k).clip(0, 255)
    out = h.copy()
    out[..., :3][m] = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2RGB)[m]
    return out


def thin_lines(h, px):
    """make a head's black outlines thinner (by ~px on each side) without losing thin lines: only near-neutral
    black counts as line (not dark-brown hair); a line keeps its core (distance > px) plus a 1-px skeleton, so
    eyes and brows survive; the trimmed edge takes the colour next to it, or goes transparent at the outside"""
    import cv2
    from skimage.morphology import skeletonize
    c = h[..., :3]; d = (c.max(2) < 70) & (c.max(2) - c.min(2) < 30) & (h[..., 3] > 200)
    dist = ndi.distance_transform_edt(d)
    keep = (dist > px) | ndi.binary_dilation(skeletonize(d), iterations=1)
    keep &= d
    gone = d & ~keep
    out = h.copy()
    rgb = np.ascontiguousarray(c.clip(0, 255).astype(np.uint8))
    rgb = cv2.inpaint(rgb, (gone | (h[..., 3] < 128)).astype(np.uint8) * 255, 4, cv2.INPAINT_TELEA)
    out[gone, :3] = rgb[gone]
    outside = ndi.binary_dilation(h[..., 3] < 128, iterations=px + 2)
    trim = gone & outside & ~ndi.binary_dilation(keep & ~outside, iterations=0)
    out[trim, 3] = 0
    return out


def build(name):
    cf = CHARS[name]
    ex = list(cf.get('expr', EXPR))
    heads = parts(key(S + cf['heads']), len(ex), rows=cf.get('rows', 3)); assert len(heads) == len(ex)
    if cf.get('caramel'):
        # Davi's clue: a caramel smear at the corner of his mouth, as an extra expression '<base>_caramel'
        import cv2
        hc = heads[ex.index(cf['caramel'])].copy()
        nx_, nt_, nb_, nw_ = nose(hc, cf.get('nose_pick', 'centre'), cf.get('nose_min', 150))
        cx_, cy_ = int(nx_ + 1.05 * nw_), int(nb_ + 1.25 * (nb_ - nt_))
        rgb = np.ascontiguousarray(hc[..., :3]).astype(np.uint8)
        pts = np.array([[cx_ - 10, cy_ - 6], [cx_ + 12, cy_ - 9], [cx_ + 16, cy_ + 4], [cx_ + 6, cy_ + 20], [cx_ + 1, cy_ + 9], [cx_ - 9, cy_ + 5]], np.int32)
        cv2.fillPoly(rgb, [pts], (196, 118, 38), cv2.LINE_AA)                 # caramel
        cv2.polylines(rgb, [pts], True, (40, 22, 10), 4, cv2.LINE_AA)           # outline like the rest of the art
        cv2.ellipse(rgb, (cx_ + 3, cy_ - 3), (4, 2), 20, 0, 360, (250, 215, 150), -1, cv2.LINE_AA)   # shine
        hc[..., :3] = rgb
        heads.append(hc); ex.append(cf['caramel'] + '_caramel')
    if cf.get('head_thicken'): heads = [thicken_lines(h, cf['head_thicken']) for h in heads]
    if cf.get('skin_sat'): heads = [match_skin(h, cf['skin_sat']) for h in heads]
    mouths = [mouth_ink(c, cf['patch_erode']) for c in parts(key(S + cf['mouths']), 9, rows=3)]
    for v, m in zip(VIS, mouths):
        Image.fromarray(m.clip(0, 255).astype(np.uint8)).save(f'{K3}{name}_mouth_{v}.png')
    lineA = mouths[0].shape[1] - 6
    meta, rows = {}, []
    for i, (e, h) in enumerate(zip(ex, heads)):
        Image.fromarray(h.clip(0, 255).astype(np.uint8)).save(f'{K3}{name}_head_{i}.png')
        try:
            nx, ntop, nbot, nw = nose(h, cf.get('nose_pick', 'centre'), cf.get('nose_min', 150))
            last_nose = (nx, ntop, nbot, nw)
        except AssertionError:      # an open nose outline (e.g. Cláudia's starry 'excited'): same layout as the head before
            nx, ntop, nbot, nw = last_nose
        sc = cf['mouth_w'] * nw / lineA
        cy = nbot + cf['mouth_dy'] * (nbot - ntop)
        must = None
        if cf.get('goatee'):
            must, pcy, pw = goatee(h, nbot, nx)
            cy = pcy; sc = 0.8 * pw / lineA                     # mouth sized to the bare patch, beard drawn in front
        if cf.get('mustache'):
            must, mb = mustache(h, nbot, nx)
            cy = mb + cf['mouth_dy'] * (nbot - ntop)            # mouth line just under the mustache
        col = (h[:, int(nx), :3].max(1) < 70) & (h[:, int(nx), 3] > 200)
        chin = int(cy) + 4 + int(np.argmax(col[int(cy) + 4:]))
        hx = np.nonzero((h[..., 3] > 128).any(0))[0]; hy_top = int(np.nonzero((h[..., 3] > 128).any(1))[0].min())
        meta[e] = dict(nose=[round(float(nx)), int(ntop), int(nbot), int(nw)], scale=round(float(sc), 3), chin=chin, headw=int(hx.max() - hx.min()), top=hy_top)
        if cf.get('head_thin'): h = thin_lines(h, cf['head_thin'])   # after the nose/chin are measured on the original lines
        if cf.get('neck_clean'):   # the head's neck below the chin becomes one flat body-skin tone: no neck lines, no seam
            hh = h.copy(); below = np.zeros(hh.shape[:2], bool); below[chin + cf['neck_clean']:] = True
            m = below & (hh[..., 3] > 0); hh[m, :3] = cf['neck_tone']; h = hh
        row = []
        for v, m in zip(VIS, mouths):
            ms = resize(m, sc)
            y = round(cy - ms.shape[0] / 2) if v in 'AX' else round(cy - ms.shape[0] * 0.28)
            room = chin - 8 - y
            if ms.shape[0] > room:
                ms = resize(m, sc * room / ms.shape[0]); y = round(cy - ms.shape[0] * 0.28)
            ms = thicken(ms, cf.get('thicken', 0))
            f = h.copy(); over(f, ms, round(nx - ms.shape[1] / 2), y)
            if must is not None: f[must] = h[must]             # mustache stays in front of the mouth
            Image.fromarray(f.clip(0, 255).astype(np.uint8)).save(f'{K2}talk_{name}3h_{e}_{v}.png')
            row.append(f)
        rows.append(row)
    json.dump(meta, open(f'{K3}{name}_meta.json', 'w'), indent=1)
    cw = 150; sheet = Image.new('RGBA', (cw * 9, cw * len(rows)))
    for r, row in enumerate(rows):
        for k, f in enumerate(row):
            im = Image.fromarray(f.clip(0, 255).astype(np.uint8)); im.thumbnail((cw, cw), Image.LANCZOS)
            bg = Image.new('RGBA', (cw, cw), (128, 128, 128, 255)); bg.alpha_composite(im, ((cw - im.width) // 2, (cw - im.height) // 2))
            sheet.paste(bg, (k * cw, r * cw))
    sheet.convert('RGB').save(f'out/{name}_contact.png')
    print('ok', name, meta[ex[0]])


if __name__ == '__main__':
    os.makedirs('out', exist_ok=True)
    build(sys.argv[1])
