"""Portuguese (pt-BR) phoneme lip sync -> src/visemes.json
Same output and clean-up as visemes.py (Nugget), but for Portuguese voices:
  1. espeak-ng (voice pt-br) turns each word of the clip's script into IPA,
  2. IPA is mapped to the nearest English (ARPAbet) phones,
  3. PocketSphinx force-aligns those phones against the clean clip,
  4. phones -> the 9 mouth shapes with visemes.track().
Only 9 mouth classes are needed, so English acoustic models on Portuguese phones are
accurate enough for mouth timing; the text fixes WHICH phones, the audio only WHEN.

usage: python3 visemes_pt.py public/audio/pacoca/EP1-C01.wav [...]
       python3 visemes_pt.py --text "Cadê o pudim?" clip.wav     (ad-hoc test)
needs: apt-get install espeak-ng ; pip install pocketsphinx
"""
import json, re, subprocess, sys, os, unicodedata
from pocketsphinx import Decoder
import visemes as V   # reuse MAP, track(), pcm(), FPS from the Nugget aligner

# longest match first
IPA = [
    ('tʃ', 'CH'), ('dʒ', 'JH'), ('eɪ', 'EY'), ('ɛɪ', 'EY'), ('aɪ', 'AY'), ('oɪ', 'OY'), ('ɔɪ', 'OY'),
    ('aʊ', 'AW'), ('ɐʊ', 'AW'), ('eʊ', 'EH UW'), ('oʊ', 'OW'), ('ʊɪ', 'UW IY'),
    ('ɲ', 'N Y'), ('ʎ', 'L Y'), ('ŋ', 'NG'), ('ʃ', 'SH'), ('ʒ', 'ZH'), ('ɾ', 'D'), ('ɹ', 'R'),
    ('x', 'HH'), ('χ', 'HH'), ('h', 'HH'), ('ɦ', 'HH'), ('r', 'R'), ('ɣ', 'G'), ('ɡ', 'G'),
    ('ɐ', 'AH'), ('æ', 'AH'), ('ə', 'AH'), ('a', 'AA'), ('ɛ', 'EH'), ('e', 'EY'), ('ɪ', 'IH'),
    ('i', 'IY'), ('y', 'IY'), ('ɔ', 'AO'), ('o', 'OW'), ('ʊ', 'UH'), ('u', 'UW'),
    ('j', 'Y'), ('w', 'W'), ('p', 'P'), ('b', 'B'), ('t', 'T'), ('d', 'D'), ('k', 'K'), ('g', 'G'),
    ('f', 'F'), ('v', 'V'), ('s', 'S'), ('z', 'Z'), ('m', 'M'), ('n', 'N'), ('l', 'L'), ('ɫ', 'L'),
]
STRIP = set('ˈˌː.-_')


def ipa(word):
    out = subprocess.run(['espeak-ng', '-v', 'pt-br', '-q', '--ipa', word], capture_output=True, text=True).stdout
    s = unicodedata.normalize('NFD', out.strip())
    return ''.join(c for c in s if not unicodedata.combining(c) and c not in STRIP and not c.isspace())


def to_arpa(s):
    ph, i = [], 0
    while i < len(s):
        for k, v in IPA:
            if s.startswith(k, i):
                ph += v.split(); i += len(k); break
        else:
            i += 1  # unknown symbol: skip
    return ph


def words_for(text, d):
    words = []
    for w in re.findall(r"[^\W\d_]+", text.lower()):
        key = 'pt_' + unicodedata.normalize('NFD', w).encode('ascii', 'ignore').decode()
        ph = to_arpa(ipa(w))
        if not ph:
            continue
        if d.lookup_word(key) is None:
            d.add_word(key, ' '.join(ph), True)
        words.append(key)
    return words


def align(raw, text):
    d = Decoder(samprate=V.SR, bestpath=False, beam=1e-100, wbeam=1e-80, pbeam=1e-100, lw=1.0)
    ws = words_for(text, d)
    d.set_align_text(' '.join(ws))
    d.start_utt(); d.process_raw(raw, full_utt=True); d.end_utt()
    d.set_alignment()
    d.start_utt(); d.process_raw(raw, full_utt=True); d.end_utt()
    out = []
    for word in d.get_alignment():
        for ph in word:
            out.append((ph.name, ph.start / 100, (ph.start + ph.duration) / 100))
    return out


def texts():
    T = {}
    for f in os.listdir('src'):
        if f.startswith('text_') and f.endswith('.json'):
            T.update(json.load(open('src/' + f)))
    return T


def main(argv):
    text = None
    if argv[:1] == ['--text']:
        text, argv = argv[1], argv[2:]
    T = None if text else texts()
    out_path = 'src/visemes.json'
    VIS = json.load(open(out_path)) if os.path.exists(out_path) else {}
    for path in argv:
        key = os.path.splitext(os.path.basename(path))[0]
        t = text or T.get(key)
        if not t:
            print('no script text for', key); continue
        raw = V.pcm(path)
        n = int(len(raw) / 2 / V.SR * V.FPS) + 1
        phones = align(raw, t)
        trk = list(V.track(phones, n))
        # same safety net as visemes.py: voice clearly sounding but aligner gave rest -> open mouth
        import lips, numpy as np
        e = lips.env(path); e = np.clip(e / np.percentile(e, 95), 0, 1)
        for i in range(min(n, len(e))):
            if trk[i] == 'X' and e[i] > 0.2:
                trk[i] = 'D' if e[i] > 0.6 else 'C'
        VIS[key] = ''.join(trk)
        print(key, len(phones), 'phones', VIS[key][:90])
    json.dump(VIS, open(out_path, 'w'), separators=(',', ':'))


if __name__ == '__main__':
    main(sys.argv[1:])
