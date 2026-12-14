import React from 'react';
import {ShotSound} from './Sound';
import {AbsoluteFill, useCurrentFrame, useVideoConfig, Easing, Img} from 'remotion';
import {Nugget, NugBust, Sam2, SamBust, Sprite, Line, NExpr, SExpr, VetFace} from './Rig2';
import {tl, Cue} from './Episode';
import CAPS from './captions.json';
import LIPS from './lipsync.json';
import {VW, VH, WH, WW, K, OL, FPS, V, BG, VStage, push, Captions, CapClip, Title, Tag, RuleCard, Sparkles} from './VShort';

/* ------------------------------------------------------------------ */
/* Data-driven vertical Shorts for Vet Rules #2-#8.                     */
/* Each Short: hook -> rule card -> rule (existing audio) -> story ->   */
/* outro -> end card. Always at least 62.5 s (TikTok pays over 60 s).   */
/* Standing rules: no shaking, no step numbers, captions off faces.     */
/* ------------------------------------------------------------------ */

const CAP = CAPS as Record<string, [string, number, number][]>;
export const LEN = (c: string) => ((LIPS as Record<string, number[]>)[c]?.length ?? 30) / FPS;
const MIN_LEN = 62.5;

type Cap = 'top' | 'bot';
type Ov = 'bone' | 'sweat' | 'scent' | 'tears';
export type Spec =
  | {k: 'nb'; bg: BG; e: NExpr; tag?: string; tbg?: string; ov?: Ov}
  | {k: 'sb'; bg: BG; e: SExpr; tag?: string; tbg?: string; ov?: Ov}
  | {k: 'sc'; id: string; tag?: string; tbg?: string; ov?: Ov};
/* Fireworks: on the New Year's Eve night sets Sam wears the sparkly party shirt */
export const PARTY_BG = new Set<string>(['yard', 'livingN', 'livingNF', 'bathN']);
export const nb = (bg: BG, e: NExpr, x: Partial<{tag: string; tbg: string; ov: Ov}> = {}): Spec => ({k: 'nb', bg, e, ...x});
export const sb = (bg: BG, e: SExpr, x: Partial<{tag: string; tbg: string; ov: Ov; pj: boolean}> = {}): Spec => ({k: 'sb', bg, e, ...x});
export const sc = (id: string, x: Partial<{tag: string; tbg: string; ov: Ov}> = {}): Spec => ({k: 'sc', id, ...x});
export type CueW = [word: string | null, spec: Spec];
export type Seg = {clip: string; gap: number; who?: 'n' | 's' | 'v'; cues: CueW[]};

export type RuleDef = {
  n: number; card: string; titleTop: string; titleBig: string; next: [string, string]; titleY?: number;
  short?: boolean;
  segs: Seg[]; // segs[0] = hook, segs[ruleStart] begins the rule (card shown before it)
  ruleStart: number;
  prefix?: string; // rule card label, default 'RULE'
  music?: string; // music track in public/audio/music, default music_c (vet series)
  noCaps?: boolean; // no spoken-word captions (user, 2026-12-04: banners/tags stay)
};

/* ---------- props drawn in-house (world coordinates) ---------- */
/* a folded towel lying on the seat (drawn in-house): two soft stacked folds with stripes */
const Towel: React.FC<{x: number; y: number; w?: number}> = ({x, y, w = 280}) => {
  const h = w * 0.36;
  const stripes = (id: string) => (
    <pattern id={id} width="44" height="10" patternUnits="userSpaceOnUse">
      <rect width="44" height="10" fill="#D9BE8C" /><rect x="22" width="9" height="10" fill="#B48A50" /><rect x="31" width="5" height="10" fill="#C9A46A" />
    </pattern>);
  return (
    <svg style={{position: 'absolute', left: x - w / 2, top: y - h, width: w, height: h, overflow: 'visible'}} viewBox="0 0 280 100">
      <defs>{stripes('tw1')}{stripes('tw2')}</defs>
      <ellipse cx="140" cy="96" rx="132" ry="9" fill="rgba(0,0,0,0.22)" />
      <path d="M14 52 Q14 40 30 40 L250 40 Q266 40 266 52 L266 80 Q266 94 250 94 L30 94 Q14 94 14 80 Z" fill="url(#tw2)" stroke={OL} strokeWidth="5" />
      <path d="M22 18 Q22 6 38 6 L242 6 Q258 6 258 18 L258 50 Q258 64 242 64 L38 64 Q22 64 22 50 Z" fill="url(#tw1)" stroke={OL} strokeWidth="5" />
      <path d="M26 58 Q140 70 254 58" fill="none" stroke="rgba(110,80,40,0.45)" strokeWidth="4" />
      <ellipse cx="92" cy="30" rx="16" ry="8" fill="rgba(110,80,40,0.35)" />
    </svg>);
};
/* Nugget lying flat under the living-room couch: shadow under the couch, Nugget, then the couch cut-out on top */
const UnderCouch: React.FC<{t: number}> = () => (
  <>
    <svg style={{position: 'absolute', left: 0, top: 0, width: WW, height: WH}}>
      <polygon points="0,750 548,616 548,652 0,790" fill="rgba(20,14,10,0.6)" />
    </svg>
    <Sprite name="nug_poses_3" x={330} y={790} h={150} />
    <Img src={staticFile('kit2/fg_living_couch.png')} style={{position: 'absolute', left: 0, top: 0, width: WW, height: WH}} />
  </>
);
const Bone: React.FC<{x: number; y: number; s: number; rot?: number}> = ({x, y, s, rot = -20}) => (
  <div style={{position: 'absolute', left: x - s / 2, top: y - s * 0.2, width: s, height: s * 0.4, transform: `rotate(${rot}deg)`}}>
    {[[0, 0], [0, 0.5], [0.8, 0], [0.8, 0.5]].map(([a, b], i) => (
      <div key={i} style={{position: 'absolute', left: a * s, top: b * s * 0.4 - s * 0.05, width: s * 0.25, height: s * 0.25, borderRadius: '50%', background: '#F3E2C2', border: `${Math.max(3, s * 0.03)}px solid ${OL}`}} />
    ))}
    <div style={{position: 'absolute', left: s * 0.12, top: s * 0.1, width: s * 0.76, height: s * 0.2, background: '#F3E2C2', borderTop: `${Math.max(3, s * 0.03)}px solid ${OL}`, borderBottom: `${Math.max(3, s * 0.03)}px solid ${OL}`}} />
  </div>
);
const Belt: React.FC<{x: number; y: number; w: number}> = ({x, y, w}) => (
  <div style={{position: 'absolute', left: x - w / 2, top: y, width: w, height: 22, background: '#5B3A1E', border: `4px solid ${OL}`, borderRadius: 4}}>
    <div style={{position: 'absolute', left: w / 2 - 18, top: -6, width: 30, height: 26, border: `6px solid #E8C547`, borderRadius: 4, boxSizing: 'border-box', background: 'transparent'}} />
  </div>
);

/* full-screen route map (Rule #5) */
const RouteMap: React.FC<{hl: 'left' | 'right' | 'straight'}> = ({hl}) => {
  const {width: FW, height: FH} = useVideoConfig();
  if (FW > FH) return (
    <AbsoluteFill style={{background: '#6FB357'}}>
      <div style={{position: 'absolute', left: FW / 2 - (1080 * FH / 1920) / 2, top: 0, width: 1080, height: 1920, transformOrigin: '0 0', transform: `scale(${FH / 1920})`}}><RouteMapV hl={hl} /></div>
    </AbsoluteFill>);
  return <RouteMapV hl={hl} />;
};
const RouteMapV: React.FC<{hl: 'left' | 'right' | 'straight'}> = ({hl}) => {
  const f = useCurrentFrame();
  const glow = (on: boolean) => ({opacity: on ? 1 : 0.35, transform: `scale(${on ? 1 + Math.sin(f / 5) * 0.04 : 0.9})`});
  const box = (bg: string): React.CSSProperties => ({background: bg, border: `8px solid ${OL}`, borderRadius: 30, padding: '18px 26px', textAlign: 'center', fontFamily: 'Anton', color: '#fff', WebkitTextStroke: `6px ${OL}`, paintOrder: 'stroke fill'});
  return (
    <AbsoluteFill style={{background: '#9BD27A'}}>
      <div style={{position: 'absolute', left: 470, top: 300, width: 140, height: 1700, background: '#6B6F78', borderLeft: `8px solid ${OL}`, borderRight: `8px solid ${OL}`}} />
      <div style={{position: 'absolute', left: 0, top: 880, width: 1080, height: 140, background: '#6B6F78', borderTop: `8px solid ${OL}`, borderBottom: `8px solid ${OL}`}} />
      <div style={{position: 'absolute', left: 640, top: 1050, fontSize: 200}}>🌳</div>
      <div style={{position: 'absolute', left: 660, top: 1260, fontFamily: 'Anton', fontSize: 52, color: '#fff', WebkitTextStroke: `6px ${OL}`, paintOrder: 'stroke fill'}}>THE BIG TREE</div>
      <div style={{position: 'absolute', left: 40, top: 640, ...glow(hl === 'left')}}><div style={box('#2E9E4F')}><div style={{fontSize: 110}}>☀️</div><div style={{fontSize: 70}}>PARK</div></div></div>
      <div style={{position: 'absolute', right: 40, top: 640, ...glow(hl === 'right')}}><div style={box('#2563A8')}><div style={{fontSize: 110}}>🦴</div><div style={{fontSize: 70}}>PET STORE</div></div></div>
      <div style={{position: 'absolute', left: 330, top: 330, ...glow(hl === 'straight')}}><div style={box('#E63946')}><div style={{fontSize: 110}}>💀</div><div style={{fontSize: 70}}>THE PLACE</div></div></div>
      <div style={{position: 'absolute', left: 485, top: 1500, fontSize: 110, transform: 'rotate(-90deg)'}}>🚗</div>
    </AbsoluteFill>
  );
};

/* ---------- screen-space overlays ---------- */
export const Overlay: React.FC<{ov?: Ov; t: number}> = ({ov, t}) => {
  const f = useCurrentFrame();
  const {width: FW, height: FH} = useVideoConfig();
  const hz = FW > FH;
  if (!ov) return null;
  if (ov === 'bone') return (
    <div style={{position: 'absolute', left: 0, top: 0, width: VW, height: VH}}>
      <Bone x={FW / 2 + Math.sin(f / 8) * 10} y={(hz ? 0.2 : 0.31) * FH + Math.cos(f / 9) * 8} s={hz ? 200 : 260} rot={-12} />
    </div>);
  if (ov === 'sweat' || ov === 'tears') return (
    <>{[0, 1].map(i => <div key={i} style={{position: 'absolute', left: FW / 2 + (i ? 220 : -290), top: FH * (hz ? 0.35 : 0.4) + ((f * 3 + i * 40) % 90), fontSize: 90, opacity: 0.95}}>💧</div>)}</>);
  if (ov === 'scent') return (
    <>{[0, 1, 2].map(i => <div key={i} style={{position: 'absolute', left: FW * 0.12 + i * 170 + ((f * 2) % 40), top: FH * 0.43 - i * 60, fontSize: 120, color: '#9BE37A', WebkitTextStroke: `4px ${OL}`, opacity: 0.85}}>〰</div>)}</>);
  return null;
};

/* ---------- shot renderer ---------- */
type Ctx = {t: number; a: number; b: number; v: number; NL: Line[]; SL: Line[]; VL?: Line[]; zm?: number; zf?: number};
export const zoomOf = (c: Ctx, z = 1, dz = 0.07) => (c.zf ?? 1) * (c.zm ?? 1) * (c.v % 2 === 0 ? push(c.t, c.a, c.b, z, z + dz) : push(c.t, c.a, c.b, z + dz, z));

export const SCENES: Record<string, {cap: Cap; draw: (c: Ctx) => React.ReactNode}> = {
  car_towel: {cap: 'top', draw: c => (
    <VStage bg="car" cx={880} zoom={zoomOf(c)}>
      <Towel x={750} y={806} w={270} />
      <Nugget x={960} y={812} h={400} pose="sit" expr="suspicious" lines={c.NL} t={c.t} />
    </VStage>)},
  towel_close: {cap: 'top', draw: c => (
    <VStage bg="car" cx={750} cy={720} zoom={zoomOf(c, 1.6, 0.1)}>
      <Towel x={750} y={806} w={270} />
    </VStage>)},
  car_happy: {cap: 'top', draw: c => (
    <VStage bg="car" cx={960} zoom={zoomOf(c)}>
      <Nugget x={860} y={812} h={400} pose="sit" expr="happy" lines={c.NL} t={c.t} />
    </VStage>)},
  car_scared: {cap: 'top', draw: c => (
    <VStage bg="car" cx={960} zoom={zoomOf(c)}>
      <Nugget x={860} y={812} h={400} pose="sit" expr="scared" lines={c.NL} t={c.t} />
    </VStage>)},
  car_treat: {cap: 'top', draw: c => {
    const f = Math.round(c.t * FPS);
    return (
      <VStage bg="car" cx={900} zoom={zoomOf(c)}>
        <Nugget x={880} y={812} h={400} pose="sit" expr="suspicious" lines={c.NL} t={c.t} />
        <Bone x={735 + 0 * f} y={800} s={170} rot={-6} />
      </VStage>);
  }},
  couch_hide: {cap: 'top', draw: c => (
    <VStage bg="living" cx={380} cy={640} zoom={zoomOf(c, 1.2)}>
      <UnderCouch t={c.t} />
    </VStage>)},
  living_sam_stand: {cap: 'top', draw: c => (
    <VStage bg="living" cx={850} zoom={zoomOf(c)}>
      <Sam2 x={1000} y={895} h={640} pose="stand" t={c.t} happy />
      <Nugget x={715} y={895} h={300} pose="sit" expr="suspicious" lines={c.NL} t={c.t} />
    </VStage>)},
  sam_pants: {cap: 'bot', draw: c => (
    <VStage bg="living" cx={1000} cy={470} zoom={zoomOf(c, 1.25)}>
      <Sam2 x={1000} y={895} h={640} pose="stand" t={c.t} happy />
    </VStage>)},
  sam_belt: {cap: 'bot', draw: c => (
    <VStage bg="living" cx={1000} cy={470} zoom={zoomOf(c, 1.25)}>
      <Sam2 x={1000} y={895} h={640} pose="stand" t={c.t} happy />
      <Belt x={1000} y={BELT_Y} w={124} />
    </VStage>)},
  belt_close: {cap: 'top', draw: c => (
    <VStage bg="living" cx={1000} cy={BELT_Y + 20} zoom={zoomOf(c, 2.6, 0.15)}>
      <Sam2 x={1000} y={895} h={640} pose="stand" t={c.t} happy />
      <Belt x={1000} y={BELT_Y} w={124} />
    </VStage>)},
  fridge_wide: {cap: 'top', draw: c => (
    <VStage bg="kitchen" cx={1180} zoom={zoomOf(c)}>
      <Nugget x={1040} y={900} h={300} pose="sit" expr="suspicious" lines={c.NL} t={c.t} />
    </VStage>)},
  cal_close: {cap: 'bot', draw: c => {
    const p = tl(c.t, c.a + 0.2, c.a + 0.9, 0, 1, Easing.out(Easing.cubic));
    return (
      <VStage bg="kitchen" cx={1455} cy={195} zoom={zoomOf(c, 3.0, 0.2)}>
        <svg style={{position: 'absolute', left: 1418, top: 170, width: 80, height: 80, overflow: 'visible'}}>
          <ellipse cx={44} cy={40} rx={17} ry={12} fill="none" stroke="#E11" strokeWidth={3.5} strokeDasharray={120} strokeDashoffset={120 * (1 - p)} />
        </svg>
        <div style={{position: 'absolute', left: 1408, top: 252, fontFamily: 'Anton', fontSize: 12, color: '#E11', transform: 'rotate(-6deg)', opacity: p}}>NUGGET 9:30 💉</div>
      </VStage>);
  }},
  noodle: {cap: 'top', draw: c => (
    <VStage bg="parking" cx={800} zoom={zoomOf(c, 1.05)}>
      <Sam2 x={800} y={905} h={640} pose="carry" t={c.t} />
      <Sprite name="nug_poses_4" x={765} y={738} h={330} shadow={false} />
    </VStage>)},
  map_left: {cap: 'bot', draw: () => <RouteMap hl="left" />},
  map_right: {cap: 'bot', draw: () => <RouteMap hl="right" />},
  map_straight: {cap: 'bot', draw: () => <RouteMap hl="straight" />},
  waiting_empty: {cap: 'top', draw: c => <VStage bg="waiting" cx={840} zoom={zoomOf(c)} />},
  exam_empty: {cap: 'top', draw: c => <VStage bg="exam" cx={760} zoom={zoomOf(c)} />},
  car_sleep: {cap: 'top', draw: c => <VStage bg="car" cx={900} blur={6} zoom={zoomOf(c)}><NugBust x={840} y={WH + 6} h={600} expr="sleep" t={c.t} /></VStage>},
  parking_wide: {cap: 'top', draw: c => <VStage bg="parking" cx={1020} zoom={zoomOf(c)} />},
  parking_sniff: {cap: 'top', draw: c => (
    <VStage bg="parking" cx={880} zoom={zoomOf(c)}>
      <Nugget x={820} y={905} h={320} pose="sit" expr="suspicious" lines={c.NL} t={c.t} />
    </VStage>)},
  gerald_carrier: {cap: 'top', draw: c => (
    <VStage bg="waiting" cx={760} zoom={zoomOf(c, 1.1)}>
      <Sprite name="cast_2" x={760} y={585} h={230} />
    </VStage>)},
  gerald_close: {cap: 'top', draw: c => (
    <VStage bg="waiting" cx={840} blur={5} zoom={zoomOf(c, 1, 0.06)}>
      <Sprite name="cast_1" x={840} y={WH + 130} h={780} shadow={false} />
    </VStage>)},
  waiting_dogs: {cap: 'top', draw: c => (
    <VStage bg="waiting" cx={860} zoom={zoomOf(c)}>
      <Sprite name="cast_2" x={1000} y={585} h={200} />
      <Sprite name="cast_3" x={680} y={905} h={290} />
      <Nugget x={860} y={905} h={300} pose="sit" expr="scared" lines={c.NL} t={c.t} />
      <Sprite name="cast_4" x={1040} y={905} h={250} />
    </VStage>)},
  door_close: {cap: 'top', draw: c => <VStage bg="waiting" cx={1490} cy={420} zoom={zoomOf(c, 1.7, 0.1)} />},
  door_vet: {cap: 'bot', draw: c => (
    <VStage bg="waiting" cx={1490} cy={420} zoom={zoomOf(c, 1.7, 0.1)}>
      <VetFace x={1440} y={660} h={420} lines={c.VL ?? []} t={c.t} />
    </VStage>)},
  plant_hide: {cap: 'top', draw: c => (
    <VStage bg="waiting" cx={300} zoom={zoomOf(c, 1.05)}>
      <Nugget x={205} y={690} h={330} pose="sit" expr="suspicious" lines={c.NL} t={c.t} />
      <Img src={staticFile('kit2/fg_waiting_plant.png')} style={{position: 'absolute', left: 0, top: 0, width: WW, height: WH}} />
    </VStage>)},
  exam_table: {cap: 'top', draw: c => (
    <VStage bg="exam" cx={965} cy={510} zoom={zoomOf(c)}>
      <Nugget x={800} y={470} h={300} pose="sit" expr="scared" lines={c.NL} t={c.t} />
      <Sprite name="cast_0" x={1130} y={905} h={560} flip />
    </VStage>)},
  hat: {cap: 'bot', draw: c => (
    <VStage bg="exam" cx={840} cy={420} zoom={zoomOf(c, 1.05)}>
      <Sam2 x={840} y={905} h={640} pose="stand" t={c.t} />
      <Sprite name="nug_poses_0" x={846} y={300} h={210} rot={-6} shadow={false} />
    </VStage>)},
  vet_close: {cap: 'bot', draw: c => (
    <VStage bg="exam" cx={1000} blur={4} zoom={zoomOf(c, 1, 0.06)}>
      <VetFace x={1000} y={WH + 520} h={1350} lines={c.VL ?? []} t={c.t} />
    </VStage>)},
  starfish: {cap: 'top', draw: c => (
    <VStage bg="exam" cx={800} zoom={zoomOf(c, 1.1)}>
      <Sprite name="nug_poses_3" x={790} y={486} h={190} />
    </VStage>)},
  howl: {cap: 'top', draw: c => <VStage bg="exam" cx={840} blur={6} zoom={zoomOf(c)}><NugBust x={840} y={WH + 6} h={620} expr="howl" t={c.t} /></VStage>},
};
const BELT_Y = 895 - 640 * 0.47;

/* close-ups alternate between a normal and a tighter framing, so two close-ups in a row read as a cut, not a skip */
const ALT = (c: Ctx) => (c.v % 2 === 1 ? 1.2 : 1);
/* set dressing drawn behind close-ups on a given set (e.g. the Christmas tree) */
/* characters on the night set */
export const NIGHT = 'brightness(0.62) saturate(0.85) sepia(0.12)';
export const BG_EXTRA: Partial<Record<BG, () => React.ReactNode>> = {};
export const renderShot = (s: Spec, c: Ctx): {node: React.ReactNode; cap: Cap} => {
  if (s.k === 'nb') return {cap: 'top', node: (
    <VStage bg={s.bg} cx={840} blur={s.bg === 'car' ? 6 : 5} zoom={zoomOf({...c, zm: ALT(c)})}>
      {BG_EXTRA[s.bg]?.()}
      <div style={{position: 'absolute', left: 0, top: 0, filter: s.bg === 'xmasN' ? NIGHT : undefined}}><NugBust x={840} y={WH + 6} h={600} expr={s.e} lines={c.NL} t={c.t} seed={c.v} xmas={s.bg === 'xmas2' || s.bg === 'xmasN'} /></div>
    </VStage>)};
  if (s.k === 'sb') return {cap: 'top', node: (
    <VStage bg={s.bg} cx={840} blur={s.bg === 'car' ? 6 : 5} zoom={zoomOf({...c, zm: ALT(c)})}>
      {BG_EXTRA[s.bg]?.()}
      <div style={{position: 'absolute', left: 0, top: 0, filter: s.bg === 'xmasN' ? NIGHT : undefined}}><SamBust x={840} y={WH + 6} h={640} expr={s.e} lines={c.SL} t={c.t} xmas={s.bg.startsWith('xmas')} party={PARTY_BG.has(s.bg)} pj={(s as any).pj} /></div>
    </VStage>)};
  const S = SCENES[s.id];
  const bustLike = ['gerald_close', 'vet_close', 'howl', 'car_sleep'].includes(s.id);
  return {cap: S.cap, node: S.draw(bustLike ? {...c, zm: ALT(c)} : c)};
};


/* ---------- soft cuts (2026-12-04) ----------
   Between two close-ups of the same character on the same set the camera glides from one framing
   to the other (no pop). Any other cut is a quick dissolve. Both last TRANS s, centred on the cut. */
export const TRANS = 0.2;
const ease = (p: number) => (p <= 0 ? 0 : p >= 1 ? 1 : p * p * (3 - 2 * p));
const sameSetup = (x: Spec, y: Spec) => (x.k === 'nb' || x.k === 'sb') && x.k === y.k && (x as any).bg === (y as any).bg;
const bustZoom = (c: Ctx) => zoomOf({...c, zm: ALT(c)});
export const shotWithTransition = (shots: Shot[], cur: Shot, t: number, ctxOf: (s: Shot, zf?: number) => Ctx, curNode: React.ReactNode): React.ReactNode => {
  const i = shots.indexOf(cur), H = TRANS / 2;
  let A: Shot | null = null, B: Shot | null = null;
  if (i + 1 < shots.length && t > shots[i + 1].a - H) { A = cur; B = shots[i + 1]; }
  else if (i > 0 && t < cur.a + H) { A = shots[i - 1]; B = cur; }
  if (!A || !B || A.spec === B.spec && A.v === B.v) return curNode;
  const p = ease((t - (B.a - H)) / TRANS);
  if (sameSetup(A.spec, B.spec)) {
    // glide: show B's character, camera eases from A's framing to B's
    const ratio = bustZoom(ctxOf(A)) / bustZoom(ctxOf(B));
    const zf = ratio + (1 - ratio) * p;
    return renderShot(B.spec, ctxOf(B, zf)).node;
  }
  return (
    <>
      <AbsoluteFill>{renderShot(A.spec, ctxOf(A)).node}</AbsoluteFill>
      <AbsoluteFill style={{opacity: p}}>{renderShot(B.spec, ctxOf(B)).node}</AbsoluteFill>
    </>
  );
};

/* ---------- timeline ---------- */
type Shot = {a: number; b: number; spec: Spec; v: number};
type Plan = {at: Record<string, number>; shots: Shot[]; cardAt: number; outroEnd: number; endAt: number; total: number; hookEnd: number; NL: Line[]; SL: Line[]; VL: string[]};

export const wordStart = (clip: string, word: string, from: number): [number, number] => {
  const ws = CAP[clip] ?? [];
  const w = word.toLowerCase();
  for (let i = from; i < ws.length; i++) {
    if (w === '#' ? ws[i][0].includes('#') : ws[i][0].toLowerCase().replace(/[^a-z0-9.,?!']/g, '').startsWith(w.replace(/["]/g, ''))) return [ws[i][1], i + 1];
  }
  return [-1, from];
};

/* scenes with motion that must play once across their whole length (never re-cut into pieces) */
export const NO_SPLIT = new Set<string>();
export const plan = (d: RuleDef): Plan => {
  const at: Record<string, number> = {};
  const raw: {a: number; spec: Spec}[] = [];
  let t = 0.3, cardAt = 0, hookEnd = 0;
  d.segs.forEach((s, i) => {
    t += i === 0 ? 0 : s.gap;
    if (i === d.ruleStart) cardAt = t - 1.55;
    at[s.clip] = t;
    let from = 0;
    s.cues.forEach(([w, spec], j) => {
      if (w === null || j === 0) { raw.push({a: j === 0 ? (i === 0 ? 0 : t - s.gap * 0.5) : t, spec}); return; }
      const [ws, nx] = wordStart(s.clip, w, from);
      if (ws >= 0) { raw.push({a: t + ws - 0.05, spec}); from = nx; }
    });
    t += LEN(s.clip);
    if (i === 0) hookEnd = t;
  });
  const outroEnd = t;
  const endAt = outroEnd + 0.5;
  const total = Math.max(endAt + 3.2, d.short ? 0 : MIN_LEN);  /* short: quick trend videos under a minute */
  // shots: each lasts to the next; long ones are re-cut every ~3 s with alternating push
  const shots: Shot[] = [];
  raw.sort((x, y) => x.a - y.a).forEach((r, i, arr) => {
    const b = i + 1 < arr.length ? arr[i + 1].a : endAt;
    const dur = b - r.a;
    if (dur <= 0.05) return;
    if (dur < 0.7 && shots.length) { shots[shots.length - 1].b = b; return; }
    const n = dur > 4.4 && !(r.spec.k === 'sc' && NO_SPLIT.has(r.spec.id)) ? Math.ceil(dur / 3.2) : 1;
    for (let k = 0; k < n; k++) shots.push({a: r.a + (dur * k) / n, b: r.a + (dur * (k + 1)) / n, spec: r.spec, v: shots.length});
  });
  const NL: Line[] = [], SL: Line[] = [], VL: string[] = [];
  d.segs.forEach(s => {
    if (s.who === 'v') VL.push(s.clip);
    else if (s.who === 's') SL.push([s.clip, at[s.clip]]);
    else NL.push([s.clip, at[s.clip]]);
  });
  return {at, shots, cardAt, outroEnd, endAt, total, hookEnd, NL, SL, VL};
};
export const ruleSeconds = (d: RuleDef) => plan(d).total;

const EndCard: React.FC<{t: number; NL: Line[]; next: [string, string]}> = ({t, NL, next}) => (
  <AbsoluteFill style={{background: 'radial-gradient(circle at 50% 40%, #2B2F5A 0%, #0E1530 80%)'}}>
    <div style={{position: 'absolute', top: 330, left: 40, right: 40, textAlign: 'center', fontFamily: 'Anton', lineHeight: 1.05}}>
      <div style={{fontSize: 110, color: '#fff', WebkitTextStroke: `10px ${OL}`, paintOrder: 'stroke fill'}}>{next[0]}</div>
      <div style={{fontSize: next[1].length > 9 ? 150 : 190, color: '#FFE600', WebkitTextStroke: `14px ${OL}`, paintOrder: 'stroke fill'}}>{next[1]}</div>
      <div style={{fontSize: 60, color: '#fff', marginTop: 30, opacity: 0.85}}>@NuggetvsHumans</div>
    </div>
    <div style={{position: 'absolute', left: 0, top: 0, width: WW, height: WH, transformOrigin: '0 0', transform: `translate(${VW / 2 - 840 * K}px, ${VH - WH * K}px) scale(${K})`}}>
      <NugBust x={840} y={WH + 6} h={520} expr="suspicious" lines={NL} t={t} />
    </div>
  </AbsoluteFill>
);

export const RuleShort: React.FC<{d: RuleDef}> = ({d}) => {
  const f = useCurrentFrame();
  const t = f / FPS;
  const P = React.useMemo(() => plan(d), [d]);
  const shot = P.shots.find(s => t >= s.a && t < s.b) ?? P.shots[P.shots.length - 1];
  const VLl = P.VL.map(cl => [cl, P.at[cl]] as Line);
  const ctxOf = (s: Shot, zf = 1): Ctx => ({t, a: s.a, b: s.b, v: s.v, NL: P.NL, SL: P.SL, VL: VLl, zf});
  const r = renderShot(shot.spec, ctxOf(shot));
  const node = shotWithTransition(P.shots, shot, t, ctxOf, r.node);
  const inHook = t < P.hookEnd + 0.2;
  const capY = inHook ? 1700 : r.cap === 'top' ? 330 : 1700;
  const clips: CapClip[] = Object.entries(P.at) as CapClip[];
  const end = t >= P.endAt;
  return (
    <AbsoluteFill style={{background: '#000'}}>
      {Object.entries(P.at).map(([c, at]) => <Cue key={c} at={at} src={V(c)} />)}
      <Cue at={0} src="drone.wav" vol={0.13} />
      {d.card && <Cue at={P.cardAt} src="whoosh.wav" vol={0.6} />}
      <Cue at={P.endAt} src="boom.wav" vol={0.4} />
      <ShotSound shots={P.shots} endAt={P.endAt} total={P.total} music={d.music} />
      {t < P.endAt + TRANS && <>
        {node}
        <Overlay ov={shot.spec.ov} t={t} />
        {shot.spec.tag && !inHook && <Tag t={t} a={shot.a} b={shot.b} text={shot.spec.tag} bg={shot.spec.tbg} top={150} />}
        <div style={{position: 'absolute', left: 0, right: 0, top: (d.titleY ?? 230) - 230}}><Title t={t} a={0} b={Math.min(P.hookEnd, 4.5)} top={d.titleTop} big={d.titleBig} /></div>
        {!d.noCaps && <Captions t={t} clips={clips} y={capY} />}
        {d.card && <RuleCard t={t} a={P.cardAt} n={d.n} text={d.card} prefix={d.prefix} />}
        <div style={{position: 'absolute', top: 60, left: 0, right: 0, textAlign: 'center', fontFamily: 'Anton', fontSize: 40, color: 'rgba(255,255,255,0.75)', WebkitTextStroke: `4px ${OL}`, paintOrder: 'stroke fill'}}>@NuggetvsHumans</div>
      </>}
      {end && <AbsoluteFill style={{opacity: Math.min(1, (t - P.endAt) / TRANS)}}><EndCard t={t} NL={P.NL} next={d.next} /></AbsoluteFill>}
    </AbsoluteFill>
  );
};

/* ------------------------------------------------------------------ */
/* The seven rules                                                      */
/* ------------------------------------------------------------------ */
const G = 0.35;
export const RULES: RuleDef[] = [
  {n: 2, card: 'WATCH FOR THE SPECIAL TOWEL', titleTop: 'IF YOUR HUMAN PUTS', titleBig: 'THIS TOWEL IN THE CAR…', next: ['FOLLOW FOR', 'RULE #3'], ruleStart: 1, segs: [
    {clip: 'R2-H', gap: 0, cues: [[null, sc('car_towel')]]},
    {clip: 'n08', gap: 1.6, cues: [[null, nb('living', 'neutral')], ['Every', sc('towel_close')], ['old', nb('car', 'sad')], ['Mostly', nb('car', 'suspicious')],
      ['When', sb('car', 'guilty')], ['crime', sc('towel_close', {tag: 'CRIME SCENE 🚨'})], ['look', sb('living', 'guilty', {tag: 'NO EYE CONTACT', tbg: '#2B2B2B'})], ['Classic', nb('living', 'suspicious')]]},
    {clip: 'R2-S', gap: 0.6, cues: [[null, nb('living', 'neutral', {tag: 'TRUE STORY', tbg: '#2563A8'})], ['hid', sc('couch_hide')], ['Forty.', nb('living', 'scared', {tag: '40 MINUTES', tbg: '#2B2B2B'})],
      ['beach', sc('car_happy', {tag: 'THE BEACH?! 🏖️', tbg: '#2E9E4F'})], ['rolled', nb('car', 'happy', {tag: 'DEAD FISH 🐟', tbg: '#2E9E4F'})], ['still', nb('car', 'suspicious')], ['vet.', nb('car', 'scared')], ['towel', sc('towel_close')]]},
    {clip: 'R2-O', gap: 0.5, cues: [[null, nb('living', 'neutral')]]},
  ]},
  {n: 3, card: 'CHECK THE TIME', titleTop: 'IF YOUR HUMAN WEARS', titleBig: 'REAL PANTS ON A TUESDAY…', next: ['FOLLOW FOR', 'RULE #4'], ruleStart: 1, segs: [
    {clip: 'R3-H', gap: 0, cues: [[null, sc('living_sam_stand')]]},
    {clip: 'n09', gap: 1.6, cues: [[null, nb('kitchen', 'neutral')], ['Fun', nb('living', 'happy')], ['But', nb('kitchen', 'suspicious')], ['real', sc('sam_belt', {tag: 'REAL PANTS 👖'})],
      ['Humans', sb('kitchen', 'happy')], ['sometimes', sc('fridge_wide')], ['think', sc('cal_close')], ['doom', nb('kitchen', 'scared', {tag: 'DOOM'})]]},
    {clip: 'R3-S', gap: 0.6, cues: [[null, nb('living', 'neutral')], ['Weekend', sc('sam_pants', {tag: 'WEEKEND PANTS ✅', tbg: '#2E9E4F'})], ['nachos', nb('living', 'happy', {tag: 'NACHOS 🌮', tbg: '#2E9E4F'})], ['Tuesday', sc('sam_belt', {tag: 'TUESDAY PANTS 🚨'})],
      ['belt', sc('belt_close')], ['somewhere', sb('living', 'happy')], ['come', nb('living', 'suspicious')], ['plan.', nb('living', 'determined')]]},
    {clip: 'R3-O', gap: 0.5, cues: [[null, nb('living', 'neutral')]]},
  ]},
  {n: 4, card: 'NEVER TRUST A FREE TREAT', titleTop: 'IF YOUR HUMAN GIVES YOU', titleBig: 'A TREAT FOR NOTHING…', next: ['FOLLOW FOR', 'RULE #5'], ruleStart: 1, segs: [
    {clip: 'R4-H', gap: 0, cues: [[null, sc('car_treat')]]},
    {clip: 'n10', gap: 1.6, cues: [[null, nb('car', 'suspicious')], ['sit', nb('car', 'neutral', {tag: 'SIT ❌', tbg: '#2B2B2B'})], ['shake', nb('car', 'neutral', {tag: 'SHAKE ❌', tbg: '#2B2B2B'})],
      ['roll', nb('car', 'neutral', {tag: 'ROLL OVER ❌', tbg: '#2B2B2B'})], ['appears', nb('car', 'scared', {tag: 'FREE TREAT 🦴', tbg: '#B5651D'})], ['Why', nb('car', 'suspicious', {tag: 'FREE TREAT 🦴', tbg: '#B5651D'})], ['down', sb('car', 'guilty', {tag: 'DOWN PAYMENT 💸'})], ['paying', nb('car', 'scared', {ov: 'sweat'})]]},
    {clip: 'n11', gap: G, cues: [[null, nb('car', 'happy')], ["I'm", nb('car', 'neutral')], ['Low', nb('car', 'suspicious')]]},
    {clip: 'R4-S', gap: 0.6, cues: [[null, nb('living', 'neutral')], ['Look', nb('living', 'suspicious', {tag: 'FREE TREAT 🦴', tbg: '#B5651D'})], ['human.', sb('living', 'guilty')], ['away', sb('living', 'worried', {tag: 'GUILT'})],
      ['good', sb('living', 'happy', {tag: 'GUILT'})], ['#', nb('living', 'scared')], ['whisper', sb('living', 'guilty', {tag: 'MAXIMUM GUILT 🚨'})], ['Same', sb('living', 'guilty', {tag: 'BORROWED MY BED 🛏️', tbg: '#2B2B2B'})], ['Take', nb('car', 'happy')], ['know.', nb('car', 'suspicious')]]},
    {clip: 'R4-O', gap: 0.5, cues: [[null, nb('living', 'neutral')]]},
  ]},
  {n: 5, card: 'KNOW THE ROUTE', titleTop: 'THE ONLY MOVE THAT', titleBig: 'BEATS THE VET', next: ['FOLLOW FOR', 'RULE #6'], ruleStart: 1, segs: [
    {clip: 'R5-H', gap: 0, cues: [[null, sc('noodle')]]},
    {clip: 'n12', gap: 1.6, cues: [[null, nb('car', 'neutral')], ['Left', sc('map_left')], ['Right', sc('map_right')], ['straight', sc('map_straight')], ['slippery', sc('waiting_empty')], ['cold', sc('exam_empty')],
      ['smell', nb('car', 'sad')], ['If', sc('car_scared')], ['ninety', nb('car', 'determined', {tag: '90 SECONDS ⏱️'})], ['pretend', sc('car_sleep')], ['pee', nb('car', 'neutral')], ['Me?', nb('car', 'determined')],
      ['Full', sc('noodle', {tag: 'FULL NOODLE 🍝'})], ['science', nb('living', 'determined')]]},
    {clip: 'R5-S', gap: 0.6, cues: [[null, nb('living', 'neutral', {tag: 'ADVANCED NOODLE', tbg: '#2563A8'})], ['stages', sc('noodle')], ['soul', sc('noodle', {tag: 'THE SOUL 👻', tbg: '#2B2B2B'})], ['Sam', sb('parking', 'worried')],
      ['Okay,', nb('living', 'sad')], ['noise.', sb('parking', 'worried', {tag: 'THE OLD MAN NOISE 👴', tbg: '#2B2B2B'})], ['Then', nb('living', 'suspicious')], ['You,', nb('living', 'determined', {tag: 'YOU, SAM 🫵', tbg: '#2B2B2B'})], ['Worth', nb('living', 'happy')], ['Noodle', sc('noodle', {tag: 'NOODLE WITH PRIDE 🍝'})]]},
    {clip: 'R5-O', gap: 0.5, cues: [[null, nb('living', 'neutral')]]},
  ]},
  {n: 6, card: 'TRUST YOUR NOSE', titleTop: 'I CAN SMELL THE VET', titleBig: 'FROM THE PARKING LOT', next: ['FOLLOW FOR', 'RULE #7'], ruleStart: 1, segs: [
    {clip: 'R6-H', gap: 0, cues: [[null, sc('parking_sniff', {ov: 'scent'})]]},
    {clip: 'n13', gap: 1.6, cues: [[null, nb('parking', 'neutral')], ['Humans', sc('parking_wide')], ['Dog', nb('parking', 'determined', {tag: 'DOG FACT 🐶', tbg: '#2563A8'})], ['ten', nb('parking', 'happy', {tag: '10,000–100,000× BETTER', tbg: '#2563A8'})],
      ['Which', sc('parking_sniff', {ov: 'scent'})], ['cat', sc('gerald_carrier')], ['judging', sc('gerald_close')]]},
    {clip: 'n14', gap: G, cues: [[null, nb('waiting', 'sad', {tag: 'ALLERGIES', tbg: '#2B2B2B'})]]},
    {clip: 'R6-S', gap: 0.6, cues: [[null, sc('gerald_close', {tag: 'GERALD', tbg: '#2B2B2B'})], ['longer', nb('waiting', 'suspicious')], ['shake', sc('gerald_carrier')], ['sits', sc('gerald_close', {tag: 'MOB BOSS 🕶️', tbg: '#2B2B2B'})],
      ['bit', nb('waiting', 'scared')], ['treat.', sc('gerald_carrier', {tag: 'HE GOT A TREAT?!', tbg: '#2B2B2B'})], ['leave.', nb('waiting', 'suspicious')], ['#', nb('waiting', 'determined')], ['Judging', sc('gerald_close', {tag: 'JUDGING', tbg: '#2B2B2B'})]]},
    {clip: 'R6-O', gap: 0.5, cues: [[null, nb('waiting', 'neutral')]]},
  ]},
  {n: 7, card: 'NEVER LOOK AT THE DOOR', titleTop: 'IN THE VET WAITING ROOM', titleBig: 'NEVER LOOK AT…', next: ['FOLLOW FOR', 'THE LAST RULE'], ruleStart: 1, segs: [
    {clip: 'R7-H', gap: 0, cues: [[null, sc('waiting_dogs')]]},
    {clip: 'n15', gap: 1.6, cues: [[null, nb('waiting', 'suspicious')], ['door', sc('door_close')], ['Every', sc('waiting_dogs')], ['Not', nb('waiting', 'scared')], ['Please', nb('waiting', 'scared', {ov: 'sweat'})]]},
    {clip: 'vet1', gap: G, who: 'v', cues: [[null, sc('door_vet', {tag: '"NUGGET?"'})]]},
    {clip: 'n16', gap: G, cues: [[null, nb('waiting', 'sad')], ['Traitors', sc('waiting_dogs', {tag: 'TRAITORS', tbg: '#2B2B2B'})], ['Gerald', sc('gerald_close')], ['hate', nb('waiting', 'determined')]]},
    {clip: 'R7-S', gap: 0.6, cues: [[null, nb('waiting', 'neutral')], ['Rookie', nb('waiting', 'suspicious', {tag: 'ROOKIE MOVE', tbg: '#2B2B2B'})], ['Everyone', nb('waiting', 'determined')], ['plant', sc('plant_hide')], ['butt', sc('plant_hide', {tag: 'WHOLE BUTT OUT 🍑', tbg: '#2B2B2B'})],
      ['Everybody', nb('waiting', 'scared', {tag: 'EVERYBODY SAW', tbg: '#2B2B2B'})], ['Gerald', sc('gerald_close')], ['Neither', nb('waiting', 'sad')]]},
    {clip: 'R7-O', gap: 0.5, cues: [[null, nb('waiting', 'neutral')]]},
  ]},
  {n: 8, card: 'THE TABLE ALWAYS WINS', titleTop: 'EVERY DOG HAS TRIED TO', titleBig: 'ESCAPE THE VET TABLE', titleY: 1360, next: ['FOLLOW FOR', 'THE FULL STORY'], ruleStart: 1, segs: [
    {clip: 'R8-H', gap: 0, cues: [[null, sc('exam_table')]]},
    {clip: 'n17', gap: 1.6, cues: [[null, nb('exam', 'scared')], ['scramble', sc('exam_table')], ['head', sc('hat')], ['tried', nb('exam', 'determined')], ['vet', sc('exam_table')]]},
    {clip: 'vet2', gap: G, who: 'v', cues: [[null, sc('vet_close', {tag: '"THIS WON\'T HURT A BIT"', tbg: '#2563A8'})]]},
    {clip: 'n18', gap: 0.5, cues: [[null, nb('exam', 'sad')]]},
    {clip: 'n19', gap: 0.5, cues: [[null, sc('howl')], ['But', nb('exam', 'determined')]]},
    {clip: 'R8-S', gap: 0.6, cues: [[null, nb('exam', 'neutral')], ['starfish', sc('starfish')], ['hat', sc('hat')], ['ready.', sb('exam', 'worried')], ['thermometer,', sc('vet_close', {tag: 'THE THERMOMETER 🌡️', tbg: '#2563A8'})],
      ['#', nb('exam', 'scared')], ['world', nb('exam', 'happy', {tag: 'RECORD: 4 SECONDS 🏆', tbg: '#2E9E4F'})], ['That', nb('exam', 'determined')], ['And', nb('exam', 'scared', {tag: 'AND THE THERMOMETER 🌡️', tbg: '#2B2B2B'})]]},
    {clip: 'R8-O', gap: 0.5, cues: [[null, nb('living', 'neutral')]]},
  ]},
];
export const RuleShort2 = () => <RuleShort d={RULES[0]} />;
export const RuleShort3 = () => <RuleShort d={RULES[1]} />;
export const RuleShort4 = () => <RuleShort d={RULES[2]} />;
export const RuleShort5 = () => <RuleShort d={RULES[3]} />;
export const RuleShort6 = () => <RuleShort d={RULES[4]} />;
export const RuleShort7 = () => <RuleShort d={RULES[5]} />;
export const RuleShort8 = () => <RuleShort d={RULES[6]} />;

/* ------------------------------------------------------------------ */
/* Day 9 recap: panic -> 8 rule titles -> the real trap -> R9-O         */
/* ------------------------------------------------------------------ */
import {Sequence, Audio, staticFile} from 'remotion';
import CUTS from './recapcuts.json';
import VISJ from './visemes.json';
const VISM = VISJ as Record<string, string>;

type RSeg = {clip: string; key: string; from: number; to: number; gap: number; who?: 'n' | 's'; shot: Spec; tag?: string; card?: [number, string]};
const LIPSM = LIPS as Record<string, number[]>;
const CAPM = CAPS as Record<string, [string, number, number][]>;
const cutKey = (clip: string, from: number, to: number) => {
  const key = `${clip}~${from}`;
  if (!LIPSM[key]) {
    LIPSM[key] = (LIPSM[clip] ?? []).slice(Math.round(from * FPS), Math.round(to * FPS));
    if (VISM[clip]) VISM[key] = VISM[clip].slice(Math.round(from * FPS), Math.round(to * FPS));
    CAPM[key] = (CAPM[clip] ?? []).filter(w => w[1] >= from - 0.05 && w[2] <= to + 0.3).map(w => [w[0], w[1] - from, Math.min(w[2], to) - from]);
  }
  return key;
};
const RC = CUTS as Record<string, [number, number]>;
const RULE_TITLES: [string, number, string, Spec][] = [
  ['n05', 1, 'LISTEN TO THE VOICE', nb('living', 'suspicious')],
  ['n08', 2, 'WATCH FOR THE SPECIAL TOWEL', sc('towel_close')],
  ['n09', 3, 'CHECK THE TIME', sc('cal_close')],
  ['n10', 4, 'NEVER TRUST A FREE TREAT', sc('car_treat')],
  ['n12', 5, 'KNOW THE ROUTE', sc('noodle')],
  ['n13', 6, 'TRUST YOUR NOSE', sc('gerald_close')],
  ['n15', 7, 'NEVER LOOK AT THE DOOR', sc('waiting_dogs')],
  ['n17', 8, 'THE TABLE ALWAYS WINS', sc('exam_table')],
];
const full = (clip: string) => [0, LEN(clip)] as [number, number];
const RECAP: RSeg[] = [
  {clip: 'n02', ...(([f, t]) => ({from: f, to: t}))(full('n02')), key: '', gap: 0, shot: sc('car_scared')},
  ...RULE_TITLES.map(([clip, n, txt, shot], i) => ({clip, key: '', from: RC[clip][0], to: RC[clip][1], gap: i === 0 ? 0.6 : 0.35, shot, tag: `RULE #${n}`, card: [n, txt] as [number, string]})),
  {clip: 'sam3', key: '', from: 0, to: LEN('sam3'), gap: 0.7, who: 's', shot: sb('parking', 'proud')},
  {clip: 'n20', key: '', from: 0, to: LEN('n20'), gap: 0.35, shot: sc('parking_hug')},
  {clip: 'R9-O', key: '', from: 0, to: LEN('R9-O'), gap: 0.6, shot: nb('living', 'neutral')},
];
SCENES.parking_hug = {cap: 'top', draw: c => (
  <VStage bg="parking" cx={800} zoom={zoomOf(c, 1.05)}>
    <Sam2 x={880} y={900} h={600} pose="kneel" t={c.t} flip />
    <Nugget x={720} y={905} h={300} pose="sit" expr="happy" lines={c.NL} t={c.t} />
  </VStage>)};

export const planRecap = () => {
  let t = 0.3;
  const segs = RECAP.map(s => {
    t += s.gap;
    const key = s.from === 0 && Math.abs(s.to - LEN(s.clip)) < 0.01 ? s.clip : cutKey(s.clip, s.from, s.to);
    const r = {...s, key, at: t};
    t += s.to - s.from;
    return r;
  });
  const endAt = t + 0.5;
  return {segs, endAt, total: Math.max(endAt + 3.2, MIN_LEN)};
};
export const recapSeconds = () => planRecap().total;

export const RecapShort: React.FC = () => {
  const f = useCurrentFrame();
  const t = f / FPS;
  const P = React.useMemo(planRecap, []);
  const NL: Line[] = P.segs.filter(s => s.who !== 's' && s.who !== 'v').map(s => [s.key, s.at]);
  const SL: Line[] = P.segs.filter(s => s.who === 's').map(s => [s.key, s.at]);
  const idx = Math.max(0, P.segs.findIndex((s, i) => t < (P.segs[i + 1]?.at ?? P.endAt) - (P.segs[i + 1]?.gap ?? 0) * 0.5));
  const seg = P.segs[idx];
  const a = idx === 0 ? 0 : seg.at - seg.gap * 0.5;
  const b = (P.segs[idx + 1]?.at ?? P.endAt) - (P.segs[idx + 1]?.gap ?? 0) * 0.5;
  // split long segments (the twist) into ~3 s shots with alternating push
  const n = b - a > 4.4 ? Math.ceil((b - a) / 3.2) : 1;
  const k = Math.min(n - 1, Math.floor(((t - a) / (b - a)) * n));
  // global shot number (sum of earlier segments' shots), so close-up framing alternates on every cut
  const before = P.segs.slice(0, idx).reduce((acc, sg, i) => {
    const sa0 = i === 0 ? 0 : sg.at - sg.gap * 0.5;
    const sb0 = (P.segs[i + 1]?.at ?? P.endAt) - (P.segs[i + 1]?.gap ?? 0) * 0.5;
    return acc + (sb0 - sa0 > 4.4 ? Math.ceil((sb0 - sa0) / 3.2) : 1);
  }, 0);
  const sa = a + ((b - a) * k) / n, sbb = a + ((b - a) * (k + 1)) / n;
  let shot = seg.shot;
  if (seg.clip === 'n20' && k >= n - 1) shot = nb('parking', 'happy', {tag: "IT'S LOVE ❤️", tbg: '#E63946'});
  const VLr: Line[] = P.segs.filter(sg => sg.who === 'v').map(sg => [sg.key, sg.at]);
  const r = renderShot(shot, {t, a: sa, b: sbb, v: before + k, NL, SL, VL: VLr});
  // the same shots as a list, for soft cuts (glide / dissolve)
  const RS = React.useMemo(() => {
    const out: Shot[] = [];
    P.segs.forEach((sg, i) => {
      const a0 = i === 0 ? 0 : sg.at - sg.gap * 0.5;
      const b0 = (P.segs[i + 1]?.at ?? P.endAt) - (P.segs[i + 1]?.gap ?? 0) * 0.5;
      const n0 = b0 - a0 > 4.4 ? Math.ceil((b0 - a0) / 3.2) : 1;
      for (let kk = 0; kk < n0; kk++) {
        const sp = sg.clip === 'n20' && kk >= n0 - 1 ? nb('parking', 'happy', {tag: "IT'S LOVE ❤️", tbg: '#E63946'}) : sg.shot;
        out.push({a: a0 + ((b0 - a0) * kk) / n0, b: a0 + ((b0 - a0) * (kk + 1)) / n0, spec: sp, v: out.length});
      }
    });
    return out;
  }, [P]);
  const curS = RS.find(s => t >= s.a && t < s.b) ?? RS[RS.length - 1];
  const node = shotWithTransition(RS, curS, t, (s, zf = 1) => ({t, a: s.a, b: s.b, v: s.v, NL, SL, VL: VLr, zf}), r.node);
  const inHook = idx === 0;
  const capY = inHook ? 1700 : r.cap === 'top' ? 330 : 1700;
  const end = t >= P.endAt;
  return (
    <AbsoluteFill style={{background: '#000'}}>
      {P.segs.map(s => (
        <Sequence key={s.key} from={Math.round(s.at * FPS)} durationInFrames={Math.max(1, Math.round((s.to - s.from) * FPS) + 3)}>
          <Audio src={staticFile('audio/' + V(s.clip))} startFrom={Math.round(s.from * FPS)} />
        </Sequence>
      ))}
      <Cue at={0} src="drone.wav" vol={0.13} />
      {P.segs.filter(s => s.card).map(s => <Cue key={'w' + s.key} at={s.at - 0.15} src="whoosh.wav" vol={0.35} />)}
      <Cue at={P.endAt} src="boom.wav" vol={0.4} />
      <ShotSound shots={P.segs.map((sg, i) => ({a: i === 0 ? 0 : sg.at - sg.gap * 0.5, b: (P.segs[i + 1]?.at ?? P.endAt) - (P.segs[i + 1]?.gap ?? 0) * 0.5, spec: sg.shot}))} endAt={P.endAt} total={P.total} />
      {t < P.endAt + TRANS && <>
        {node}
        <Overlay ov={shot.ov} t={t} />
        {seg.tag && <Tag t={t} a={seg.at - 0.1} b={b} text={seg.tag} bg="#E63946" top={150} />}
        {shot.tag && <Tag t={t} a={sa} b={sbb} text={shot.tag} bg={shot.tbg} top={150} />}
        <Title t={t} a={0} b={Math.min(P.segs[1].at - 0.3, 4.5)} top="ALL 8 RULES" big="EVERY DOG WISHES YOU KNEW" />
        <Captions t={t} clips={P.segs.map(s => [s.key, s.at]) as CapClip[]} y={capY} />
        <div style={{position: 'absolute', top: 60, left: 0, right: 0, textAlign: 'center', fontFamily: 'Anton', fontSize: 40, color: 'rgba(255,255,255,0.75)', WebkitTextStroke: `4px ${OL}`, paintOrder: 'stroke fill'}}>@NuggetvsHumans</div>
      </>}
      {end && <AbsoluteFill style={{opacity: Math.min(1, (t - P.endAt) / TRANS)}}><EndCard t={t} NL={NL} next={['WATCH THE', 'FULL EPISODE']} /></AbsoluteFill>}
    </AbsoluteFill>
  );
};
