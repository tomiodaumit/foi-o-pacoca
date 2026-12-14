"""Forced-alignment word times for given clips -> merged into src/captions.json (only those keys).
usage: python3 tools/db_captions.py public/audio/doorbell/*.wav"""
import json, os, re, sys
sys.path.insert(0, '.')
import visemes as V
from pocketsphinx import Decoder
T = V.texts(); C = json.load(open('src/captions.json'))
SW = re.compile(r"^(\W*)(fucking|fuck|shit|damn|bitch)(\W*)$", re.I)
for p in sys.argv[1:]:
    k = os.path.basename(p).rsplit('.', 1)[0]; txt = T[k]; raw = V.pcm(p)
    d = Decoder(samprate=V.SR, bestpath=False); V.add_extra(d)
    d.set_align_text(V.norm(txt, d)); d.start_utt(); d.process_raw(raw, full_utt=True); d.end_utt(); d.set_alignment()
    d.start_utt(); d.process_raw(raw, full_utt=True); d.end_utt()
    al = [(w.name, w.start / 100, (w.start + w.duration) / 100) for w in d.get_alignment() if w.name not in ('<s>', '</s>', '<sil>')]
    toks = txt.replace('…', '… ').split(); out = []; j = 0
    for t in toks:
        core = re.sub(r"[^\w']", '', t.lower())
        while j < len(al) and al[j][0].split('(')[0] != V.FIX.get(core, core) and core:
            # skip aligner fillers only if they don't match ahead
            if any(a[0].split('(')[0] == core for a in al[j:j + 3]): j += 1
            else: break
        if j < len(al) and al[j][0].split('(')[0] == V.FIX.get(core, core):
            out.append([t, round(al[j][1], 3), round(al[j][2], 3)]); j += 1
        else:
            prev = out[-1][2] if out else 0.0; out.append([t, prev, prev + 0.15])
    for w in out:
        m = SW.match(w[0])
        if m: w[0] = m.group(1) + '#$%!' + m.group(3)
    C[k] = out; print(k, len(out), out[:3])
json.dump(C, open('src/captions.json', 'w'))
