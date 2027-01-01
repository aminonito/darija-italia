"""Ricalcola l'aggancio sottotitoli-voce di un blocco con la posizione attesa (velocità costante) invece
della ricerca in avanti: utile quando Whisper sbaglia alcuni pezzi e l'aggancio normale deriva.
Uso: python3 scripts/fix_align.py episodes/<file>.py <BLOCCO>  → riscrive la cache ~/.cache/darija_align."""
import sys, os, re, json, hashlib, importlib.util
import numpy as np, soundfile as sf
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "engine"))
import align as A
from rapidfuzz import fuzz

ep_path, blk = sys.argv[1], sys.argv[2]
spec = importlib.util.spec_from_file_location("ep", ep_path); ep = importlib.util.module_from_spec(spec); spec.loader.exec_module(ep)
B = [b for b in ep.BLOCKS if b["audio"].startswith(blk + ".")][0]
text = B["text"].replace("\n", " ")
x, sr = sf.read(os.path.join(ep.AUDIO_DIR, B["audio"]))
if x.ndim == 2: x = x.mean(1)
x = x.astype(np.float32)
nz = np.where(np.abs(x) > 0.01)[0]; a0 = max(0, nz[0] - int(0.05 * sr)); x = x[a0: nz[-1] + int(0.15 * sr)]
ps, t0, t1 = A.pauses(x, sr); ch = A._chunks(ps, t0, t1)
x16 = A._resample16(x, sr); asr = A._asr()
tn, m = A._norm_map(text)
wstarts = [mm.start() for mm in re.finditer(r"\S+", text)]
segs = A._segments(ps, t0, t1); voiced = sum(b - a for a, b in segs) or 1.0
rate = len(tn) / voiced
def vbefore(t): return sum(max(0, min(b, t) - a) for a, b in segs)
cands = []
for i, (a, b) in enumerate(ch):
    st = asr.create_stream(); st.accept_waveform(16000, x16[int(a * 16000): int(b * 16000)]); asr.decode_stream(st)
    hyp, _ = A._norm_map(st.result.text); hyp = hyp.strip()
    if len(hyp) < 8: cands.append(None); continue
    exp = rate * vbefore(a); lo = max(0, int(exp - 180)); hi = min(len(tn), int(exp + rate * (b - a) + 180))
    r = fuzz.partial_ratio_alignment(hyp, tn[lo:hi])
    if r.score >= 60 and (r.dest_end - r.dest_start) > 0.4 * len(hyp):
        cands.append((lo + r.dest_start, lo + r.dest_end, r.score))
    else: cands.append(None)
# sequenza crescente più lunga
idx = [i for i, c in enumerate(cands) if c]
best = {}; prevp = {}
for j, i in enumerate(idx):
    best[i] = 1; prevp[i] = None
    for k in idx[:j]:
        if cands[k][1] <= cands[i][0] + 15 and best[k] + 1 > best[i]: best[i] = best[k] + 1; prevp[i] = k
keep = set()
if idx:
    i = max(idx, key=lambda q: best[q])
    while i is not None: keep.add(i); i = prevp[i]
anc = [cands[i] if i in keep else None for i in range(len(ch))]
out = []; last = 0
for k in range(len(ch) - 1):
    e, s = anc[k], anc[k + 1]
    if e and s: p = (e[1] + s[0]) / 2
    elif e: p = e[1]
    elif s: p = s[0]
    else: continue
    po = m[min(int(round(p)), len(m) - 1)]
    w = min(wstarts, key=lambda q: abs(q - po))
    if w <= last: continue
    out.append((ch[k][1], w)); last = w
print(f"{blk}: {len(ch)} pezzi, agganciati {len(keep)}, confini {len(out)}")
# stessa chiave della cache di align.align (audio già tagliato come in render16/check_sync)
key = hashlib.sha1(np.asarray(x, np.float32).tobytes() + text.encode() + str(sr).encode()).hexdigest()[:20]
cf = os.path.join(os.path.expanduser("~/.cache/darija_align"), key + ".json")
json.dump(out, open(cf, "w")); print("cache", cf)
