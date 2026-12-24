// node render.mjs         -> 7 videos MP4 en out/
// node render.mjs stills  -> solo fotogramas de revision
import {bundle} from '@remotion/bundler';
import {renderMedia, renderStill, getCompositions} from '@remotion/renderer';
import path from 'path';

const serveUrl = await bundle({entryPoint: path.resolve('src/index.jsx')});
const browserExecutable = process.env.BROWSER || undefined;
const chromeMode = 'headless-shell';
for (const composition of await getCompositions(serveUrl, {browserExecutable, chromeMode})) {
  const base = {serveUrl, composition, browserExecutable, chromeMode};
  if (process.argv[2] === 'stills') {
    await renderStill({...base, frame: 0, output: `out/${composition.id}-inicio.png`});
    await renderStill({...base, frame: 120, output: `out/${composition.id}.png`});
  } else {
    await renderMedia({...base, codec: 'h264', crf: 18, pixelFormat: 'yuv420p', imageFormat: 'jpeg', jpegQuality: 95, outputLocation: `out/${composition.id}.mp4`});
  }
  console.log(composition.id);
}
