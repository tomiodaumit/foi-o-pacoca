import React from 'react';
import {AbsoluteFill, Audio, Sequence, Series, staticFile, useCurrentFrame, interpolate, Easing} from 'remotion';
import {ChibiDog, Expr} from './ChibiDog';
import {NUGGET, Zombie} from './Brand';
import {ColdOpen, Duck, Room} from './ColdOpen';
import {jitter} from './shared';
import {
  OL, Sam, MrsAlvarez, Duchess, Clock, Vacuum, Cucumber, KibbleBag, Toilet, Sock, LaundryBasket,
  Kitchen, Living, StreetNight, Bedroom, Hoodie, Shelter, Bathroom, mix, PetCam,
} from './Sets';

export const FPS = 30;
export const fr = (sec: number) => Math.round(sec * FPS);
export const C = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
export const tl = (t: number, a: number, b: number, from: number, to: number, ease = Easing.inOut(Easing.cubic)) =>
  interpolate(t, [a, b], [from, to], {...C, easing: ease});
export const useT = () => useCurrentFrame() / FPS;

export const Cue: React.FC<{at: number; src: string; vol?: number; rate?: number}> = ({at, src, vol = 1, rate}) => (
  <Sequence from={fr(at)}><Audio src={staticFile('audio/' + src)} volume={vol} playbackRate={rate} /></Sequence>
);

export const Tag: React.FC<{t: number; at: number; until?: number; text: string; x: number; y: number; size?: number; bg?: string; color?: string; rot?: number}> = ({
  t, at, until = 999, text, x, y, size = 72, bg = '#E63946', color = '#fff', rot = -3,
}) => {
  if (t < at || t > until) return null;
  const k = tl(t, at, at + 0.25, 0, 1, Easing.out(Easing.back(2)));
  return (
    <div style={{position: 'absolute', left: x, top: y, transform: `rotate(${rot}deg) scale(${k})`, transformOrigin: 'left center', background: bg, border: `6px solid ${OL}`, padding: '2px 20px',
      fontFamily: 'Anton', fontSize: size, color, lineHeight: 1.15, whiteSpace: 'nowrap', textTransform: 'uppercase'}}>{text}</div>
  );
};

export const Big: React.FC<{t: number; at: number; until?: number; text: string; x: number; y: number; size?: number; color?: string; rot?: number}> = ({
  t, at, until = 999, text, x, y, size = 110, color = '#FFE600', rot = -6,
}) => {
  if (t < at || t > until) return null;
  const k = tl(t, at, at + 0.15, 0.3, 1, Easing.out(Easing.back(2)));
  return (
    <div style={{position: 'absolute', left: x, top: y, fontFamily: 'Anton', fontSize: size, color, WebkitTextStroke: `${Math.round(size / 12)}px ${OL}`, paintOrder: 'stroke fill',
      transform: `rotate(${rot}deg) scale(${k})`, whiteSpace: 'nowrap'}}>{text}</div>
  );
};

export const DayCard: React.FC<{t: number; label: string; until: number}> = ({t, label, until}) => {
  if (t > until) return null;
  const k = tl(t, 0, 0.25, 0, 1, Easing.out(Easing.back(2)));
  return (
    <AbsoluteFill style={{background: 'linear-gradient(#FFD9A0, #FFB36B)', alignItems: 'center', justifyContent: 'center'}}>
      <div style={{transform: `scale(${k}) rotate(-3deg)`, background: '#E63946', border: `10px solid ${OL}`, padding: '0 60px', fontFamily: 'Anton', fontSize: 240, color: '#fff', lineHeight: 1.1}}>{label}</div>
    </AbsoluteFill>
  );
};

export const Cam: React.FC<{cx: number; cy: number; sc: number; shake?: number; children: React.ReactNode; filter?: string}> = ({cx, cy, sc, shake = 0, children, filter}) => {
  const hw = 960 / sc, hh = 540 / sc;
  const x = Math.min(1920 - hw, Math.max(hw, cx));
  const y = Math.min(1080 - hh, Math.max(hh, cy));
  return (
    <svg width={1920} height={1080} style={{position: 'absolute', filter}}>
      <g transform={`translate(${960 + shake},540) scale(${sc}) translate(${-x},${-y})`}>{children}</g>
    </svg>
  );
};

export const Nug: React.FC<{x: number; y: number; s?: number; f: number; expr?: Expr; flip?: boolean; grime?: boolean; wag?: boolean}> = ({x, y, s = 1, f, expr = 'neutral', flip, grime}) => (
  <g transform={flip ? `translate(${x * 2},0) scale(-1,1)` : undefined}>
    <ChibiDog spec={NUGGET} x={x} y={y} s={s} frame={f} expr={expr} grime={grime} />
  </g>
);

/* ============ SCENE 2: kitchen morning, meet Sam (22 s) ============ */
const S2: React.FC = () => {
  const t = useT(); const f = useCurrentFrame();
  const samX = t < 12.4 ? 760 : tl(t, 12.4, 13.6, 760, 1640, Easing.in(Easing.quad));
  const samPose = t < 8.8 ? 'kneel' : t < 12.4 ? 'wave' : 'walk';
  const doorOpen = t > 13.0 && t < 13.8;
  const lookDoor = t > 12.4;
  return (
    <AbsoluteFill>
      <Cue at={0} src="pad.wav" vol={0.25} />
      <Cue at={0.4} src="s02a.wav" />
      <Cue at={8.8} src="sam02.wav" />
      <Cue at={13.3} src="jingle.wav" vol={0.7} />
      <Cue at={13.6} src="s02b.wav" />
      <Cam cx={tl(t, 0, 8, 900, 960)} cy={600} sc={tl(t, 0, 8, 1.15, 1.0)}>
        <Kitchen />
        {doorOpen && <rect x={1520} y={250} width={260} height={610} fill="#FFF8E0" />}
        {t < 13.8 && <Sam x={samX} y={860} s={1.05} frame={f} pose={samPose as any} mug={t < 8.8} />}
        <Nug x={t < 12.4 ? 960 : 900} y={860} s={0.9} f={f} expr={t > 21 ? 'sad' : t > 13.6 ? 'neutral' : 'happy'} />
      </Cam>
      <Tag t={t} at={0.6} until={4.4} text="Sam" x={560} y={250} bg="#3FB6A8" />
      {[['coffee', 4.8], ['hospital soap', 5.8], ['the good toast', 7.0]].map(([txt, at], i) => (
        <Tag key={i} t={t} at={at as number} until={8.6} text={txt as string} x={180} y={200 + i * 110} size={52} bg="#FFF3D6" color={OL} rot={-2} />
      ))}
      <Big t={t} at={14.0} until={17.5} text="6 ???" x={980} y={240} size={150} color="#fff" rot={-4} />
      <Tag t={t} at={18.6} until={21.9} text="every. single. day." x={620} y={130} size={64} />
    </AbsoluteFill>
  );
};

/* ============ SCENE 3: fears montage (15 s) ============ */
const S3: React.FC = () => {
  const t = useT(); const f = useCurrentFrame();
  const o = 0.3; // audio offset
  const beat = t < o + 5.77 ? 0 : t < o + 6.9 ? 1 : t < o + 7.8 ? 2 : t < o + 9.49 ? 3 : t < o + 11.87 ? 4 : 5;
  const flash = beat === 2 && (Math.floor((t - o - 6.9) * 10) % 3 === 0);
  return (
    <AbsoluteFill>
      <Cue at={o} src="s03.wav" />
      <Cue at={o + 6.9} src="thunder.wav" vol={0.6} />
      <Cue at={o + 9.5} src="boom.wav" vol={0.5} />
      {(beat === 0 || beat === 5) && (
        <Cam cx={960} cy={600} sc={beat === 0 ? tl(t, 0, 5.5, 1.0, 1.25) : 1.1}>
          <Living tod="day" />
          {beat === 0 && Array.from({length: 6}, (_, i) => <line key={i} x1={1200 + ((f * 25 + i * 160) % 900)} y1={500 + i * 40} x2={1300 + ((f * 25 + i * 160) % 900)} y2={500 + i * 40} stroke="#fff" strokeWidth={6} opacity={0.7} />)}
          <Nug x={960} y={900} s={1.25} f={f} expr={beat === 0 ? 'determined' : 'happy'} />
        </Cam>
      )}
      {beat === 1 && (
        <Cam cx={1100} cy={600} sc={1.1}><Kitchen /><Vacuum x={700} y={860} />
          <g transform="translate(1490,0)"><ChibiDog spec={NUGGET} x={0} y={860} s={0.8} expr="scared" frame={f} /></g>
          <rect x={1200} y={200} width={230} height={660} rx={18} fill="#E8EEF2" stroke={OL} strokeWidth={6} opacity={0.94} />
        </Cam>
      )}
      {beat === 2 && (
        <Cam cx={960} cy={650} sc={1.2}><Bathroom />
          <ChibiDog spec={NUGGET} x={960} y={700} s={0.8} expr="scared" headOnly frame={f} />
          <path d="M 800 640 Q 960 520 1120 640 L 1100 700 L 820 700 Z" fill="#F2F2F2" stroke={OL} strokeWidth={6} />
          {flash && <rect width={1920} height={1080} fill="#FFFFFF" opacity={0.75} />}
        </Cam>
      )}
      {beat === 3 && (
        <Cam cx={600} cy={720} sc={1.5}><Kitchen />
          <ChibiDog spec={NUGGET} x={610} y={810} s={0.38} expr="scared" headOnly frame={f} />
          <g opacity={0.5}><ChibiDog spec={NUGGET} x={610} y={810} s={0.38} expr="scared" headOnly frame={f} /></g>
          <g transform={`translate(${tl(t, o + 8.6, o + 9.4, 0, -700)},0)`}><Nug x={600} y={1040} s={0.7} f={f} expr="scared" flip /></g>
        </Cam>
      )}
      {beat === 4 && (
        <Cam cx={600} cy={560} sc={tl(t, o + 9.5, o + 11.8, 1.3, 2.4, Easing.out(Easing.quad))} shake={jitter(f, 3, 2)}>
          <Kitchen /><Cucumber x={600} y={570} s={0.9} />
        </Cam>
      )}
      <Tag t={t} at={o + 1.6} until={o + 5.7} text="very brave" x={1180} y={180} bg="#3FA34D" />
      <Tag t={t} at={o + 5.8} until={o + 6.89} text="the vacuum" x={120} y={120} />
      <Tag t={t} at={o + 6.9} until={o + 7.79} text="thunder" x={120} y={120} />
      <Tag t={t} at={o + 7.8} until={o + 9.48} text="my reflection (2x a week)" x={120} y={120} />
      <Tag t={t} at={o + 9.5} until={o + 11.86} text="cucumbers" x={120} y={120} />
      <Tag t={t} at={o + 12.0} text="a normal amount of things" x={520} y={160} bg="#FFF3D6" color={OL} size={64} />
    </AbsoluteFill>
  );
};

/* ============ SCENE 4: waiting at the window (22.5 s) ============ */
const S4: React.FC = () => {
  const t = useT(); const f = useCurrentFrame();
  const o = 0.4;
  const hour = t < o + 4.3 ? 6 : t < o + 5.3 ? 7 : 9;
  const sky = tl(t, 0, o + 9, 0, 1);
  const bubble = t > o + 9.1 && t < o + 15.8;
  const heli = t > o + 5 && t < o + 10;
  return (
    <AbsoluteFill>
      <Cue at={o} src="s04.wav" />
      {[0, 1, 2, 3].map((i) => <Cue key={i} at={0.3 + i} src="tick.wav" vol={0.4} />)}
      <Cue at={o + 4.6} src="siren.wav" vol={0.8} />
      <Cue at={o + 6.2} src="siren.wav" vol={0.6} rate={1.2} />
      <Cue at={o + 16} src="pad.wav" vol={0.3} />
      <Cam cx={1100} cy={600} sc={1.12}>
        <Living tod="evening" skyT={sky} />
        <Clock x={500} y={280} hour={hour} />
        {heli && <polygon points={`${1100 + (t - o - 5) * 120},170 ${1040 + (t - o - 5) * 120},650 ${1260 + (t - o - 5) * 120},650`} fill="#FFFFE0" opacity={0.25} />}
        <rect width={1920} height={1080} fill="#0E1530" opacity={sky * 0.35} />
        <Nug x={1200} y={860} s={1.05} f={f} expr={t > o + 15.8 ? 'determined' : t > o + 8 ? 'sad' : 'happy'} />
      </Cam>
      {bubble && (
        <svg width={1920} height={1080} style={{position: 'absolute'}}>
          <g opacity={tl(t, o + 9.1, o + 9.5, 0, 1)}>
            <circle cx={1100} cy={520} r={14} fill="#fff" stroke={OL} strokeWidth={5} />
            <circle cx={1050} cy={450} r={24} fill="#fff" stroke={OL} strokeWidth={5} />
            <ellipse cx={720} cy={300} rx={420} ry={230} fill="#fff" stroke={OL} strokeWidth={8} />
            <Sam x={560} y={470} s={0.6} frame={f} pose="stand" />
            <g transform="translate(800,470) scale(0.7)">
              <ChibiDog spec={{base: '#FFFFFF', dark: '#FFFFFF', muzzle: '#FFFFFF', earStyle: 'pointy', accessory: 'collar', accColor: '#9B5DE5'}} x={0} y={0} s={1} expr="happy" frame={f} />
            </g>
            {t > o + 11.3 && <text x={720} y={190} textAnchor="middle" fontFamily="Anton" fontSize={40} fill={OL}>TWO NORMAL EARS. NO CUCUMBER FEAR.</text>}
          </g>
        </svg>
      )}
      <Tag t={t} at={o} until={o + 4.3} text="6:00" x={420} y={380} bg="#FFF3D6" color={OL} size={60} />
      <Tag t={t} at={o + 5.3} until={o + 9} text="9:00" x={420} y={380} bg="#E63946" size={60} />
    </AbsoluteFill>
  );
};

/* ============ SCENE 5: something's out there (18.5 s) ============ */
const S5: React.FC = () => {
  const t = useT(); const f = useCurrentFrame();
  const o = 0.3;
  const inside = t < o + 8.15;
  const tilt = tl(t, o + 14.9, o + 16.2, 0, 58, Easing.out(Easing.back(1.5)));
  return (
    <AbsoluteFill>
      <Cue at={0} src="step.wav" vol={0.25} />
      <Cue at={o} src="s05.wav" />
      <Cue at={o + 8.2} src="groan.wav" vol={0.4} />
      {[1.5, 2.3, 3.1, 9.2, 10.4, 12.0].map((a, i) => <Cue key={i} at={a} src="step.wav" vol={0.3} />)}
      {inside ? (
        <Cam cx={1150} cy={620} sc={1.25}>
          <Living tod="night" />
          <Nug x={1250} y={860} s={1.05} f={f} expr={t < o + 0.2 ? 'sleep' : 'scared'} />
          {t > o - 0.3 && t < o + 1.5 && <g stroke="#fff" strokeWidth={6} fill="none" opacity={0.8}><path d="M 1340 600 q 20 -20 0 -40" /><path d="M 1370 610 q 30 -30 0 -60" /></g>}
        </Cam>
      ) : (
        <Cam cx={tl(t, o + 8.15, o + 14, 500, 420)} cy={560} sc={tl(t, o + 8.15, o + 14, 1.25, 1.45)}>
          <StreetNight frame={f}>
            <g stroke="#9BD4FF" strokeWidth={4} opacity={0.7}>{[0, 1, 2, 3].map((i) => <line key={i} x1={300} y1={700} x2={300 + Math.cos(f * 0.3 + i) * 90} y2={640 - Math.abs(Math.sin(f * 0.3 + i)) * 50} />)}</g>
            <MrsAlvarez x={420} y={760} s={0.9} frame={f} tilt={tilt} />
            {t > o + 15.2 && <Zombie x={tl(t, o + 15.2, o + 17.5, 820, 640)} y={790} s={0.8} frame={f} seed={4} shirt="#4F7A6A" />}
            {t > o + 15.8 && <Zombie x={tl(t, o + 15.8, o + 17.8, -80, 160)} y={790} s={0.85} frame={f} seed={5} shirt="#7A5C61" />}
          </StreetNight>
        </Cam>
      )}
      {t > o + 3.8 && t < o + 8.1 && (
        <div style={{position: 'absolute', left: 120, top: 110, width: 760, background: '#FFF3D6', border: `8px solid ${OL}`, borderRadius: 24, padding: '24px 32px', fontFamily: 'Inter', fontWeight: 800, fontSize: 40, color: OL,
          transform: `scale(${tl(t, o + 3.8, o + 4.1, 0.4, 1, Easing.out(Easing.back(2)))})`, transformOrigin: 'left top'}}>
          <div style={{fontFamily: 'Anton', fontSize: 60, color: '#E63946'}}>DOG FACT</div>
          Dogs hear high-pitched sounds up to ~47,000 Hz. Humans top out around 20,000.
        </div>
      )}
      <Tag t={t} at={o + 8.4} until={o + 13} text="Mrs. Alvarez" x={700} y={180} bg="#F28AB5" />
      <Tag t={t} at={o + 9.5} until={o + 14.4} text="2:00 a.m." x={700} y={300} bg="#FFF3D6" color={OL} size={56} />
    </AbsoluteFill>
  );
};

/* ============ SCENE 6: the rule (17 s) ============ */
const S6: React.FC = () => {
  const t = useT(); const f = useCurrentFrame();
  const o = 1.2;
  const barking = t < o + 8.0;
  const drift = (x0: number) => (t < 2 ? x0 : t < o + 9.5 ? tl(t, 2, o + 6, x0, 280 + (x0 - 280) * 0.25) : tl(t, o + 10.5, o + 15, 280 + (x0 - 280) * 0.25, x0 + 300));
  const insideShot = t > o + 7.8 && t < o + 12.2;
  return (
    <AbsoluteFill>
      {[0.1, 1.0, 2.2, 3.6, 5.2, 6.6, 7.8].map((a, i) => <Cue key={i} at={a} src="yaps.wav" vol={0.6} />)}
      <Cue at={o} src="s06.wav" />
      <Cue at={o + 0.5} src="groan.wav" vol={0.5} />
      {!insideShot ? (
        <Cam cx={760} cy={600} sc={1.2}>
          <StreetNight frame={f} duchessBark={barking && Math.floor(f / 4) % 2 === 0}>
            <MrsAlvarez x={drift(420)} y={760} s={0.9} frame={f} tilt={58} />
            <Zombie x={drift(700)} y={790} s={0.8} frame={f} seed={4} shirt="#4F7A6A" />
            <Zombie x={drift(130)} y={790} s={0.85} frame={f} seed={5} shirt="#7A5C61" />
          </StreetNight>
        </Cam>
      ) : (
        <Cam cx={1250} cy={620} sc={1.6}>
          <Living tod="night" />
          <Nug x={1250} y={860} s={1.05} f={f} expr={t < o + 8.4 ? 'scared' : 'determined'} />
          {t > o + 8.2 && <g stroke={OL} strokeWidth={5} fill="#E8B04B"><ellipse cx={1255} cy={710} rx={34} ry={24} /><ellipse cx={1300} cy={712} rx={34} ry={24} /></g>}
        </Cam>
      )}
      <Big t={t} at={0.1} until={o + 7.8} text="YAP YAP YAP" x={140} y={150} size={80} color="#fff" rot={-4} />
      <Tag t={t} at={o + 2.0} until={o + 7.8} text="rule: they follow the noise" x={820} y={120} size={60} />
      <Tag t={t} at={o + 9.2} until={o + 12.2} text="Rule #1: NO NOISE" x={120} y={120} bg="#3FA34D" />
    </AbsoluteFill>
  );
};

/* ============ SCENE 7: Day 2, the survival plan (34 s) ============ */
const S7: React.FC = () => {
  const t = useT(); const f = useCurrentFrame();
  const o = 1.8;
  const ripT = o + 22.6;
  const torn = t > ripT ? 1 : 0;
  const freeze = t > ripT + 0.1 && t < ripT + 2.0;
  const items = [
    {at: o + 5.74, el: <KibbleBag x={420} y={900} torn={torn} />, label: 'Kibble x1'},
    {at: o + 11.65, el: <Toilet x={760} y={900} />, label: 'Water'},
    {at: o + 13.33, el: <g transform="translate(1080,900) scale(2)"><Duck x={0} y={0} squash={0} /></g>, label: 'Mr. Quackers'},
    {at: o + 19.83, el: <Sock x={1380} y={900} />, label: "Sam's sock"},
  ];
  return (
    <AbsoluteFill>
      <Cue at={1.5} src="pad.wav" vol={0.2} />
      <Cue at={o} src="s07a.wav" />
      <Cue at={ripT} src="rip.wav" />
      <Cue at={ripT + 0.25} src="crunch.wav" vol={0.6} />
      <Cue at={ripT + 0.5} src="groan.wav" vol={0.35} />
      <Cue at={ripT + 2.2} src="s07b.wav" />
      <Cue at={ripT + 6.6} src="crunch.wav" />
      <Cue at={ripT + 7.6} src="crunch.wav" />
      <Cam cx={960} cy={640} sc={freeze ? 1.05 : 1.0} shake={t > ripT && t < ripT + 0.4 ? jitter(f, 5, 8) : 0}>
        <Living tod="day" />
        <rect x={180} y={880} width={1500} height={40} rx={20} fill="#B5577E" opacity={0.5} />
        {items.map((it, i) => t > it.at && <g key={i} transform={`translate(0,${(1 - tl(t, it.at, it.at + 0.3, 0, 1, Easing.out(Easing.back(2)))) * 60})`}>{it.el}</g>)}
        <Nug x={t > ripT - 1.2 ? 560 : 1700} y={900} s={0.9} f={f} expr={freeze ? 'scared' : t > ripT + 2 ? 'neutral' : 'determined'} flip={t <= ripT - 1.2} />
        {t > ripT && Array.from({length: 40}, (_, i) => {
          const k = Math.min(1, (t - ripT) * 3);
          return <circle key={i} cx={420 + Math.cos(i * 2.4) * 380 * k} cy={760 + Math.sin(i * 1.7) * 120 * k + k * k * 80} r={9} fill="#9A5B2A" stroke={OL} strokeWidth={2} />;
        })}
        {freeze && (
          <g>
            <rect x={1420} y={110} width={380} height={260} fill="#0E1530" stroke={OL} strokeWidth={10} />
            <svg x={1420} y={110} width={380} height={260}>
              {[80, 190, 300].map((zx, i) => <g key={i} transform={`rotate(${t > ripT + 0.4 ? 0 : 30} ${zx} 200)`}><Zombie x={zx} y={420} s={0.55} frame={f} seed={i} /></g>)}
            </svg>
          </g>
        )}
      </Cam>
      {items.map((it, i) => <Tag key={i} t={t} at={it.at + 0.1} until={ripT - 0.3} text={it.label} x={[300, 640, 960, 1260][i] - 40} y={520} size={48} bg="#FFF3D6" color={OL} rot={-2} />)}
      <Big t={t} at={ripT} until={ripT + 1.2} text="RRRRIP!" x={240} y={360} size={140} />
      <Tag t={t} at={ripT + 3.2} until={ripT + 6.2} text="a whisper rip" x={700} y={150} size={64} bg="#3FA34D" />
      <Big t={t} at={ripT + 6.6} until={ripT + 7.2} text="crunch" x={800} y={420} size={70} color="#fff" rot={4} />
      <Big t={t} at={ripT + 7.6} until={ripT + 8.4} text="...crunch" x={860} y={480} size={70} color="#fff" rot={-3} />
    </AbsoluteFill>
  );
};

/* ============ SCENE 8: back to the cold open, the doggy door (11 s) ============ */
const S8: React.FC = () => {
  const t = useT(); const f = useCurrentFrame();
  const o = 0.3;
  const kitchen = t > o + 3.6;
  const hand = tl(t, o + 3.7, o + 5.0, 0, 1, Easing.out(Easing.quad));
  return (
    <AbsoluteFill>
      <Cue at={o} src="s08.wav" />
      <Cue at={o + 3.5} src="thud.wav" vol={0.5} />
      <Cue at={o + 3.9} src="groan.wav" vol={0.7} />
      {!kitchen ? (
        <Cam cx={960} cy={560} sc={1.0} filter="saturate(0.6)">
          <Room t={13.4} f={fr(13.4)} />
        </Cam>
      ) : (
        <Cam cx={1560} cy={760} sc={1.7}>
          <Kitchen night={1} doggyOpen={hand} />
          <g opacity={hand}>
            <path d={`M 1592 820 L ${1592 - hand * 160} ${830 - hand * 10}`} stroke={OL} strokeWidth={34} strokeLinecap="round" />
            <path d={`M 1592 820 L ${1592 - hand * 160} ${830 - hand * 10}`} stroke="#93AE84" strokeWidth={22} strokeLinecap="round" />
            {[-12, 0, 12].map((d) => <line key={d} x1={1592 - hand * 160} y1={830 - hand * 10 + d} x2={1592 - hand * 160 - 30 + Math.sin(f * 0.6 + d) * 6} y2={834 - hand * 10 + d * 1.3} stroke="#93AE84" strokeWidth={9} strokeLinecap="round" />)}
          </g>
          <Nug x={1250} y={860} s={0.6} f={f} expr="scared" />
        </Cam>
      )}
      <Tag t={t} at={o + 1.6} until={o + 3.5} text="betrayed." x={140} y={140} />
      <Tag t={t} at={o + 6.2} until={o + 9.6} text="it's literally in the name" x={160} y={140} size={60} bg="#FFF3D6" color={OL} />
    </AbsoluteFill>
  );
};

/* ============ SCENE 9: the basket and the hard choice (13 s) ============ */
const S9: React.FC = () => {
  const t = useT(); const f = useCurrentFrame();
  const o = 2.0;
  const nx = tl(t, 0, 1.2, 700, 1450, Easing.in(Easing.quad));
  const bx = t < 1.1 ? 1300 : tl(t, 1.1, 1.6, 1300, 1600, Easing.out(Easing.quad));
  const shudder = (t > o + 7.2 && t < o + 7.8) || (t > 1.6 && t < 2.0) ? jitter(f, 9, 6) : 0;
  const twoShot = t > o + 5.0 && t < o + 10.7;
  return (
    <AbsoluteFill>
      <Cue at={0} src="whoosh.wav" vol={0.6} />
      <Cue at={1.4} src="thud.wav" />
      <Cue at={o} src="s09.wav" />
      <Cue at={o + 7.2} src="thud.wav" />
      <Cue at={o + 7.3} src="groan.wav" vol={0.6} />
      {!twoShot ? (
        <Cam cx={1400} cy={720} sc={1.45}>
          <Kitchen night={1} doggyOpen={0} />
          <g transform={`translate(${bx - 1300 + shudder},0)`}><LaundryBasket x={1300} y={860} /></g>
          <Nug x={t < 1.6 ? nx : 1340} y={860} s={0.6} f={f} expr={t < 1.6 ? 'determined' : 'scared'} />
        </Cam>
      ) : (
        <Cam cx={960} cy={560} sc={1}>
          <rect width={1920} height={1080} fill="#1B2344" />
          <ChibiDog spec={NUGGET} x={620} y={1000} s={1.7} expr={t > o + 8.4 ? 'sad' : 'scared'} headOnly frame={f} />
          <g transform="translate(1350,900) scale(4.5)"><Duck x={0} y={0} squash={0} /></g>
        </Cam>
      )}
      <Tag t={t} at={o + 5.6} until={o + 8.4} text="he's family" x={1180} y={140} bg="#F28AB5" />
    </AbsoluteFill>
  );
};

/* ============ SCENE 10: the decoy (13 s) ============ */
const S10: React.FC = () => {
  const t = useT(); const f = useCurrentFrame();
  const throwT = 2.2;
  const out = t > throwT + 0.6;
  const fly = tl(t, throwT + 0.6, throwT + 2.4, 0, 1, Easing.linear);
  const land = throwT + 2.4;
  const bounce = t > land ? Math.abs(Math.sin((t - land) * 7)) : 0;
  const pull = (x0: number) => (t > land + 0.4 ? tl(t, land + 0.4, land + 6, x0, 930 + (x0 - 930) * 0.3) : x0);
  return (
    <AbsoluteFill>
      <Cue at={0.3} src="whoosh.wav" vol={0.4} />
      <Cue at={throwT} src="whoosh.wav" vol={0.9} rate={0.7} />
      {[0, 0.45, 0.9, 1.35, 1.8, 2.25, 2.7, 3.15].map((d, i) => <Cue key={i} at={land + d} src="squeak.wav" vol={0.7 - i * 0.06} />)}
      <Cue at={land + 0.8} src="groan.wav" vol={0.6} />
      <Cue at={6.0} src="s10.wav" />
      <Cue at={6.0} src="pad.wav" vol={0.25} />
      {!out ? (
        <Cam cx={1420} cy={460} sc={1.4}>
          <Bedroom windowOpen={tl(t, 0.3, 1.3, 0, 1)} />
          <g transform={`translate(1420,600) rotate(${tl(t, throwT - 0.6, throwT + 0.3, 20, -40)}) translate(-1420,-600)`}>
            <ChibiDog spec={NUGGET} x={1400} y={720} s={0.7} expr="determined" headOnly frame={f} />
          </g>
          {t < throwT + 0.3 && <g transform={`translate(${tl(t, throwT, throwT + 0.3, 1450, 1560)},${tl(t, throwT, throwT + 0.3, 600, 420)}) scale(1.3)`}><Duck x={0} y={0} squash={0} /></g>}
        </Cam>
      ) : (
        <Cam cx={960} cy={560} sc={1.0}>
          <StreetNight frame={f} trampBounce={bounce}>
            {t < land ? (
              <g transform={`translate(${1700 - fly * 770},${200 + fly * 460 - Math.sin(fly * Math.PI) * 260}) rotate(${fly * 720})`}><Duck x={0} y={0} squash={0} /></g>
            ) : (
              <g transform={`translate(930,${660 - bounce * 180})`}><Duck x={0} y={0} squash={bounce < 0.15 ? 1 : 0} /></g>
            )}
            <Zombie x={pull(240)} y={800} s={0.8} frame={f} seed={1} />
            <MrsAlvarez x={pull(1500)} y={800} s={0.8} frame={f} tilt={58} />
            <Zombie x={pull(1720)} y={810} s={0.85} frame={f} seed={3} shirt="#7A5C61" />
          </StreetNight>
          {t > 6.0 && <g><rect x={1520} y={60} width={340} height={260} fill="#0E1530" stroke={OL} strokeWidth={10} /><svg x={1520} y={60} width={340} height={260}><ChibiDog spec={NUGGET} x={165} y={300} s={0.75} expr="sad" headOnly frame={f} /></svg></g>}
        </Cam>
      )}
      <Big t={t} at={land} until={land + 3.4} text="SQUEAK! SQUEAK!" x={560} y={330} size={90} rot={-5} />
      <Tag t={t} at={7.0} text="RIP Mr. Quackers" x={140} y={140} bg="#2B2B2B" />
    </AbsoluteFill>
  );
};

/* ============ SCENE 11: Day 3, Sam's hoodie + flashback (23.5 s) ============ */
const S11: React.FC = () => {
  const t = useT(); const f = useCurrentFrame();
  const fbIn = 5.8, fbOut = 15.8;
  const fb = t > fbIn && t < fbOut;
  return (
    <AbsoluteFill>
      <Cue at={1.6} src="pad.wav" vol={0.4} />
      <Cue at={1.8} src="s11a.wav" />
      <Cue at={6.6} src="sam11.wav" />
      <Cue at={9.0} src="pad.wav" vol={0.3} />
      <Cue at={16.3} src="s11b.wav" />
      <DayCard t={t} label="DAY 3" until={1.5} />
      {t > 1.5 && !fb && (
        <Cam cx={560} cy={700} sc={tl(t, 1.5, 5.8, 1.5, 1.65)}>
          <Bedroom day />
          <Hoodie x={560} y={720} />
          {t < 18.3 ? <ChibiDog spec={NUGGET} x={560} y={770} s={0.5} expr={t > fbOut ? 'sad' : 'sleep'} headOnly frame={f} /> : <Nug x={560} y={710} s={0.55} f={f} expr="determined" />}
        </Cam>
      )}
      {fb && (
        <Cam cx={960} cy={600} sc={1.05} filter="sepia(0.55) saturate(1.2) brightness(1.05)">
          <Shelter />
          <g transform={`translate(${jitter(f, 2, 3)},0)`}><ChibiDog spec={NUGGET} x={1060} y={800} s={0.45} expr="scared" frame={f} /></g>
          {Array.from({length: 12}, (_, i) => <line key={i} x1={600 + i * 66} y1={240} x2={600 + i * 66} y2={840} stroke="#6E6E6E" strokeWidth={12} opacity={t > 12.5 ? 0 : 1} />)}
          <Sam x={430} y={900} s={1.0} frame={f} pose="kneel" tint="#7A9BD0" />
        </Cam>
      )}
      {fb && <AbsoluteFill style={{boxShadow: 'inset 0 0 220px 80px rgba(255,236,200,0.85)'}} />}
      <Tag t={t} at={2.0} until={5.6} text="3 days" x={1180} y={160} bg="#2B2B2B" />
    </AbsoluteFill>
  );
};

/* ============ SCENE 12: the pet cam cliffhanger + end screen (20 s) ============ */
const S12: React.FC = () => {
  const t = useT(); const f = useCurrentFrame();
  const cut = 6.6;
  const dark = t > cut;
  const blink = Math.floor(f / 6) % 2 === 0;
  const next = t > 11.6;
  const end = t > 15;
  return (
    <AbsoluteFill style={{background: '#000'}}>
      <Cue at={0.2} src="static.wav" vol={0.7} />
      <Cue at={1.2} src="sam12.wav" />
      <Cue at={cut} src="clunk.wav" />
      <Cue at={8.0} src="groan.wav" vol={0.7} />
      <Cue at={8.7} src="s12.wav" />
      <Cue at={11.6} src="boom.wav" />
      {!next && !dark && (
        <Cam cx={tl(t, 0, 1.2, 1300, 1500)} cy={tl(t, 0, 1.2, 600, 300)} sc={tl(t, 0, 1.2, 1.0, 2.2)}>
          <Kitchen night={0.6} camOn={blink} />
          <Nug x={tl(t, 0, 1.0, 600, 1350, Easing.out(Easing.quad))} y={860} s={0.6} f={f} expr="scared" />
          {t > 1.2 && [0, 1, 2].map((i) => <path key={i} d={`M ${1560 + i * 18} ${150 - i * 4} q 14 30 0 60`} stroke="#3BE36B" strokeWidth={4} fill="none" opacity={(Math.sin(f * 0.4 + i) + 1) / 2} />)}
        </Cam>
      )}
      {!next && dark && (
        <svg width={1920} height={1080} style={{position: 'absolute'}}>
          <rect width={1920} height={1080} fill="#05060C" />
          <rect x={720} y={140} width={420} height={280} fill="#0B0E1E" />
          {[[800, 260, 7.2], [900, 300, 7.6], [1010, 250, 8.0], [1080, 320, 8.3]].map(([x, y, at], i) => t > at && (
            <g key={i}><circle cx={x - 12} cy={y} r={7} fill="#F6F7D7" /><circle cx={x + 12} cy={y} r={7} fill="#F6F7D7" /></g>
          ))}
        </svg>
      )}
      {!next && t > 1.3 && t < cut && (
        <div style={{position: 'absolute', left: 120, bottom: 90, maxWidth: 1100, background: 'rgba(0,0,0,0.7)', border: '4px solid #3BE36B', borderRadius: 16, padding: '14px 26px', fontFamily: 'Inter', fontWeight: 700, fontSize: 40, color: '#CFFFD9'}}>
          SAM (pet cam): "Nugget? Buddy, can you hear me? I'm okay… meet me at the—"
        </div>
      )}
      {next && !end && (
        <AbsoluteFill style={{background: '#000', alignItems: 'center', justifyContent: 'center', flexDirection: 'column'}}>
          <div style={{fontFamily: 'Anton', fontSize: 70, color: '#8BD346'}}>NEXT</div>
          <div style={{fontFamily: 'Anton', fontSize: 130, color: '#fff', transform: `scale(${tl(t, 11.6, 11.9, 0.5, 1, Easing.out(Easing.back(2)))})`}}>DAY 7: TRAPPED IN THE PET STORE</div>
        </AbsoluteFill>
      )}
      {end && (
        <AbsoluteFill style={{background: 'radial-gradient(circle at 50% 45%, #2B2F5A 0%, #0E1530 75%)'}}>
          <div style={{position: 'absolute', left: 160, top: 220, width: 900, height: 506, border: '8px solid #fff', borderRadius: 18, background: '#1B2344', display: 'flex', alignItems: 'center', justifyContent: 'center',
            fontFamily: 'Anton', fontSize: 64, color: '#fff'}}>▶ WATCH EPISODE 2</div>
          <div style={{position: 'absolute', left: 1240, top: 360, width: 300, height: 300, borderRadius: 150, background: '#FFC93C', border: '8px solid #fff'}} />
          <div style={{position: 'absolute', left: 1210, top: 690, width: 360, textAlign: 'center', fontFamily: 'Anton', fontSize: 54, color: '#fff'}}>SUBSCRIBE</div>
          <svg width={1920} height={1080} style={{position: 'absolute'}}>
            <ChibiDog spec={NUGGET} x={1385} y={760} s={0.95} expr={t > 17.5 ? 'happy' : 'scared'} headOnly frame={f} />
          </svg>
        </AbsoluteFill>
      )}
    </AbsoluteFill>
  );
};

export const SCENES: [React.FC, number][] = [
  [ColdOpen, 21.8], [S2, 22], [S3, 15], [S4, 22.5], [S5, 18.5], [S6, 17], [S7, 34], [S8, 11], [S9, 13], [S10, 13], [S11, 23.5], [S12, 20],
];
export const EPISODE_FRAMES = SCENES.reduce((a, [, d]) => a + fr(d), 0);

export const Episode: React.FC = () => (
  <AbsoluteFill style={{background: '#000'}}>
    <Series>
      {SCENES.map(([Comp, d], i) => (
        <Series.Sequence key={i} durationInFrames={fr(d)}><Comp /></Series.Sequence>
      ))}
    </Series>
  </AbsoluteFill>
);

export const SceneOnly: React.FC<{idx: number}> = ({idx}) => {
  const [Comp] = SCENES[idx];
  return <Comp />;
};
