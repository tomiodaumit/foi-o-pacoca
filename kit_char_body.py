"""Human cast, step 2 (2026-12-14): heads on headless bodies (kit_char.py first).
Layers: whole body (its neck skin fills the collar V) -> head (neck stub's bottom outline cut off) -> the body's
collar band again, minus the body's neck and its outline, so the collar overlaps the head's neck: no seam line.
Scale/placement from the character's reference sheet (front view): ref head width and ref "head top -> shirt top"
distance, converted with the body sheet's scale (shirt top -> feet, standing pose vs reference).
usage: python3 kit_char_body.py mae [--all]
Out: public/kit2/talk_<c>3f<p>_<expr>_<V>.png (--all), out/<c>_body_contact.png"""
import json, sys, numpy as np
from PIL import Image
from scipy import ndimage as ndi
from kit3_cut import key, parts
from kit_pac_lib import over, resize, key_strict

K2 = 'public/kit2/'; K3 = 'public/kit3/'; S = 'public/kit3/src/'
EXPR = ['neutral', 'happy', 'scared', 'suspicious', 'sad', 'determined', 'angry', 'shocked', 'smug', 'embarrassed', 'unimpressed', 'excited']
VIS = 'ABCDEFGHX'
CHARS = {
    # bodies Canva MAHdq3n_z-w: 0 sit, 1 point, 2 hands on hips, 3 shrug; ref MAHdqs0KIgk
    'mae': dict(bodies='mae_bodies_all.png', ref='mae_ref.png', stand=2, n=13, pose_fix={8: (-36, 6)}, neck_seat={9: 8, 10: 8, 11: 8, 12: 8},  # px of neck between the head's bottom and the dress neckline  # + MAHd6i9p1uw x0.97 (Ep. 11 red dress v2 with neck, skin matched to the face): 9 sit, 10 hands on hips, 11 arms crossed, 12 wave;  # + MAHd49sjeqg x0.727: 7 sit typing phone, 8 sit lean right reading phone;  # v3 (user 2026-12-16: skin tone): Canva MAHd4pRqkr4 (0 sit, 1 point, 2 hands on hips, 3 shrug) + MAHd4o6YtKk x0.77 (4 sit arms crossed, 5 sit hand on chest, 6 stand karaoke), thin lines, skin drawn to match the thin-line heads
                 shirt=lambda c: ((c[..., 0] > 220) & (c[..., 1] > 150) & (c[..., 1] < 200) & (c[..., 2] < 120)) | ((c[..., 0] > 150) & (c[..., 1] < 70) & (c[..., 2] < 70))),  # + the red dress (Ep. 11)
    'mae2': dict(bodies='mae_bodies2.png', ref='mae_ref.png', stand=2, n=3,   # Canva MAHd1GVIKQs: 0 sit arms crossed, 1 sit hand on chest, 2 stand karaoke
                 shirt=lambda c: (c[..., 0] > 220) & (c[..., 1] > 150) & (c[..., 1] < 200) & (c[..., 2] < 120)),
    # bodies Canva MAHdtGn-ifs (0 sit, 1 pointing [redo pending: pointed at camera], 2 hands on hips, 3 shrug);
    # ref MAHdtFADiXg. Dark-green t-shirt -> strict key; outlines thickened 1 px like his heads.
    # Dirce: bodies MAHdtcDFjEs (0 standing hands clasped, 1 sitting hands in lap) + MAHdt8H5a-I (2 sitting, offering a biscuit frame-left) -> dirce_bodies3.png; lilac cardigan = 'shirt' test
    'dirce': dict(bodies='dirce_bodies_all.png', ref='dirce_ref.png', stand=0, n=9,  # + MAHdzMq4ib0: 3 whisper lean, 4 hands on hips, 5 hand on chest; + MAHd0ITXDC0 (x0.93): 6 sit recording, 7 sit phone at ear, 8 sit relaxed point left
                  thicken=1, head_front=24, head_dy=-22,
                  shirt=lambda c: (c[..., 0] > 140) & (c[..., 0] < 215) & (c[..., 2] > 170) & (c[..., 2] - c[..., 1] > 25)),
    # Neide: bodies MAHdtRS90B4 (0 sitting gossip hand, 1 standing with phone); teal blouse -> strict key
    'neide': dict(bodies='neide_bodies_all.png', ref='neide_ref.png', stand=1, n=8, pose_fix={7: (70, 10)},  # + MAHd1GI5jN8 (x0.96): 5 sit reading phone up, 6 sit relaxed point left, 7 sit filming + chope  # + MAHdzJfnle0: 2 eager lean, 3 hands up, 4 hand on chest
                  strict_key=True,
                  shirt=lambda c: (c[..., 0] < 80) & (c[..., 1] > 55) & (c[..., 1] < 140) & (c[..., 2] > 50) & (c[..., 2] < 140) & (c[..., 1] - c[..., 0] > 25)),
    # Jorge: bodies MAHdtYCb26M (0 sitting + skewer, 1 standing + skewer, hand on chest); blue floral shirt test
    'jorge': dict(bodies='jorge_bodies.png', ref='jorge_ref.png', stand=1, n=2, thicken=1,
                  shirt=lambda c: (c[..., 2] > 110) & (c[..., 2] - c[..., 0] > 45) & (c[..., 1] > 70)),
    # Bia: bodies MAHdtjiu5jM (0 sitting with phone, 1 standing with phone). Black t-shirt: the shirt test needs a
    # solid run of black (hair outlines are thin); head sized by HEIGHT (her long hair makes width useless)
    'bia': dict(bodies='bia_bodies.png', ref='bia_ref.png', stand=1, n=2, thicken=1, shirt_run=90, fit='height', ref_chin=199,
                shirt=lambda c: c.max(2) < 45),
    # Davi: bodies MAHdtsPxMBc (0 sitting pointing frame-left, 1 standing with the caramel fork) + MAHdt8G6A7g (2 sitting, hands on knees) -> davi_bodies3.png; dark-green shirt
    'davi': dict(bodies='davi_bodies3.png', ref='davi_ref.png', stand=1, n=3, thicken=1, strict_key=True,
                 shirt=lambda c: (c[..., 0] < 60) & (c[..., 1] > 50) & (c[..., 1] < 120) & (c[..., 2] < 80) & (c[..., 1] - c[..., 0] > 35)),
    # Davi ADULT: bodies MAHdwufYWoo (0 sitting hands on knees, 1 sitting relaxed lazy point frame-left (bent elbow; was a stiff straight arm in MAHdvAFjYfE), 2 standing); dark-green jersey
    # Bia ADULT (22): bodies MAHdvTwXMBg (0 sitting with phone, 1 sitting pointing frame-left, 2 standing); black tee, pink headphones
    'bia2': dict(bodies='bia2_bodies_all.png', ref='bia_adult_ref.png', stand=2, n=8, shirt_fix={6: (151, 95), 7: (83, 31)}, pose_fix={6: (0, -50), 7: (0, -50)}, collar_band={6: 260, 7: 260},  # black phones read as the black shirt  # + MAHd5szWsyI x0.99: 6 sit phone torch up, 7 sit dead phone out;  # + MAHdy97gmOg: 3 reading phone up, 4 typing, 5 hand on hip
                 thicken=1, shirt=lambda c: c.max(2) < 45),
    'davi2': dict(bodies='davi2_bodies_all.png', ref='davi_adult_ref.png', stand=2, n=7, jaw_cut=16, head_front=80,  # + MAHd5kOF5jQ x0.94: 6 sit tense fists (its boxers pose is a still: tools/still_davi_boxers.py);  # v3 (user 2026-12-16: neck/collar mismatch): all 6 poses redrawn to fit his heads: MAHd5Zl_o-I (0 sit, 1 point, 2 stand) + MAHd5UVe95I x0.951 (3 pleading, 4 phone, 5 slumped)
                  # + MAHd43WYSdY x0.94: 3 sit pleading, 4 sit phone, 5 sit slumped
                  thicken=1, strict_key=True, crew=True, crew_trim=14, head_dy=52,
                  shirt=lambda c: (c[..., 0] < 60) & (c[..., 1] > 50) & (c[..., 1] < 120) & (c[..., 2] < 80) & (c[..., 1] - c[..., 0] > 35)),
    'marcao': dict(bodies='marcao_bodies_all.png', ref='marcao_ref.png', stand=2, n=6, strict_key=True, thicken=1, crew=True, neck_seat={4: 0, 5: 0},  # his head already ends in its own short neck: seat it right on the collar  # + MAHd6hBgaFg x0.94 (Ep. 11 v2, collar-matched, centred neck): 4 sit jolt awake arms up, 5 sit holding remote; asleep = whole drawing marcao_sleep.png (MAHd6gA1F_k)
                   shirt=lambda c: (c[..., 0] < 70) & (c[..., 1] > 60) & (c[..., 1] < 130) & (c[..., 2] < 90) & (c[..., 1] - c[..., 0] > 35)),
}
PAD = 460


def skin(c):
    # skin has less blue than green; pink (Bia's headphones) has more, so it is not skin
    return (c[..., 0] > 200) & (c[..., 0] - c[..., 2] > 30) & (c[..., 1] > 150) & (c[..., 1] < 225) & (c[..., 2] < c[..., 1])


def longest_run(row):
    if not row.any(): return 0
    d = np.diff(np.concatenate([[0], row.astype(np.int8), [0]]))
    st, en = np.nonzero(d == 1)[0], np.nonzero(d == -1)[0]
    return int((en - st).max())


def shirt_top(a, shirt, skip=0, run=0):
    m = a[..., 3] > 128; t = np.nonzero(m.any(1))[0].min()
    s = shirt(a[..., :3]) & m; s[:t + skip] = False
    if run:
        rows = np.array([y for y in range(s.shape[0]) if longest_run(s[y]) >= run])
    else:
        rows = np.nonzero(s.sum(1) > 25)[0]          # a real band of shirt, not earrings or a scrunchie
    return rows.min(), t, np.nonzero(m.any(1))[0].max()


def setup(name):
    cf = CHARS[name]
    K = key_strict if cf.get('strict_key') else key
    ref = parts(K(S + cf['ref']), 4, rows=1)[0]
    rs, rt, rb = shirt_top(ref, cf['shirt'], skip=200, run=cf.get('shirt_run', 0))   # skip the orange scrunchie
    rm = ref[..., 3] > 128
    ref_head_w = max((np.nonzero(rm[y])[0].max() - np.nonzero(rm[y])[0].min()) for y in range(rt, rs - 40) if rm[y].any())
    bodies = parts(K(S + cf['bodies']), cf.get('n', 4), rows=1)
    if cf.get('thicken'):
        from kit_char import thicken_lines
        bodies = [thicken_lines(b, cf['thicken']) for b in bodies]
    if cf.get('skin_sat'):                     # (target saturation, [pose indices]): match skin tone across sheets
        from kit_char import match_skin
        tgt, which = cf['skin_sat']
        bodies = [match_skin(b, tgt) if i in which else b for i, b in enumerate(bodies)]
    if cf.get('body_thin'):                    # (px, [pose indices]): thin heavy outlines to match newer art
        from kit_char import thin_lines
        px, which = cf['body_thin']
        bodies = [thin_lines(b, px) if i in which else b for i, b in enumerate(bodies)]
    bs, bt, bb = shirt_top(bodies[cf['stand']], cf['shirt'], run=cf.get('shirt_run', 0))
    k = (bb - bs) / (rb - rs)                                   # body sheet px per reference px
    # the character's skin colour, from the neutral head's lower face
    h0 = np.asarray(Image.open(f'{K3}{name}_head_0.png').convert('RGBA')).astype(np.float32)
    lo = h0[int(h0.shape[0] * 0.6):]; sk0 = skin(lo[..., :3]) | ((lo[..., 0] > 150) & (lo[..., 0] - lo[..., 2] > 40) & (lo[..., 3] > 250))
    st_skin = np.median(lo[sk0][:, :3], 0)
    clean = []
    for pi_, b in enumerate(bodies):
        b = b.copy(); s, t, _ = shirt_top(b, cf['shirt'], run=cf.get('shirt_run', 0))
        if pi_ in cf.get('shirt_fix', {}):      # (shirt top s, neck top t) where a prop the shirt's colour fooled shirt_top
            s, t = cf['shirt_fix'][pi_]
        rowx = np.nonzero(b[s + 3, :, 3] > 128)[0]
        if len(rowx):
            ccx = (rowx.min() + rowx.max()) / 2; w8 = int(0.12 * b.shape[1])
            colm = (b[:, max(0, int(ccx) - w8):int(ccx) + w8, 3] > 128).any(1)
            t = int(np.nonzero(colm)[0].min())          # top of the neckline, ignoring props held up beside it
        # the body's own neck: skin connected to the top, within the collar area
        top = np.zeros(b.shape[:2], bool); top[:s + 45] = True
        sk = skin(b[..., :3]) & (b[..., 3] > 128) & top
        lab, n = ndi.label(sk)
        neck = np.zeros_like(sk)
        for i in range(1, n + 1):
            ys, xs = np.nonzero(lab == i)
            if ys.min() <= s + 6 and len(ys) > 30: neck |= lab == i
        # its outline: dark pixels touching the neck, above the shirt top + a few px
        dark = (b[..., :3].max(2) < 80) & (b[..., 3] > 128)
        # its outline, INCLUDING the soft grey anti-aliased pixels (they showed as dashes over the chin)
        lum = b[..., :3].max(2)
        greyish = (lum < 200) & (b[..., 3] > 20) & ~skin(b[..., :3])
        ring = ndi.binary_dilation(neck, iterations=8) & (dark | greyish); ring[s + 4:] = False
        # layers: base = whole body (its neck skin fills the collar V); collar = the top band of the body
        # WITHOUT its neck and the neck's outline, drawn again over the head
        collar = b.copy(); band = np.zeros(b.shape[:2], bool); band[:s + cf.get('collar_band', {}).get(pi_, 60)] = True   # collar_band: arms held up in front of long hair
        # back of the collar (the opening seen from the front): regions enclosed by outline whose top is at the
        # very top of the body. Base layer: paint the opening with the character's skin (reads as the neck going
        # down into the shirt). Collar layer = the WHOLE body except the opening and its outline, drawn over the head.
        enc = ndi.binary_fill_holes(dark | ~(b[..., 3] > 128)) & ~dark & band
        lab2, n2 = ndi.label(enc); back = np.zeros_like(enc)
        top_row = np.nonzero(b[t + 2, :, 3] > 128)[0]
        ncx = (top_row.min() + top_row.max()) / 2 if len(top_row) else b.shape[1] / 2
        for i in range(1, n2 + 1):
            ys, xs = np.nonzero(lab2 == i)
            # only the opening itself: touches the top, stays shallow, and sits centred on the neck (not a collar flap)
            if ys.min() <= t + 12 and not (lab2 == i)[s + 50:].any() and abs(xs.mean() - ncx) < 0.12 * b.shape[1]:
                back |= lab2 == i
        if cf.get('crew'):
            # crew-neck collar (white ring): the opening = everything above the ring's top edge, inside its span.
            # Base: paint it skin (the neck continues into the shirt). Collar layer: drop it, keep ring + shirt on top.
            white = (b[..., :3].min(2) > 200) & (b[..., 3] > 128) & band
            lw, nw_ = ndi.label(white)
            if nw_:
                big = 1 + int(np.argmax(ndi.sum(white, lw, range(1, nw_ + 1))))
                rmask = lw == big; xs_r = np.nonzero(rmask.any(0))[0]
                back = np.zeros_like(rmask)
                edge = cf.get('crew_trim', 0)        # skip the ring's outer ends (they painted skin specks at the shoulders)
                for x in range(xs_r.min() + edge, xs_r.max() + 1 - edge):
                    ys_r = np.nonzero(rmask[:, x])[0]
                    if len(ys_r): back[:ys_r.min(), x] = True
                back &= b[..., 3] > 30
            b[back, :3] = st_skin; b[back, 3] = 255
            collar[back | neck, 3] = 0
        else:
            b[back, :3] = st_skin
            backd = ndi.binary_dilation(back, iterations=8) & band
            # also the faint half-transparent / skin pixels around the body's neck (they dashed over the chin)
            soft = ndi.binary_dilation(neck, iterations=4) & ((b[..., 3] < 200) | skin(b[..., :3])) & band
            collar[neck | ring | backd | soft, 3] = 0
        clean.append((b, s, collar, t))
    return dict(k=k, ref_head_w=ref_head_w, neck_match=cf.get('neck_match'), jaw_cut=cf.get('jaw_cut'), neck_seat=cf.get('neck_seat', {}), neck_poses=cf.get('neck_poses'), head_to_shirt=(rs - rt), bodies=clean, head_front=cf.get('head_front'),
                head_dy=cf.get('head_dy', 0), pose_fix=cf.get('pose_fix', {}), fit=cf.get('fit', 'width'), ref_chin=cf.get('ref_chin'), ref_top=rt, ref_shirt=rs)


def frame(name, st, meta, pi, e, v):
    b, s, collar, t = st['bodies'][pi]
    h = np.asarray(Image.open(f'{K2}talk_{name}3h_{e}_{v}.png').convert('RGBA')).astype(np.float32)
    if st.get('fit') == 'height':
        # long hair: size the head by hair-top -> chin as measured on the reference (ref_chin, ref px from its top)
        h0 = (meta[e]['chin'] - meta[e].get('top', 0))
        sc = st['k'] * (st['ref_chin'] - st['ref_top']) / h0
    else:
        sc = st['k'] * st['ref_head_w'] / meta[e]['headw']
    hs = resize(h, sc)
    hb = np.nonzero((hs[..., 3] > 128).any(1))[0].max(); hs[hb - round(9 * sc):, :, 3] = 0   # drop the neck stub's bottom outline
    hm = hs[..., 3] > 128; hx = np.nonzero(hm.any(0))[0]; htop = np.nonzero(hm.any(1))[0].min()
    if st.get('jaw_cut') is not None:
        # the head ends at the jaw: its own neck stub (outline + corners) is dropped and the body's matching neck shows
        hs[round((meta[e]['chin'] + st['jaw_cut']) * sc):, :, 3] = 0
    if st.get('neck_match') is not None and pi in st.get('neck_poses', [pi]):
        # below the chin the head's neck becomes one flat colour sampled from THIS body's own neck skin (no neck lines,
        # no seam between head skin and body skin; user 2026-12-16 on Davi)
        nb = b[max(0, t):s + 4, :, :3]; na = b[max(0, t):s + 4, :, 3] > 200
        skin = na & (nb[..., 0] > 180) & (nb[..., 0] - nb[..., 2] > 40) & (nb[..., 1] > 120)
        if skin.sum() > 30:
            tone = np.median(nb[skin], 0)
            cut = round((meta[e]['chin'] + st['neck_match']) * sc)
            m = hs[cut:, :, 3] > 0; hs[cut:, :, :3][m] = tone
    seat = st.get('neck_seat', {}).get(pi)
    if seat is not None:
        # body drawn with its own neck (Ep. 11 redraws, user 2026-12-16 "their necks are off"): the neck is REPLACED by a
        # clean one drawn here (skin from this body, outlined straight sides as wide as the head's own neck, from just
        # under the chin to behind the neckline/collar); the head is cut just below its chin
        hm0 = hs[..., 3] > 128; cy = round(meta[e]['chin'] * sc); hrows = np.nonzero(hm0.any(1))[0]
        head_w = np.ptp(np.nonzero(hm0.any(0))[0])
        # does the head drawing end in its own neck (Marcão) or at the jaw (Cláudia)?
        hb = hrows.max(); probe = np.nonzero(hm0[hb - round(8 * sc)])[0]
        if len(probe) > 4 and np.ptp(probe) < 0.6 * head_w:
            cr = hb - round(3 * sc)                       # keep the head's neck; the new neck continues it
        else:
            cr = cy + round(5 * sc)                       # cut just below the jaw
        nrow = np.nonzero(hm0[cr - 2])[0]
        neck_w = (nrow.max() - nrow.min() + 1) if len(nrow) > 4 else 0.36 * head_w
        ncx_h = (nrow.min() + nrow.max()) / 2 if len(nrow) > 4 else None
        hmid = int(np.nonzero(hm0.any(0))[0].mean())
        mid = hs[cy - round(30 * sc):cy - round(12 * sc), hmid - 8:hmid + 8]
        mm = (mid[..., 3] > 200) & (mid[..., :3].max(2) > 150)
        head_tone = np.median(mid[..., :3][mm], 0) if mm.sum() > 10 else None
        hs[cr:, :, 3] = 0
    # head centre over the collar centre
    bm = b[..., 3] > 128; row = np.nonzero(bm[s + 3])[0]; cx = (row.min() + row.max()) / 2 if len(row) else b.shape[1] / 2
    if seat is not None:
        nr = np.nonzero(bm[t + 14])[0]; cx = (nr.min() + nr.max()) / 2
    H = b.shape[0] + PAD; W = b.shape[1] + 200
    f = np.zeros((H, W, 4), np.float32)
    hx_c = (hx.min() + hx.max()) / 2
    over(f, b, 100, PAD)
    if st.get('fit') == 'height':
        # place by the chin: on the reference it sits (ref_shirt - ref_chin) ref px above the shirt top
        chin_y = PAD + s - st['k'] * (st['ref_shirt'] - st['ref_chin'])
        hy = round(chin_y - meta[e]['chin'] * sc) + st.get('head_dy', 0)
    else:
        hy = round(PAD + s - st['k'] * st['head_to_shirt'] - htop) + st.get('head_dy', 0)   # head_dy: per-character nudge (Dirce: chin just above the pearls)
    if seat is not None:
        hy = 0                                          # set once the neckline row is known (below)
    fx, fy = st.get('pose_fix', {}).get(pi, (0, 0))      # manual nudge where a raised prop fooled the neck finder
    cx += fx; hy += fy
    if seat is not None:
        f[:] = 0
        bb = b.copy(); bmask = bb[..., 3] > 128
        # the body's own drawn neck: from its top down to the NECKLINE (first row where the neck's centre stops being
        # skin: collar, necklace or dress); each row's skin span (+ outline) around the centre is cleared
        srow = np.nonzero(bmask[min(s + 6, bb.shape[0] - 1)])[0]; ncx = (srow.min() + srow.max()) / 2   # shirt centre
        trow = np.nonzero(bmask[t + 10])[0]
        if len(trow):                                    # the body's top is the neck itself (Cláudia): centre on it
            tcx = int((trow.min() + trow.max()) / 2); px = bb[t + 10, tcx, :3]
            if bb[t + 10, tcx, 3] > 128 and px.max() > 150 and px[0] > px[2] + 30 and np.ptp(trow) < 0.5 * np.ptp(srow):
                ncx = tcx
        x = int(ncx); ys_ = s - 4
        while ys_ > 0 and not (bmask[ys_, x] and bb[ys_, x, :3].max() > 150): ys_ -= 1                   # a skin row of the neck
        tone_b = bb[ys_, x, :3].copy()
        skinish = lambda px: np.abs(px - tone_b).sum() < 70
        nl_row = s
        while nl_row < bb.shape[0] - 1 and bmask[nl_row, x] and skinish(bb[nl_row, x, :3]): nl_row += 1
        # the neck's own skin run on that row (+ outlines): only this column band is cleared above the shirt
        l = x; r = x
        while l > 0 and bmask[ys_, l - 1] and (skinish(bb[ys_, l - 1, :3]) or bb[ys_, l - 1, :3].max() < 70): l -= 1
        while r < bb.shape[1] - 1 and bmask[ys_, r + 1] and (skinish(bb[ys_, r + 1, :3]) or bb[ys_, r + 1, :3].max() < 70): r += 1
        bb[:s, max(0, l - 8):r + 9, 3] = 0
        wide = [l, r]
        for y in range(0, nl_row):
            x = int(ncx)
            if not bmask[y, x]: continue
            l = x; r = x
            while l > 0 and bmask[y, l - 1] and (skinish(bb[y, l - 1, :3]) or bb[y, l - 1, :3].max() < 70): l -= 1
            while r < bb.shape[1] - 1 and bmask[y, r + 1] and (skinish(bb[y, r + 1, :3]) or bb[y, r + 1, :3].max() < 70): r += 1
            bb[y, max(0, l - 3):r + 4, 3] = 0
            wide = [min(wide[0], l), max(wide[1], r)]
        # leftover specks of the old neck/wedge beside the collar
        zz = bb[:nl_row + 8, max(0, wide[0] - 12):wide[1] + 13]
        sk = (np.abs(zz[..., :3] - tone_b).sum(2) < 70) & (zz[..., 3] > 0)
        zz[..., 3][sk] = 0
        cx += ncx - cx
        tone = head_tone if head_tone is not None else tone_b
        # head: its bottom (cut row) sits `seat` px above the neckline -> a short neck, like the original poses
        hy = round(PAD + nl_row - seat - cr) + fy
        # the clean neck: from under the chin to 14 px below the neckline (hidden behind the body there)
        ny0 = hy + cr - 3; ny1 = PAD + nl_row + 14
        hxn = (100 + cx - hx_c + ncx_h) if ncx_h is not None else 100 + cx
        nl = round(hxn - neck_w / 2); nr = round(hxn + neck_w / 2)
        f[ny0:ny1, nl:nr, :3] = tone; f[ny0:ny1, nl:nr, 3] = 255
        lw = max(2, round(2.2 * sc))
        f[ny0:ny1, nl:nl + lw, :3] = 25; f[ny0:ny1, nr - lw:nr, :3] = 25
        over(f, bb, 100, PAD)
    over(f, hs, round(100 + cx - hx_c), hy)
    if seat is None:
        over(f, collar, 100, PAD)
    hf = st.get('head_front')
    if hf is not None:
        # above the body's top + hf px (e.g. the top of Dirce's necklace) the head is always in front: re-draw it there
        g = np.zeros_like(f); over(g, hs, round(100 + cx - hx_c), hy)
        g[PAD + t + hf:] = 0
        # in the band where head and necklace meet, only the head's OUTLINE comes forward (chin line), not its skin
        band_lo = PAD + t - 6
        dark = (g[..., :3].max(2) < 90) & (g[..., 3] > 60)
        g[band_lo:][~dark[band_lo:]] = 0
        over(f, g, 0, 0)
    return f


if __name__ == '__main__':
    name = sys.argv[1]
    meta = json.load(open(f'{K3}{name}_meta.json')); st = setup(name)
    print('scale k', round(st['k'], 3), 'ref head w', st['ref_head_w'])
    if '--all' in sys.argv:
        for pi in range(len(st['bodies'])):
            for e in meta:
                for v in VIS:
                    Image.fromarray(frame(name, st, meta, pi, e, v).clip(0, 255).astype(np.uint8)).save(f'{K2}talk_{name}3f{pi}_{e}_{v}.png')
    show = [('neutral', 'X'), ('neutral', 'D'), ('happy', 'C'), ('angry', 'B'), ('shocked', 'E')]
    ex = list(meta)
    show = [(ex[0], 'X'), (ex[0], 'D'), (ex[1], 'C'), (ex[-2 if len(ex) > 2 else 0], 'B'), (ex[-1], 'E')] if len(ex) < 12 else show
    NP = len(st['bodies'])
    cw, ch = 260, 420; sheet = Image.new('RGBA', (cw * 5, ch * NP))
    for pi in range(NP):
        for k, (e, v) in enumerate(show):
            im = Image.fromarray(frame(name, st, meta, pi, e, v).clip(0, 255).astype(np.uint8)); im = im.crop(im.getbbox()); im.thumbnail((cw - 10, ch - 10), Image.LANCZOS)
            bg = Image.new('RGBA', (cw, ch), (245, 225, 190, 255) if k % 2 == 0 else (60, 50, 70, 255))
            bg.alpha_composite(im, ((cw - im.width) // 2, ch - im.height - 5)); sheet.paste(bg, (k * cw, pi * ch))
    sheet.convert('RGB').save(f'out/{name}_body_contact.png'); print('ok')
