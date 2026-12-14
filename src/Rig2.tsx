import React from 'react';
import {AbsoluteFill, Img, staticFile, useCurrentFrame} from 'remotion';
import KIT from './kit2.json';
import BLEEPS from './bleeps.json';
import LIPS from './lipsync.json';
import VIS from './visemes.json';

type Meta = {w: number; h: number; bx: number; by: number; bw: number; bh: number};
const M = KIT as Record<string, Meta>;
const L = LIPS as Record<string, number[]>;
export const FPSR = 30;

/* ---------- voice level ---------- */
export type Line = [clip: string, at: number];
export const levelAt = (lines: Line[], t: number) => {
  for (const [c, at] of lines) {
    const env = L[c];
    if (!env) continue;
    const i = Math.floor((t - at) * FPSR);
    if (i >= 0 && i < env.length) return env[i];
  }
  return 0;
};
export const speaking = (lines: Line[], t: number) => {
  for (const [c, at] of lines) {
    const env = L[c];
    if (env && t >= at && t < at + env.length / FPSR) return true;
  }
  return false;
};

/* ---------- a sprite placed by its bottom-centre ---------- */
export const Sprite: React.FC<{
  name: string; x: number; y: number; h: number; flip?: boolean; rot?: number;
  sx?: number; sy?: number; shadow?: boolean; opacity?: number; origin?: 'bottom' | 'center';
}> = ({name, x, y, h, flip, rot = 0, sx = 1, sy = 1, shadow = true, opacity = 1, origin = 'bottom'}) => {
  const m = M[name];
  const sc = h / m.bh;
  const W = m.w * sc, H = m.h * sc;
  const left = x - (m.bx + m.bw / 2) * sc;
  const top = y - (m.by + m.bh) * sc;
  const ox = (m.bx + m.bw / 2) * sc, oy = origin === 'bottom' ? (m.by + m.bh) * sc : (m.by + m.bh / 2) * sc;
  return (
    <>
      {shadow && (
        <div style={{position: 'absolute', left: x - m.bw * sc * 0.42 * sx, top: y - 12, width: m.bw * sc * 0.84 * sx, height: 24,
          borderRadius: '50%', background: 'rgba(0,0,0,0.22)', filter: 'blur(4px)', opacity}} />
      )}
      <Img src={staticFile(`kit2/${name}.png`)} style={{
        position: 'absolute', left, top, width: W, height: H, opacity,
        transformOrigin: `${ox}px ${oy}px`,
        transform: `rotate(${rot}deg) scale(${(flip ? -1 : 1) * sx}, ${sy})`,
      }} />
    </>
  );
};

/* ---------- bleeps: "#$%!" over the speaker's mouth while a swear is bleeped ---------- */
const BL = BLEEPS as Record<string, [number, number][]>;
export const bleepOn = (lines: Line[], t: number) => {
  for (const [c, at] of lines) for (const [a, b] of BL[c] ?? []) if (t - at >= a - 0.03 && t - at <= b + 0.08) return true;
  return false;
};
/* fx, fy: the mouth as a share of the sprite image's width / height */
export const BleepMouth: React.FC<{name: string; x: number; y: number; h: number; fx: number; fy: number}> = ({name, x, y, h, fx, fy}) => {
  const m = M[name]; const sc = h / m.bh;
  const px = x - (m.bx + m.bw / 2) * sc + fx * m.w * sc, py = y - (m.by + m.bh) * sc + fy * m.h * sc;
  const fs = h * 0.1;
  return (
    <div style={{position: 'absolute', left: px, top: py, transform: 'translate(-50%, -50%) rotate(-6deg)', background: '#FFFFFF', border: `${fs * 0.09}px solid #1E1E1E`,
      borderRadius: fs * 0.35, padding: `${fs * 0.05}px ${fs * 0.22}px`, fontFamily: 'Anton', fontSize: fs, lineHeight: 1.1, color: '#E63946', whiteSpace: 'nowrap',
      WebkitTextStroke: `${fs * 0.05}px #1E1E1E`, paintOrder: 'stroke fill', boxShadow: '0 4px 0 rgba(0,0,0,0.25)'}}>#$%!</div>
  );
};
export const PUPPET3 = true;
const NUG3F_MOUTH: Record<string, {fx: number; fy: number}> = {'talk_nug3fsb_': {fx: 0.518, fy: 0.437}, 'talk_nug3fsx_': {fx: 0.518, fy: 0.437}, 'talk_nug3fbx_': {fx: 0.518, fy: 0.438}};
const NUG3_MOUTH = {fx: 0.499, fy: 0.649};
const NUG_MOUTH = {fx: 0.52, fy: 0.645}, SAM_MOUTH = {fx: 0.505, fy: 0.67};

/* ---------- Nugget ---------- */
export type NExpr = 'neutral' | 'happy' | 'scared' | 'suspicious' | 'sad' | 'determined' | 'sleep' | 'howl'
  | 'angry' | 'shocked' | 'smug' | 'embarrassed' | 'unimpressed' | 'excited';
/* new heads (2026-12-07, Canva MAHdGBawE5k): until their frames are built, each falls back to the closest old one */
const N_FALLBACK: Partial<Record<NExpr, NExpr>> = {angry: 'determined', shocked: 'scared', smug: 'suspicious', embarrassed: 'sad', unimpressed: 'suspicious', excited: 'happy'};
const N_EXPR: Record<NExpr, string> = {
  neutral: 'nug_mouth_0', happy: 'nug_expr_1', scared: 'nug_expr_2', suspicious: 'nug_expr_3',
  sad: 'nug_expr_4', determined: 'nug_expr_5', sleep: 'nug_expr_6', howl: 'nug_expr_7',
  angry: 'nug_expr_5', shocked: 'nug_expr_2', smug: 'nug_expr_3', embarrassed: 'nug_expr_4', unimpressed: 'nug_expr_3', excited: 'nug_expr_1',
};
const N_MOUTH = ['nug_mouth_0', 'nug_mouth_1', 'nug_mouth_2', 'nug_mouth_3', 'nug_mouth_4'];

/* mouth from voice loudness, animated "on twos" (a new mouth every 2 frames) like TV cartoons */
const mouthIndex = (lines: Line[], t: number, f: number) => {
  const tq = t - ((f % 2) / FPSR);
  const lv = (levelAt(lines, tq) + levelAt(lines, tq - 1 / FPSR)) / 2;
  if (lv < 0.1) return 0;
  if (lv < 0.32) return 1;
  const cyc = [2, 2, 4, 2, 3];
  return cyc[Math.floor(f / 6) % cyc.length];
};
/* phoneme lip sync (visemes.py): one mouth shape per frame, A-H + X (rest). null = clip has no track */
const VS = VIS as Record<string, string>;
export const visemeAt = (lines: Line[], t: number): string | null => {
  for (const [c, at] of lines) {
    const v = VS[c];
    if (!v) continue;
    const i = Math.floor((t - at) * FPSR);
    if (i >= 0 && i < v.length) return v[i];
  }
  return null;
};
// until the 9-shape heads exist, show the closest of the current 5 (0 closed, 1 small open, 2 wide, 3 round, 4 teeth)
const V2N: Record<string, number> = {X: 0, A: 0, B: 4, C: 1, D: 2, E: 3, F: 3, G: 4, H: 1};
const V2S: Record<string, number> = {X: 0, A: 0, B: 1, C: 1, D: 2, E: 2, F: 1, G: 1, H: 1};
const TALKERS = new Set(['neutral', 'suspicious', 'sad', 'determined', 'scared', 'happy', 'angry', 'shocked', 'smug', 'embarrassed', 'unimpressed', 'excited']);
const pickHead = (expr0: NExpr, lines: Line[], t: number, f: number, seed: number, pre = 'talk_nug_') => {
  const expr: NExpr = N_FALLBACK[expr0] && !M[`${pre}${expr0}_X`] && !M[`${pre}${expr0}_0`] ? N_FALLBACK[expr0]! : expr0;
  const vz = visemeAt(lines, t);
  if (vz && TALKERS.has(expr)) {
    if (M[`${pre}${expr}_${vz}`]) return `${pre}${expr}_${vz}`;
    const remap: Record<string, number[]> = {sad: [0, 3, 4, 3, 4], determined: [0, 1, 4, 4, 2], scared: [0, 1, 2, 3, 2]};
    const k0 = V2N[vz];
    return `${pre}${expr}_${remap[expr] ? remap[expr][k0] : k0}`;
  }
  const talking = speaking(lines, t);
  const k = talking ? mouthIndex(lines, t, f) : 0;
  if (TALKERS.has(expr)) {
    const remap: Record<string, number[]> = {sad: [0, 3, 4, 3, 4], determined: [0, 1, 4, 4, 2], scared: [0, 1, 2, 3, 2]};
    const kk = remap[expr] ? remap[expr][k] : k;
    // blinks disabled 2026-12-03: the blink drawings show ghosted open eyes and read as a glitch
    return `${pre}${expr}_${kk}`;
  }
  return N_EXPR[expr];
};

/** Head-and-shoulders Nugget (talking head / reaction close-up). x = centre, y = bottom edge */
export const NugBust: React.FC<{x: number; y: number; h: number; expr?: NExpr; lines?: Line[]; t: number; rot?: number; flip?: boolean; seed?: number; xmas?: boolean}> = ({
  x, y, h, expr = 'neutral', lines = [], t, rot = 0, flip, seed = 0, xmas,
}) => {
  const f = useCurrentFrame();
  // PUPPET3 (2026-12-06): layered Nugget busts (head + outfit + mouth from separate Canva parts)
  const name = pickHead(expr, lines, t, f, seed, PUPPET3 ? (xmas ? 'talk_nug3x_' : 'talk_nug3b_') : (xmas ? 'talk_nugx_' : 'talk_nug_'));
  const hh = h * (xmas ? 1.133 : 1.107), yy = y + h * (xmas ? 0.133 : 0.107);   // same head size and place as the old busts
  const breathe = Math.sin(f / 22) * 0.003;
  return <><Sprite name={name} x={x} y={yy} h={hh} rot={rot} sy={1 + breathe} flip={flip} shadow={false} />{bleepOn(lines, t) && <BleepMouth name={name} x={x} y={yy} h={hh} {...(PUPPET3 ? NUG3_MOUTH : NUG_MOUTH)} />}</>;
};

/** Full-body Nugget. pose: sit | stand | walk | lie | noodle | beg */
export type NPose = 'sit' | 'stand' | 'walk' | 'lie' | 'noodle' | 'beg' | 'sleep' | 'box' | 'jump';
const N_POSE: Record<NPose, string> = {sit: 'nug_poses_0', stand: 'nug_poses_1', walk: 'nug_poses_2', lie: 'nug_poses_3', noodle: 'nug_poses_4', beg: 'nug_poses_5',
  sleep: 'nug_poses_3', box: 'nug_poses_0', jump: 'nug_poses_5'};
/* where the talking head sits on a body: width as a share of the body width, offsets as shares of body w/h */
const HEADBOX: Record<string, {w: number; dx: number; dy: number}> = {nug_xmas_1: {w: 1.0, dx: 0, dy: 0}, nug_xmas_5: {w: 0.78, dx: 0, dy: 0}};
/* Christmas sweater poses (nug_xmas: 0 stand, 1 sit, 2 flat, 3 asleep, 4 jumping up, 5 in a box) */
const NX_POSE: Record<NPose, string> = {sit: 'nug_xmas_1', stand: 'nug_xmas_0', walk: 'nug_xmas_0', lie: 'nug_xmas_2', noodle: 'nug_xmas_2', beg: 'nug_xmas_4',
  sleep: 'nug_xmas_3', box: 'nug_xmas_5', jump: 'nug_xmas_4'};

export const Nugget: React.FC<{x: number; y: number; h: number; pose?: NPose; expr?: NExpr; lines?: Line[]; t: number; flip?: boolean; rot?: number; hop?: number; shake?: number; seed?: number; xmas?: boolean; still?: boolean}> = ({
  x, y, h, pose = 'sit', expr, lines = [], t, flip, rot = 0, hop = 0, shake = 0, seed = 0, xmas, still,
}) => {
  const f = useCurrentFrame();
  const breathe = Math.sin(f / 22) * 0.005;
  const walkBob = pose === 'walk' && !still ? Math.abs(Math.sin(f / 4)) * h * 0.03 : 0;  /* still: walking pose, no bob */
  const jitter = 0; // no shaking (standing rule)
  const yy = y - hop - walkBob;
  // PUPPET3: sitting / in-box Nugget = one layered sprite (headless body + head + mouth); only the mouth changes
  if (PUPPET3 && (pose === 'sit' || (xmas && pose === 'box'))) {
    const pre = 'talk_nug3f' + (pose === 'box' ? 'bx' : xmas ? 'sx' : 'sb') + '_';
    const nm = pickHead(expr ?? 'neutral', lines, t, f, seed, pre);
    const mm = M[nm];
    return (<>
      <Sprite name={nm} x={x} y={yy} h={h} flip={flip} rot={rot} sy={1 + breathe} />
      {bleepOn(lines, t) && mm && <BleepMouth name={nm} x={x} y={yy} h={h} {...NUG3F_MOUTH[pre] } />}
    </>);
  }
  const body = xmas ? NX_POSE[pose] : N_POSE[pose];
  const m = M[body];
  const sc = h / m.bh;
  // sitting front view: swap the head for the talking / expression bust
  const headOn = (pose === 'sit' || (xmas && pose === 'box')) && (expr || lines.length);
  const HB = HEADBOX[body];
  const headName = headOn ? pickHead(expr ?? 'neutral', lines, t, f, seed, xmas ? 'talk_nugxb_' : 'talk_nug_') : '';
  const headW = m.bw * sc * (HB ? HB.w : 1.0);
  const hm = headOn ? M[headName] : null;
  const headH = hm ? headW * (hm.bh / hm.bw) : 0;
  return (
    <>
      <Sprite name={body} x={x + jitter} y={yy} h={h} flip={flip} rot={rot} sy={1 + breathe} />
      {hm && (
        <div style={{position: 'absolute', left: 0, top: 0}}>
          <Sprite name={headName} x={x + jitter + (HB ? HB.dx * m.bw * sc : 0)} y={yy - h * (1 + breathe) + headH * 1.02 + (HB ? HB.dy * h : 0)} h={headH} flip={flip} rot={rot} shadow={false} />
          {bleepOn(lines, t) && <BleepMouth name={headName} x={x + jitter + (HB ? HB.dx * m.bw * sc : 0)} y={yy - h * (1 + breathe) + headH * 1.02 + (HB ? HB.dy * h : 0)} h={headH} {...NUG_MOUTH} />}
        </div>
      )}
    </>
  );
};

/* ---------- Sam ---------- */
export type SExpr = 'neutral' | 'happy' | 'guilty' | 'worried' | 'proud';
const S_EXPR: Record<SExpr, string> = {neutral: 'sam_expr_0', happy: 'sam_expr_3', guilty: 'sam_expr_4', worried: 'sam_expr_5', proud: 'sam_expr_6'};
export const SamBust: React.FC<{x: number; y: number; h: number; expr?: SExpr; lines?: Line[]; t: number; flip?: boolean; xmas?: boolean; party?: boolean; pj?: boolean}> = ({x, y, h, expr = 'neutral', lines = [], t, flip, xmas, party, pj}) => {
  const f = useCurrentFrame();
  const P = PUPPET3 ? (pj ? 'talk_sam3j_' : party ? 'talk_sam3p_' : xmas ? 'talk_sam3x_' : 'talk_sam3_') : (xmas ? 'talk_samx_' : 'talk_sam_');
  const vz = visemeAt(lines, t);
  /* party busts carry 120 px of headroom for the hat above the 459 px bust (kit3_samvet PARTY_PAD): same face size, mouth spot shifted */
  const hh = party ? h * 579 / 459 : h, MO = party ? {fx: SAM_MOUTH.fx, fy: (SAM_MOUTH.fy * 459 + 120) / 579} : SAM_MOUTH;
  if (vz) {
    const nm = M[`${P}${expr}_${vz}`] ? `${P}${expr}_${vz}` : `${P}${expr}_${V2S[vz]}`;
    return <><Sprite name={nm} x={x} y={y} h={hh} flip={flip} sy={1 + Math.sin(f / 22) * 0.003} shadow={false} />{bleepOn(lines, t) && <BleepMouth name={nm} x={x} y={y} h={hh} {...MO} />}</>;
  }
  const talking = speaking(lines, t);
  const k = talking ? Math.min(2, mouthIndex(lines, t, f)) : 0;
  let name = `${P}${expr}_${k}`;
  return <><Sprite name={name} x={x} y={y} h={hh} flip={flip} sy={1 + Math.sin(f / 22) * 0.003} shadow={false} />{bleepOn(lines, t) && <BleepMouth name={name} x={x} y={y} h={hh} {...MO} />}</>;
};
export type SPose = 'stand' | 'walk' | 'kneel' | 'keys' | 'carry' | 'wave';
/* Christmas: Sam2 with xmas -> sam_xmas_<n> (same pose order) */
const S_POSE: Record<SPose, string> = {stand: 'sam_poses_0', walk: 'sam_poses_1', kneel: 'sam_poses_2', keys: 'sam_poses_3', carry: 'sam_poses_4', wave: 'sam_poses_5'};
export const Sam2: React.FC<{x: number; y: number; h: number; pose?: SPose; t: number; flip?: boolean; lines?: Line[]; happy?: boolean; xmas?: boolean; party?: boolean; still?: boolean}> = ({x, y, h, pose = 'stand', t, flip, lines = [], happy, xmas, party, still}) => {
  const f = useCurrentFrame();
  const walkBob = pose === 'walk' && !still ? Math.abs(Math.sin(f / 5)) * h * 0.015 : 0;
  const name = party ? S_POSE[pose].replace('sam_poses_', 'sam_party_') : xmas ? S_POSE[pose].replace('sam_poses_', 'sam_xmas_') : happy && M[S_POSE[pose] + '_happy'] ? S_POSE[pose] + '_happy' : S_POSE[pose];
  /* the party art has a cone hat sticking up above his hair, so the sprite is 8% taller for the same body size */
  return <Sprite name={name} x={x} y={y - walkBob} h={party ? h * 1.08 : h} flip={flip} sy={1 + Math.sin(f / 22) * 0.006} />;
};

/* the vet: mouth opens with her voice lines (cast0_talk_0/1/2) */
export const VetFace: React.FC<{x: number; y: number; h: number; lines?: Line[]; t: number; flip?: boolean}> = ({x, y, h, lines = [], t, flip}) => {
  const f = useCurrentFrame();
  const vz = visemeAt(lines, t);
  const VP = PUPPET3 ? 'cast3_talk_' : 'cast0_talk_';
  const k = vz && M[`${VP}${vz}`] ? vz : speaking(lines, t) ? Math.min(2, mouthIndex(lines, t, f)) : 0;
  return <Sprite name={`${VP}${k}`} x={x} y={y} h={h} flip={flip} shadow={false} />;
};

/* ---------- set + camera ---------- */
export type BG = 'car' | 'living' | 'kitchen' | 'waiting' | 'exam' | 'parking' | 'xmas' | 'xmas2' | 'xmasN';
export const Stage: React.FC<{bg: BG; cx?: number; cy?: number; zoom?: number; shake?: number; children?: React.ReactNode; tint?: string; blur?: number}> = ({
  bg, cx = 960, cy = 540, zoom = 1, shake = 0, children, tint, blur = 0,
}) => {
  const f = useCurrentFrame();
  const hw = 960 / zoom, hh = 540 / zoom;
  const x = Math.min(1920 - hw, Math.max(hw, cx));
  const y = Math.min(1080 - hh, Math.max(hh, cy));
  const sx = 0, sy = 0; // no shaking (standing rule)
  return (
    <AbsoluteFill style={{overflow: 'hidden', background: '#000'}}>
      <div style={{position: 'absolute', width: 1920, height: 1080, transformOrigin: '0 0',
        transform: `translate(${960 + sx}px, ${540 + sy}px) scale(${zoom}) translate(${-x}px, ${-y}px)`}}>
        <Img src={staticFile(`kit2/bg_${bg}.png`)} style={{position: 'absolute', width: 1920, height: 1080, filter: blur ? `blur(${blur}px)` : undefined}} />
        {children}
      </div>
      {tint && <AbsoluteFill style={{background: tint, mixBlendMode: 'multiply'}} />}
      <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 45%, rgba(0,0,0,0) 55%, rgba(0,0,0,0.38) 100%)'}} />
    </AbsoluteFill>
  );
};
