import React from 'react';
import {AbsoluteFill, Img, staticFile, useCurrentFrame, useVideoConfig, Easing} from 'remotion';
import {Nugget, NugBust, Sam2, SamBust, Sprite, Line, NExpr, SExpr} from './Rig2';
import {tl, Cue} from './Episode';
import {AmbBed, Sfx, MusicBed} from './Sound';
import CAPS from './captions.json';

/* ------------------------------------------------------------------ */
/* Vertical 1080x1920 short. World = background pixels (1680 x 944).   */
/* ------------------------------------------------------------------ */
export const VW = 1080, VH = 1920;
export const WH = 944, WW = 1680;
export const K = VH / WH; // world -> screen at zoom 1
export const OL = '#1E1E1E';
export const FPS = 30;
export const V = (n: string) => (/^(DP|PC|HD)-/.test(n) ? `s13/${n}.wav` : /^TR[12E]-/.test(n) ? `trains2/${n}.wav` : /^NT\d?-/.test(n) ? `trains/${n}.wav` : /^NR-/.test(n) ? `newyear/${n}.wav` : /^(SU|SS)\d?-/.test(n) ? `suitcase/${n}.wav` : /^DJ-/.test(n) ? `dryjan/${n}.wav` : /^(EW2|QD|SD)-/.test(n) ? `jan7/${n}.wav` : /^(KN|KS)\d?-/.test(n) ? `knows/${n}.wav` : /^(FW|FS|FB)\d?-/.test(n) ? `fireworks/${n}.wav` : /^(DB|DS)\d?-/.test(n) ? `doorbell/${n}.wav` : /^(XM|XS)\d?-/.test(n) ? `xmas/${n}.wav` : /^(BT|BS|TK|EW)\d?-/.test(n) ? `bath/${n}.wav` : n.startsWith('R') ? `rules/${n}.wav` : `vet/${n}.wav`);

export type BG = 'car' | 'living' | 'kitchen' | 'waiting' | 'exam' | 'parking' | 'bath' | 'bedroom' | 'xmas' | 'xmas2' | 'xmasN' | 'door' | 'window' | 'yard' | 'yardD' | 'livingN' | 'livingNF' | 'bathN' | 'snow';

export const VStage: React.FC<{bg: BG; cx: number; cy?: number; zoom?: number; blur?: number; shake?: number; dim?: number; children?: React.ReactNode}> = ({
  bg, cx, cy: cyIn, zoom = 1, blur = 0, shake = 0, dim = 0, children,
}) => {
  const f = useCurrentFrame();
  const {width: FW, height: FH} = useVideoConfig();
  const cy = cyIn ?? (FW > FH ? WH * 0.62 : WH / 2); // horizontal: favour the floor, where the characters stand
  const s = Math.max(FH / WH, FW / WW) * zoom; // works for vertical (1080x1920) and horizontal (1920x1080)
  const hw = FW / 2 / s, hh = FH / 2 / s;
  const x = Math.min(WW - hw, Math.max(hw, cx));
  const y = Math.min(WH - hh, Math.max(hh, cy));
  const jx = 0, jy = 0; // no shaking (standing rule: only if agreed in advance)
  return (
    <AbsoluteFill style={{overflow: 'hidden', background: '#000'}}>
      <div style={{position: 'absolute', width: WW, height: WH, transformOrigin: '0 0',
        transform: `translate(${FW / 2 - x * s + jx}px, ${FH / 2 - y * s + jy}px) scale(${s})`}}>
        <Img src={staticFile(`kit2/bg_${bg}.png`)} style={{position: 'absolute', width: WW, height: WH, filter: blur ? `blur(${blur}px)` : undefined}} />
        {children}
      </div>
      {dim > 0 && <AbsoluteFill style={{background: `rgba(10,14,30,${dim})`}} />}
      <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 45%, rgba(0,0,0,0) 60%, rgba(0,0,0,0.35) 100%)'}} />
    </AbsoluteFill>
  );
};

/* slow push-in over a shot (Ken Burns), so no frame is ever frozen */
export const push = (t: number, a: number, b: number, z0 = 1, z1 = 1.07) => tl(t, a, b, z0, z1, Easing.inOut(Easing.quad));

/* ---------- word-by-word captions ---------- */
export const NO_SPOKEN_CAPTIONS = true;
export type CapClip = [clip: string, at: number];
const CAP = CAPS as Record<string, [string, number, number][]>;
export const Captions: React.FC<{t: number; clips: CapClip[]; y?: number}> = ({t, clips, y = 1540}) => {
  if (NO_SPOKEN_CAPTIONS) return null; // user 2026-12-04/05: no spoken-word captions in any video
  const {width: FW, height: FH} = useVideoConfig();
  const sz = FW > FH ? 0.6 : 1; // smaller words on horizontal (long-form)
  for (const [c, at] of clips) {
    const ws = CAP[c];
    if (!ws) continue;
    const rel = t - at;
    if (rel < ws[0][1] - 0.05 || rel > ws[ws.length - 1][2] + 0.25) continue;
    let i = ws.findIndex(([, a, b]) => rel >= a && rel < b);
    if (i < 0) i = ws.reduce((k, w, j) => (w[1] <= rel ? j : k), 0);
    let word = ws[i][0];
    // pair very short words with the next one so the caption doesn't flicker
    if (word.replace(/[^A-Za-z]/g, '').length <= 2 && ws[i + 1]) word = `${word} ${ws[i + 1][0]}`;
    const clean = word.replace(/["“”]/g, '').toUpperCase();
    const pop = tl(rel, ws[i][1], ws[i][1] + 0.08, 0.85, 1, Easing.out(Easing.back(3)));
    const hot = /[!?]$/.test(clean) || /NEVER|GUILT|TRAP|VET|DOOM|PINCH|RIDE|ELEVEN|SUBSCRIBE/.test(clean);
    return (
      <div style={{position: 'absolute', left: 40, right: 40, top: y, textAlign: 'center', transform: `scale(${pop})`}}>
        <span style={{fontFamily: 'Anton', fontSize: (clean.length > 9 ? 130 : 160) * sz, lineHeight: 1, color: hot ? '#FFE600' : '#fff',
          WebkitTextStroke: `${16 * sz}px ${OL}`, paintOrder: 'stroke fill', letterSpacing: 2}}>{clean}</span>
      </div>
    );
  }
  return null;
};

/* ---------- overlays ---------- */
const Tracker: React.FC<{active: number}> = ({active}) => (
  <div style={{position: 'absolute', top: 150, left: 0, right: 0, display: 'flex', justifyContent: 'center', gap: 14}}>
    {Array.from({length: 8}, (_, i) => (
      <div key={i} style={{width: 74, height: 74, borderRadius: 16, display: 'flex', alignItems: 'center', justifyContent: 'center',
        fontFamily: 'Anton', fontSize: 44, color: i + 1 === active ? OL : '#fff', background: i + 1 === active ? '#FFE600' : 'rgba(20,20,30,0.55)',
        border: `5px solid ${i + 1 === active ? OL : 'rgba(255,255,255,0.7)'}`}}>{i + 1}</div>
    ))}
  </div>
);

export const Title: React.FC<{t: number; a: number; b: number; top: string; big: string}> = ({t, a, b, top, big}) => {
  if (t < a || t > b) return null;
  const k = tl(t, a, a + 0.25, 0.6, 1, Easing.out(Easing.back(2)));
  const o = tl(t, b - 0.25, b, 1, 0);
  return (
    <div style={{position: 'absolute', top: 230, left: 50, right: 50, textAlign: 'center', transform: `scale(${k})`, opacity: o}}>
      <div style={{fontFamily: 'Anton', fontSize: 72, color: '#fff', WebkitTextStroke: `10px ${OL}`, paintOrder: 'stroke fill', lineHeight: 1.05}}>{top}</div>
      <div style={{fontFamily: 'Anton', fontSize: 110, color: '#FFE600', WebkitTextStroke: `12px ${OL}`, paintOrder: 'stroke fill', lineHeight: 1.05}}>{big}</div>
    </div>
  );
};

export const Tag: React.FC<{t: number; a: number; b: number; text: string; bg?: string; top?: number}> = ({t, a, b, text, bg = '#E63946', top = 140}) => {
  if (t < a || t > b) return null;
  const k = tl(t, a, a + 0.2, 0.5, 1, Easing.out(Easing.back(2.5)));
  return (
    <div style={{position: 'absolute', top, left: 0, right: 0, textAlign: 'center'}}>
      <span style={{display: 'inline-block', transform: `scale(${k}) rotate(-3deg)`, background: bg, color: '#fff', fontFamily: 'Anton', fontSize: 70,
        padding: '8px 34px', borderRadius: 18, border: `6px solid ${OL}`}}>{text}</span>
    </div>
  );
};

export const RuleCard: React.FC<{t: number; a: number; n: number; text: string; prefix?: string}> = ({t, a, n, text, prefix = 'RULE'}) => {
  const r = t - a;
  if (r < 0 || r > 1.5) return null;
  const k = tl(r, 0, 0.22, 0.6, 1, Easing.out(Easing.back(2)));
  const o = Math.min(tl(r, 0, 0.2, 0, 1), tl(r, 1.25, 1.5, 1, 0)); // fades in and out (soft cuts, 2026-12-04)
  return (
    <AbsoluteFill style={{background: 'radial-gradient(circle at 50% 45%, #2B2F5A 0%, #0E1530 80%)', alignItems: 'center', justifyContent: 'center', opacity: o}}>
      <div style={{transform: `scale(${k})`, textAlign: 'center', marginTop: -200}}>
        <div style={{fontFamily: 'Anton', fontSize: prefix.length > 4 ? 150 : 200, color: '#FFE600', lineHeight: 1, WebkitTextStroke: `14px ${OL}`, paintOrder: 'stroke fill'}}>{prefix} #{n}</div>
        <div style={{fontFamily: 'Anton', fontSize: 96, color: '#fff', marginTop: 20, WebkitTextStroke: `8px ${OL}`, paintOrder: 'stroke fill', lineHeight: 1.05}}>{text}</div>
      </div>
    </AbsoluteFill>
  );
};

const VetSign: React.FC<{p: number}> = ({p}) => (
  // world coords: slides through the car's side window
  <div style={{position: 'absolute', left: 1000, top: 40, width: 680, height: 430, overflow: 'hidden'}}>
    <div style={{position: 'absolute', left: 700 - p * 520, top: 70}}>
      <div style={{position: 'absolute', left: 105, top: 110, width: 16, height: 260, background: '#8A8F96', border: `4px solid ${OL}`}} />
      <div style={{position: 'relative', width: 230, height: 120, background: '#F4F6F8', border: `6px solid ${OL}`, borderRadius: 12, display: 'flex', alignItems: 'center', gap: 10, padding: '0 14px', boxSizing: 'border-box'}}>
        <div style={{position: 'relative', width: 56, height: 56, flexShrink: 0}}>
          <div style={{position: 'absolute', left: 19, top: 0, width: 18, height: 56, background: '#E63946', border: `3px solid ${OL}`}} />
          <div style={{position: 'absolute', left: 0, top: 19, width: 56, height: 18, background: '#E63946', border: `3px solid ${OL}`}} />
        </div>
        <div style={{fontFamily: 'Anton', fontSize: 36, lineHeight: 1, color: '#2563A8'}}>VET<br />CLINIC</div>
      </div>
    </div>
  </div>
);

export const Sparkles: React.FC<{x: number; y: number}> = ({x, y}) => {
  const f = useCurrentFrame();
  return <>{Array.from({length: 7}, (_, i) => (
    <div key={i} style={{position: 'absolute', left: x + Math.cos(i * 1.3 + f * 0.07) * 330, top: y + Math.sin(i * 2.1 + f * 0.07) * 300,
      fontSize: 70 + (i % 3) * 20, color: '#FFE600', WebkitTextStroke: `3px ${OL}`, transform: `scale(${0.8 + Math.sin(f * 0.3 + i) * 0.25})`}}>✦</div>
  ))}</>;
};

/* ------------------------------------------------------------------ */
/* Demo: Rule #1 "Listen to the voice" (~72 s)                          */
/* ------------------------------------------------------------------ */
const AT = {n02: 0.4, n03: 7.6, n05: 25.3, sam1: 30.4, n06: 31.9, sam2: 37.7, n07: 43.9, 'R1-O': 59.6};
export const SHORT1_SECONDS = 72;
const NL: Line[] = [['n02', AT.n02], ['n03', AT.n03], ['n05', AT.n05], ['n06', AT.n06], ['n07', AT.n07], ['R1-O', AT['R1-O']]];
const SL: Line[] = [['sam1', AT.sam1], ['sam2', AT.sam2]];
const CAPCLIPS: CapClip[] = Object.entries(AT) as CapClip[];

const Bust: React.FC<{t: number; expr: NExpr; h?: number; x?: number}> = ({t, expr, h = 600, x = 840}) => (
  <NugBust x={x} y={WH + 6} h={h} expr={expr} lines={NL} t={t} />
);
const SBust: React.FC<{t: number; expr: SExpr; h?: number}> = ({t, expr, h = 640}) => (
  <SamBust x={840} y={WH + 6} h={h} expr={expr} lines={SL} t={t} />
);

export const Short1: React.FC = () => {
  const f = useCurrentFrame();
  const t = f / FPS;
  const shot = (a: number, b: number) => t >= a && t < b;
  let scene: React.ReactNode = null;
  // wide shots (full-body characters): captions go under the feet; everything else is a close-up: captions above the head
  const WIDE: [number, number][] = [[0, 3.6], [10.2, 13.6], [52.6, 55.8]]; // lying-down shots keep captions at the top
  const capY = WIDE.some(([a, b]) => t >= a && t < b) ? 1700 : 330;

  if (shot(0, 3.6)) scene = (
    <VStage bg="car" cx={960} zoom={push(t, 0, 3.6)}>
      <VetSign p={tl(t, 1.9, 3.3, 0, 1, Easing.out(Easing.cubic))} />
      <Nugget x={860} y={805} h={400} pose="sit" expr={t < 1.0 ? 'neutral' : 'scared'} lines={NL} t={t} />
    </VStage>);
  else if (shot(3.6, 7.4)) scene = <VStage bg="car" cx={900} blur={6}><Bust t={t} expr="scared" h={640} /></VStage>;
  else if (shot(7.4, 10.2)) scene = <VStage bg="living" cx={840} zoom={push(t, 7.4, 10.2)} blur={5}><Bust t={t} expr="neutral" /></VStage>;
  else if (shot(10.2, 13.6)) scene = (
    <VStage bg="living" cx={850} zoom={push(t, 10.2, 13.6)}>
      <Sam2 x={1000} y={890} h={640} pose="keys" t={t} />
      <Nugget x={715} y={890} h={300} pose="sit" expr="suspicious" lines={NL} t={t} />
    </VStage>);
  else if (shot(13.6, 16.4)) scene = <VStage bg="car" cx={900} blur={6} zoom={push(t, 13.6, 16.4)}><Bust t={t} expr="suspicious" /></VStage>;
  else if (shot(16.4, 19.2)) scene = (
    <VStage bg="living" cx={840} zoom={push(t, 16.4, 19.2, 1.15, 1.25)}>
      <Sprite name="nug_poses_3" x={840} y={880} h={230} />
    </VStage>);
  else if (shot(19.2, 22.2)) scene = <VStage bg="living" cx={840} blur={5} zoom={push(t, 19.2, 22.2)}><Bust t={t} expr="determined" /></VStage>;
  else if (shot(22.2, 25.0)) scene = <VStage bg="car" cx={900} blur={6} zoom={push(t, 22.2, 25.0)}><Bust t={t} expr="suspicious" /></VStage>;
  else if (shot(25.0, 30.2)) scene = <VStage bg="living" cx={840} blur={5} zoom={push(t, 25.0, 30.2)}><Bust t={t} expr="neutral" /></VStage>;
  else if (shot(30.2, 31.8)) scene = <VStage bg="living" cx={840} blur={5}><SBust t={t} expr="neutral" /></VStage>;
  else if (shot(31.8, 34.6)) scene = <VStage bg="living" cx={840} blur={5} zoom={push(t, 31.8, 34.6)}><Bust t={t} expr="neutral" /></VStage>;
  else if (shot(34.6, 37.6)) scene = <VStage bg="car" cx={900} blur={6} zoom={push(t, 34.6, 37.6)}><Bust t={t} expr="scared" /></VStage>;
  else if (shot(37.6, 40.6)) scene = <VStage bg="living" cx={840} blur={5} zoom={push(t, 37.6, 40.6, 1, 1.08)}><SBust t={t} expr="happy" /><Sparkles x={790} y={420} /></VStage>;
  else if (shot(40.6, 43.8)) scene = <VStage bg="living" cx={840} cy={560} blur={5} zoom={push(t, 40.6, 43.8, 1.2, 1.3)}><SBust t={t} expr="happy" /><Sparkles x={790} y={420} /></VStage>;
  else if (shot(43.8, 46.6)) scene = <VStage bg="living" cx={840} blur={5} zoom={push(t, 43.8, 46.6)}><Bust t={t} expr="suspicious" /></VStage>;
  else if (shot(46.6, 49.6)) scene = <VStage bg="living" cx={840} blur={5} zoom={push(t, 46.6, 49.6)}><SBust t={t} expr="guilty" /></VStage>;
  else if (shot(49.6, 52.6)) scene = <VStage bg="kitchen" cx={840} blur={5} zoom={push(t, 49.6, 52.6)}><Bust t={t} expr="scared" /></VStage>;
  else if (shot(52.6, 55.8)) scene = (
    <VStage bg="exam" cx={900} zoom={push(t, 52.6, 55.8)}>
      <Nugget x={800} y={466} h={300} pose="sit" expr="scared" lines={NL} t={t} />
      <Sprite name="cast_0" x={1130} y={900} h={560} flip />
    </VStage>);
  else if (shot(55.8, 59.4)) scene = <VStage bg="exam" cx={840} blur={6} zoom={push(t, 55.8, 59.4)}><Bust t={t} expr="determined" /></VStage>;
  else if (shot(59.4, 63.2)) scene = <VStage bg="living" cx={840} blur={5} zoom={push(t, 59.4, 63.2)}><Bust t={t} expr="neutral" /></VStage>;
  else if (shot(63.2, 67.0)) scene = (
    <VStage bg="living" cx={560} zoom={push(t, 63.2, 67.0, 1.1, 1.18)}>
      <Sprite name="nug_poses_3" x={560} y={860} h={210} />
    </VStage>);
  else scene = (
    <AbsoluteFill style={{background: 'radial-gradient(circle at 50% 40%, #2B2F5A 0%, #0E1530 80%)'}}>
      <div style={{position: 'absolute', top: 330, left: 40, right: 40, textAlign: 'center', fontFamily: 'Anton', lineHeight: 1.05}}>
        <div style={{fontSize: 110, color: '#fff', WebkitTextStroke: `10px ${OL}`, paintOrder: 'stroke fill'}}>FOLLOW FOR</div>
        <div style={{fontSize: 190, color: '#FFE600', WebkitTextStroke: `14px ${OL}`, paintOrder: 'stroke fill'}}>RULE #2</div>
        <div style={{fontSize: 60, color: '#fff', marginTop: 30, opacity: 0.85}}>@NuggetvsHumans</div>
      </div>
      <div style={{position: 'absolute', left: 0, top: 0, width: WW, height: WH, transformOrigin: '0 0', transform: `translate(${VW / 2 - 840 * K}px, ${VH - WH * K}px) scale(${K})`}}>
        <NugBust x={840} y={WH + 6} h={520} expr="suspicious" lines={NL} t={t} />
      </div>
    </AbsoluteFill>);

  return (
    <AbsoluteFill style={{background: '#000'}}>
      {Object.entries(AT).map(([c, at]) => <Cue key={c} at={at} src={V(c)} />)}
      <Cue at={0} src="drone.wav" vol={0.15} />
      <Cue at={3.6} src="scratch.wav" vol={0.6} />
      <Cue at={25.0} src="whoosh.wav" vol={0.6} />
      <Cue at={37.6} src="boom.wav" vol={0.35} />
      <Cue at={67.0} src="boom.wav" vol={0.4} />
      <MusicBed until={SHORT1_SECONDS} />
      <AmbBed segs={[[0, 7.4, 'car'], [7.4, 13.6, 'living'], [13.6, 16.4, 'car'], [16.4, 22.2, 'living'], [22.2, 25, 'car'],
        [25, 49.6, 'living'], [49.6, 52.6, 'kitchen'], [52.6, 59.4, 'exam'], [59.4, 67, 'living']]} />
      <Cue at={10.4} src="jingle.wav" vol={0.35} />
      <Sfx at={52.7} name="sfx_slip" vol={0.45} />
      {scene}
      <Title t={t} a={0} b={2.3} top={'IF YOUR HUMAN SAYS'} big={'"WE\'RE GOING FOR A RIDE"…'} />
      <Tag t={t} a={30.2} b={31.8} text="NORMAL RIDE ✅" bg="#2E9E4F" />
      <Tag t={t} a={37.6} b={43.8} text="VET RIDE 🚨" />
      <Tag t={t} a={16.4} b={19.2} text="TRAPPED: 11 TIMES" bg="#2B2B2B" />
      {t < 67 && t >= 2.3 && <Captions t={t} clips={CAPCLIPS} y={capY} />}
      {t < 2.3 && <Captions t={t} clips={CAPCLIPS} y={1700} />}
      <RuleCard t={t} a={25.0} n={1} text="LISTEN TO THE VOICE" />
      {t < 67 && <div style={{position: 'absolute', top: 60, left: 0, right: 0, textAlign: 'center', fontFamily: 'Anton', fontSize: 40, color: 'rgba(255,255,255,0.75)', WebkitTextStroke: `4px ${OL}`, paintOrder: 'stroke fill'}}>@NuggetvsHumans</div>}
    </AbsoluteFill>
  );
};
