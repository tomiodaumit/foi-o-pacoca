import {bundle} from '@remotion/bundler';
import {renderMedia, selectComposition} from '@remotion/renderer';
const o = {browserExecutable: '/usr/bin/google-chrome', chromiumOptions: {gl: 'swangle'}};
const serveUrl = await bundle({entryPoint: 'src/index.ts', publicDir: 'public'});
const [id, ...ranges] = process.argv.slice(2);
const composition = await selectComposition({serveUrl, id, ...o});
for (const r of ranges) {
  const [a, b] = r.split('-').map(Number);
  await renderMedia({composition, serveUrl, codec: 'h264', outputLocation: `out/test_${a}.mp4`, frameRange: [a, b], concurrency: 2, x264Preset: 'veryfast', ...o});
  console.log('done', r);
}

import('fs').then(fs => { try { fs.rmSync(serveUrl, {recursive: true, force: true}); } catch (e) {} });
