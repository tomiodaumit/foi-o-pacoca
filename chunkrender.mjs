import {bundle} from '@remotion/bundler';
import {renderMedia, selectComposition} from '@remotion/renderer';
import fs from 'fs';
const o = {browserExecutable: '/usr/bin/google-chrome', chromiumOptions: {gl: 'swangle'}};
const [id, size='1500'] = process.argv.slice(2);
const dir = `out/chunks_${id}`; fs.mkdirSync(dir, {recursive: true});
const serveUrl = await bundle({entryPoint: 'src/index.ts', publicDir: 'public'});
const composition = await selectComposition({serveUrl, id, ...o});
const N = composition.durationInFrames, S = +size;
console.log('frames', N);
if (!fs.existsSync(`${dir}/audio.wav`)) {
  await renderMedia({composition, serveUrl, codec: 'wav', outputLocation: `${dir}/audio.tmp.wav`, ...o});
  fs.renameSync(`${dir}/audio.tmp.wav`, `${dir}/audio.wav`); console.log('audio done');
}
for (let a = 0; a < N; a += S) {
  const b = Math.min(N - 1, a + S - 1), f = `${dir}/v_${String(a).padStart(6,'0')}.mp4`;
  if (fs.existsSync(f)) continue;
  const t0 = Date.now();
  await renderMedia({composition, serveUrl, codec: 'h264', muted: true, outputLocation: `${dir}/tmp.mp4`, frameRange: [a, b], concurrency: 2, x264Preset: 'veryfast', crf: 15, ...o});
  fs.renameSync(`${dir}/tmp.mp4`, f); console.log('chunk', a, b, ((Date.now()-t0)/1000).toFixed(0)+'s');
}
console.log('ALL CHUNKS DONE');
