"""Phoneme lip sync (Rhubarb-style) -> src/visemes.json
For each voice clip: force-align the known script text with PocketSphinx, map phones to
9 mouth shapes (Preston Blair / Rhubarb set) and clean the track up for animation:
  A = closed M B P       B = teeth together (S T EE, most consonants)   C = open EH
  D = wide open AH       E = round OH / R                              F = pucker OO W
  G = F V teeth on lip   H = L tongue                                  X = rest
usage: python3 visemes.py public/audio/bath/BT-C02.wav [...]   (text from src/text_*.json)
"""
import json, re, subprocess, sys, os
from pocketsphinx import Decoder

FPS = 30
SR = 16000
LEAD = 0.033  # mouth shape lands one frame before the sound (reads as in sync)
MAP = {
    'M': 'A', 'B': 'A', 'P': 'A',
    'F': 'G', 'V': 'G', 'L': 'H',
    'W': 'F', 'UW': 'F', 'UH': 'F',
    'AO': 'E', 'OW': 'E', 'OY': 'E', 'ER': 'E', 'R': 'E',
    'AA': 'D', 'AY': 'D', 'AW': 'D', 'AE': 'D',
    'EH': 'C', 'AH': 'C', 'EY': 'C', 'HH': 'C',
    'IY': 'B', 'IH': 'C', 'Y': 'B', 'S': 'B', 'Z': 'B', 'T': 'B', 'D': 'B', 'N': 'B', 'NG': 'B',
    'K': 'B', 'G': 'B', 'CH': 'B', 'JH': 'B', 'SH': 'B', 'ZH': 'B', 'TH': 'B', 'DH': 'B',
}
VOWEL = set('CDEF')
EXTRA = {'zoomies': 'Z UW M IY Z', 'fogged': 'F AO G D', 'zoomie': 'Z UW M IY', 'teakettle': 'T IY K EH T AH L', "gerald's": 'JH EH R AH L D Z', 'crinkly': 'K R IH NG K L IY', 'eggnog': 'EH G N AA G', 'mistletoe': 'M IH S AH L T OW', 'vapes': 'V EY P S', 'batshit': 'B AE T SH IH T'}


def add_extra(d):
    for w, p in EXTRA.items():
        if d.lookup_word(w) is None:
            d.add_word(w, p, True)


FIX = {'nuggeeet': 'nugget', 'tiiime': 'time', 'yoouuu': 'you', 'résumé': 'resume', 'résume': 'resume'}


def texts():
    import ast
    T = {}
    # vet series texts live in captions.py (TEXT = {...} and TEXT.update({...}) literals)
    for node in ast.walk(ast.parse(open('captions.py').read())):
        if isinstance(node, ast.Assign) and getattr(node.targets[0], 'id', '') == 'TEXT' and isinstance(node.value, ast.Dict):
            T.update(ast.literal_eval(node.value))
        if isinstance(node, ast.Call) and getattr(node.func, 'attr', '') == 'update' and getattr(node.func.value, 'id', '') == 'TEXT' and node.args and isinstance(node.args[0], ast.Dict):
            T.update(ast.literal_eval(node.args[0]))
    for f in os.listdir('src'):
        if f.startswith('text_') and f.endswith('.json'):
            T.update(json.load(open('src/' + f)))
    return T


def norm(text, d):
    add_extra(d)
    words = []
    for w in re.findall(r"[\w'éè]+", text.lower()):
        w = FIX.get(w, w)
        if d.lookup_word(w) is None:
            w2 = re.sub(r'(.)\1{2,}', r'\1', w)  # stretched words: tiiime -> time
            w = w2 if d.lookup_word(w2) is not None else re.sub(r'(.)\1+', r'\1', w2)
        if d.lookup_word(w) is None:
            print('  (skipped unknown word)', w)
            continue
        words.append(w)
    return ' '.join(words)


def pcm(path):
    return subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', '1', '-ar', str(SR), '-f', 's16le', '-'],
                          capture_output=True).stdout


def align(raw, text):
    d = Decoder(samprate=SR, bestpath=False)
    add_extra(d)
    d.set_align_text(text)
    d.start_utt(); d.process_raw(raw, full_utt=True); d.end_utt()
    d.set_alignment()
    d.start_utt(); d.process_raw(raw, full_utt=True); d.end_utt()
    out = []
    for word in d.get_alignment():
        for ph in word:
            out.append((ph.name, ph.start / 100, (ph.start + ph.duration) / 100))
    return out


def track(phones, n):
    fr = ['X'] * n
    for name, a, b in phones:
        v = MAP.get(name)
        if not v:
            continue
        i0 = max(0, round((a - LEAD) * FPS)); i1 = max(i0 + 1, round((b - LEAD) * FPS))
        for i in range(i0, min(n, i1)):
            fr[i] = v
    # clean-up passes
    def runs(f):
        r, i = [], 0
        while i < len(f):
            j = i
            while j < len(f) and f[j] == f[i]:
                j += 1
            r.append([f[i], j - i]); i = j
        return r
    r = runs(fr)
    # 1) short gaps between words stay closed-relaxed only if long enough to read (>= 4 frames)
    for k in range(1, len(r) - 1):
        if r[k][0] == 'X' and r[k][1] < 4:
            r[k][0] = 'A' if r[k][1] >= 2 else r[k - 1][0]
    # 2) every shape holds at least 2 frames: a 1-frame shape merges into the stronger neighbour
    changed = True
    while changed:
        changed = False
        for k in range(len(r)):
            if r[k][1] >= 2:
                continue
            if r[k][0] == 'A' and k and r[k - 1][0] in VOWEL:  # keep lip closures visible: steal a frame
                r[k - 1][1] -= 1; r[k][1] += 1; changed = True; break
            nb = [j for j in (k - 1, k + 1) if 0 <= j < len(r)]
            j = max(nb, key=lambda j: (r[j][0] in VOWEL, r[j][1]))
            r[j][1] += r[k][1]; r.pop(k); changed = True; break
        # merge equal neighbours
        k = 1
        while k < len(r):
            if r[k][0] == r[k - 1][0]:
                r[k - 1][1] += r[k][1]; r.pop(k)
            else:
                k += 1
    out = ''.join(s * c for s, c in r)
    return out[:n] + 'X' * (n - len(out))


if __name__ == '__main__':
    T = texts()
    J = json.load(open('src/visemes.json')) if os.path.exists('src/visemes.json') else {}
    for p in sys.argv[1:]:
        k = os.path.basename(p).rsplit('.', 1)[0]
        raw = pcm(p)
        n = len(raw) // 2 * FPS // SR + 1
        d = Decoder(samprate=SR)
        text = norm(T[k], d)
        ph = align(raw, text)
        tr = list(track(ph, n))
        # safety net: if the voice is clearly sounding but the aligner gave rest, open the mouth
        import lips, numpy as np
        e = lips.env(p); e = np.clip(e / np.percentile(e, 95), 0, 1)
        for i in range(min(n, len(e))):
            if tr[i] == 'X' and e[i] > 0.2:
                tr[i] = 'D' if e[i] > 0.6 else 'C'
        J[k] = ''.join(tr)
        print(k, len(ph), 'phones', J[k][:90])
    json.dump(J, open('src/visemes.json', 'w'))
