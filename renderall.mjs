import {bundle} from '@remotion/bundler';
import {renderMedia, selectComposition} from '@remotion/renderer';
const o = {browserExecutable: '/usr/bin/google-chrome', chromiumOptions: {gl: 'swangle'}};
const serveUrl = await bundle({entryPoint: 'src/index.ts', publicDir: 'public'});
for (const [id, out] of process.argv.slice(2).map(a => a.split('='))) {
  const t0 = Date.now();
  const composition = await selectComposition({serveUrl, id, ...o});
  await renderMedia({composition, serveUrl, codec: 'h264', outputLocation: `out/raw_${out}`, concurrency: 2, x264Preset: 'veryfast', crf: 15, ...o});
  console.log('done', id, ((Date.now() - t0) / 1000).toFixed(0) + 's');
}

import('fs').then(fs => { try { fs.rmSync(serveUrl, {recursive: true, force: true}); } catch (e) {} });
