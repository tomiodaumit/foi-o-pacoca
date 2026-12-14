import React from 'react';
import {interpolate, spring, Easing} from 'remotion';

export const clamp = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;

export const pop = (frame: number, start: number, fps = 30, damping = 12) =>
  spring({frame: frame - start, fps, config: {damping, stiffness: 160, mass: 0.6}});

export const fadeIn = (frame: number, start: number, dur = 10) =>
  interpolate(frame, [start, start + dur], [0, 1], clamp);

export const fadeOut = (frame: number, start: number, dur = 10) =>
  interpolate(frame, [start, start + dur], [1, 0], clamp);

export const ease = (frame: number, a: number, b: number, from: number, to: number) =>
  interpolate(frame, [a, b], [from, to], {...clamp, easing: Easing.inOut(Easing.cubic)});

// deterministic jitter for hand-drawn feel
export const jitter = (frame: number, seed: number, amt = 2) => {
  const f = Math.floor(frame / 4);
  const r = Math.sin(f * 12.9898 + seed * 78.233) * 43758.5453;
  return ((r - Math.floor(r)) - 0.5) * 2 * amt;
};

export type DogLook = {
  fill: string;
  ear: string;
  stroke: string;
  sw: number;
  snout?: string;
  collar?: string;
};

// Dog facing right; origin at ground, center of body.
export const Dog: React.FC<{
  look: DogLook;
  frame: number;
  x: number;
  y: number;
  s?: number;
  flip?: boolean;
  wag?: number; // wag speed
  worried?: boolean;
  headTurn?: number; // -1..1 look back
  sweat?: boolean;
}> = ({look, frame, x, y, s = 1, flip, wag = 1, worried, headTurn = 0, sweat}) => {
  const tail = Math.sin(frame * 0.5 * wag) * 18;
  const breathe = Math.sin(frame * 0.15) * 2;
  const {fill, ear, stroke, sw} = look;
  const snout = look.snout ?? fill;
  const hx = headTurn * -10;
  return (
    <g transform={`translate(${x},${y}) scale(${flip ? -s : s},${s})`}>
      {/* tail */}
      <g transform={`rotate(${tail} -72 -95)`}>
        <path d="M -72 -95 Q -120 -110 -118 -165" fill="none" stroke={stroke} strokeWidth={sw + 14} strokeLinecap="round" />
        <path d="M -72 -95 Q -120 -110 -118 -165" fill="none" stroke={fill} strokeWidth={14} strokeLinecap="round" />
      </g>
      {/* back legs */}
      {[-52, -22, 34, 62].map((lx, i) => (
        <rect key={i} x={lx - 11} y={-60} width={22} height={60} rx={10} fill={i % 2 ? fill : ear} stroke={stroke} strokeWidth={sw} />
      ))}
      {/* body */}
      <ellipse cx={0} cy={-88 + breathe * 0.3} rx={88} ry={48} fill={fill} stroke={stroke} strokeWidth={sw} />
      {/* collar */}
      {look.collar && <path d="M 52 -118 Q 70 -96 88 -112" fill="none" stroke={look.collar} strokeWidth={12} strokeLinecap="round" />}
      {/* head */}
      <g transform={`translate(${hx},${breathe})`}>
        <ellipse cx={74} cy={-178} rx={16} ry={34} transform="rotate(-18 74 -178)" fill={ear} stroke={stroke} strokeWidth={sw} />
        <circle cx={92} cy={-150} r={44} fill={fill} stroke={stroke} strokeWidth={sw} />
        <ellipse cx={130} cy={-136} rx={28} ry={19} fill={snout} stroke={stroke} strokeWidth={sw} />
        <circle cx={152} cy={-142} r={8} fill={stroke === 'none' ? '#222' : stroke} />
        <circle cx={102} cy={-160} r={6.5} fill={stroke === 'none' ? '#222' : stroke} />
        {worried && <path d="M 90 -178 L 114 -170" stroke={stroke === 'none' ? '#222' : stroke} strokeWidth={5} strokeLinecap="round" />}
        <path d={worried ? 'M 122 -118 Q 132 -124 142 -118' : 'M 122 -122 Q 132 -114 142 -122'} fill="none" stroke={stroke === 'none' ? '#222' : stroke} strokeWidth={4} strokeLinecap="round" />
        {sweat && (
          <path d="M 60 -196 q -10 16 0 22 q 10 -6 0 -22 z" fill="#5EC8F2" stroke={stroke === 'none' ? '#222' : stroke} strokeWidth={3}
            transform={`translate(0 ${(frame % 30) * 0.6})`} opacity={1 - (frame % 30) / 30} />
        )}
      </g>
    </g>
  );
};

export const Eyes: React.FC<{x: number; y: number; frame: number; start: number; color?: string; s?: number}> = ({
  x, y, frame, start, color = '#FFE45C', s = 1,
}) => {
  const o = fadeIn(frame, start, 12);
  const blink = (frame - start) % 45 > 40 ? 0.1 : 1;
  return (
    <g transform={`translate(${x},${y}) scale(${s})`} opacity={o}>
      {[-34, 34].map((dx) => (
        <g key={dx}>
          <ellipse cx={dx} cy={0} rx={30} ry={16 * blink} fill={color} opacity={0.25} />
          <ellipse cx={dx} cy={0} rx={18} ry={9 * blink} fill={color} transform={`rotate(${dx > 0 ? -12 : 12} ${dx} 0)`} />
          <ellipse cx={dx} cy={0} rx={4} ry={8 * blink} fill="#111" />
        </g>
      ))}
    </g>
  );
};
