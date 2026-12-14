import React from 'react';
import {Audio, Sequence, staticFile, interpolate} from 'remotion';

/* Background sound layer (added 2026-12-02).
   Room sounds (public/audio/amb/amb_<place>.wav) are seamless loops, normalized quiet.
   Effects live in public/audio/sfx, music in public/audio/music. */

const FPS = 30;
export type AmbSeg = [a: number, b: number, place: string];
/* per-place level (user: fridge hum in the kitchen at 50%) */
const PLACE_VOL: Record<string, number> = {kitchen: 0.5};
/* sets that share another set's room sound */
const PLACE_FILE: Record<string, string> = {xmas2: 'xmas', xmasN: 'xmas', door: 'living', window: 'living', livingN: 'living', livingNF: 'living', bathN: 'bath', yard: 'living', yardD: 'living', snow: 'parking'};

/* merge neighbouring segments of the same place so a room sound doesn't restart on every cut */
const merge = (segs: AmbSeg[]): AmbSeg[] => {
  const out: AmbSeg[] = [];
  for (const s of segs) {
    const last = out[out.length - 1];
    if (last && last[2] === s[2] && Math.abs(last[1] - s[0]) < 0.05) last[1] = s[1];
    else out.push([...s] as AmbSeg);
  }
  return out;
};

/* one room sound per stretch, with short crossfades between places */
export const AmbBed: React.FC<{segs: AmbSeg[]; vol?: number; xf?: number}> = ({segs, vol = 0.32, xf = 0.35}) => (
  <>
    {merge(segs).map(([a, b, place], i) => {
      const from = Math.max(0, Math.round((a - xf / 2) * FPS));
      const len = Math.max(1, Math.round((b - a + xf) * FPS));
      const fx = Math.max(1, Math.round(xf * FPS));
      return (
        <Sequence key={i} from={from} durationInFrames={len}>
          <Audio src={staticFile(`audio/amb/amb_${PLACE_FILE[place] ?? place}.wav`)} loop
            volume={f => vol * (PLACE_VOL[place] ?? 1) * interpolate(f, [0, fx, len - fx, len], [0, 1, 1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'})} />
        </Sequence>
      );
    })}
  </>
);

/* a one-shot effect */
export const Sfx: React.FC<{at: number; name: string; vol?: number}> = ({at, name, vol = 0.5}) => (
  <Sequence from={Math.round(at * FPS)}><Audio src={staticFile(`audio/sfx/${name}.wav`)} volume={vol} /></Sequence>
);

/* quiet looping music bed with a fade-out */
export const MusicBed: React.FC<{until: number; vol?: number; track?: string}> = ({until, vol = 0.4, track = 'music_c'}) => {
  const len = Math.round(until * FPS);
  return (
    <Sequence from={0} durationInFrames={len}>
      <Audio src={staticFile(`audio/music/${track}.wav`)} loop
        volume={f => vol * interpolate(f, [0, 15, len - 45, len], [0, 1, 1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'})} />
    </Sequence>
  );
};

/* ---------- automatic sound for data-driven Shorts / episodes ---------- */
type SpecLike = {k: string; bg?: string; id?: string};
type ShotLike = {a: number; b: number; spec: SpecLike};

/* which room sound each scene plays (busts carry their own bg) */
export const SCENE_PLACE: Record<string, string> = {
  car_towel: 'car', towel_close: 'car', car_happy: 'car', car_scared: 'car', car_treat: 'car', car_sleep: 'car',
  map_left: 'car', map_right: 'car', map_straight: 'car',
  couch_hide: 'living', living_sam_stand: 'living', sam_pants: 'living', sam_belt: 'living', belt_close: 'living',
  living_keys: 'living', keys_close: 'living', living_wait: 'living', ew_lean: 'living', ew_present: 'living', ew_back: 'living',
  living_zoomies: 'living', living_hug: 'living', sam_sleeves_stand: 'living', sam_roll_wrist: 'living', sam_roll_elbow: 'living',
  fridge_wide: 'kitchen', cal_close: 'kitchen',
  noodle: 'parking', parking_wide: 'parking', parking_sniff: 'parking', parking_hug: 'parking',
  waiting_empty: 'waiting', gerald_carrier: 'waiting', gerald_close: 'waiting', waiting_dogs: 'waiting', door_close: 'waiting', door_vet: 'waiting', plant_hide: 'waiting',
  exam_empty: 'exam', exam_table: 'exam', hat: 'exam', vet_close: 'exam', starfish: 'exam', howl: 'exam',
  bed_wide: 'bedroom', bed_hide: 'bedroom', bed_tail: 'bedroom', bed_closet: 'bedroom', closet_dark: 'bedroom',
  bath_tub: 'bath', bath_wet: 'bath', bath_shake: 'bath', bath_towel: 'bath', bath_peek: 'bath', bath_towels: 'bath', bath_pb: 'bath',
};
export const placeOf = (s: SpecLike): string | null => (s.k === 'sc' ? SCENE_PLACE[s.id ?? ''] ?? null : s.bg ?? null);

/* effects that play when a scene first appears (scene -> [effect, volume, delay s]) */
export const SCENE_SFX: Record<string, [string, number, number]> = {
  door_vet: ['sfx_clinicdoor', 0.35, 0.1], door_close: ['sfx_clinicdoor', 0.3, 0.1],
  gerald_carrier: ['sfx_meow', 0.35, 0.4], gerald_close: ['sfx_meow', 0.35, 0.4],
  exam_table: ['sfx_slip', 0.4, 0.15], starfish: ['sfx_slip', 0.4, 0.15], hat: ['sfx_slip', 0.35, 0.15],
  parking_wide: ['sfx_cardoor', 0.4, 0.2],
  bath_tub: ['sfx_faucet', 0.3, 0.0], bath_shake: ['sfx_shake', 0.45, 0.1], bath_wet: ['sfx_splash', 0.35, 0.05],
  bath_towel: ['sfx_towel', 0.35, 0.1], living_zoomies: ['sfx_zoomies', 0.35, 0.0], bed_hide: ['sfx_scurry', 0.35, 0.0],
  closet_dark: ['sfx_closet', 0.4, 0.0], bath_pb: ['sfx_lick', 0.3, 0.2], living_wait: ['sfx_door', 0.3, 0.0],
};

export const ShotSound: React.FC<{shots: ShotLike[]; endAt: number; total: number; music?: string; musicVol?: number}> = ({
  shots, endAt, total, music = 'music_c', musicVol = 0.4,
}) => {
  const segs: AmbSeg[] = [];
  let last = 'living';
  for (const s of shots) {
    if (s.a >= endAt) break;
    const p = placeOf(s.spec) ?? last;
    last = p;
    segs.push([s.a, Math.min(s.b, endAt), p]);
  }
  const fx: {at: number; name: string; vol: number}[] = [];
  const lastAt: Record<string, number> = {};
  for (const s of shots) {
    const id = s.spec.k === 'sc' ? s.spec.id ?? '' : '';
    const e = SCENE_SFX[id];
    if (!e || s.a >= endAt) continue;
    if (lastAt[e[0]] !== undefined && s.a - lastAt[e[0]] < 8) continue; // don't repeat an effect within 8 s
    lastAt[e[0]] = s.a;
    fx.push({at: s.a + e[2], name: e[0], vol: e[1]});
  }
  return (
    <>
      <AmbBed segs={segs} />
      {fx.map((x, i) => <Sfx key={i} at={x.at} name={x.name} vol={x.vol} />)}
      <MusicBed until={total} vol={musicVol} track={music} />
    </>
  );
};
