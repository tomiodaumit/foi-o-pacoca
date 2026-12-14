// Re-render single frames of a composition exactly as renderall.mjs does, one tiny mp4 per frame.
// usage: node tools/rerender.mjs CompId outdir 20,43,77
import {bundle} from '@remotion/bundler';
import {renderMedia, selectComposition} from '@remotion/renderer';
const [id, dir, list] = process.argv.slice(2);
const o = {browserExecutable: '/usr/bin/google-chrome', chromiumOptions: {gl: 'swangle'}};
const serveUrl = await bundle({entryPoint: 'src/index.ts', publicDir: 'public'});
const composition = await selectComposition({serveUrl, id, ...o});
for (const k of list.split(',').map(Number)) {
  await renderMedia({composition, serveUrl, codec: 'h264', outputLocation: `${dir}/f${k}.mp4`, frameRange: [k, k], concurrency: 1, x264Preset: 'veryfast', muted: true, ...o});
  console.log('frame', k);
}

import('fs').then(fs => { try { fs.rmSync(serveUrl, {recursive: true, force: true}); } catch (e) {} });
