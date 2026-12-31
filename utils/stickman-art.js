// Local stick-figure illustrator for the "stickman" format. It only reads the
// script; it never changes the wording or the order of the narration.
const fs = require('fs').promises;
const path = require('path');
const sharp = require('sharp');
const tomModel = require('../personajes/tom/pose');

const POSES = {
  // [elbow, hand] per arm and [knee, foot] per leg, relative to neck (arms) and hip (legs).
  stand: { arms: [[-35, 45, -45, 95], [35, 45, 45, 95]], legs: [[-20, 60, -32, 122], [20, 60, 32, 122]] },
  walk: { arms: [[-25, 45, -55, 80], [28, 45, 58, 75]], legs: [[-28, 55, -55, 115], [22, 60, 42, 122]] },
  run: { arms: [[-45, 25, -40, -15], [45, 35, 85, 10]], legs: [[-45, 45, -95, 75], [45, 40, 45, 115]] },
  jump: { arms: [[-45, -10, -75, -60], [45, -10, 75, -60]], legs: [[-40, 45, -35, 100], [40, 45, 35, 100]] },
  sit: { arms: [[-30, 45, 5, 80], [30, 45, 55, 75]], legs: [[50, 5, 52, 70], [68, 12, 76, 75]] },
  point: { arms: [[-35, 45, -45, 95], [50, 10, 108, -8]], legs: [[-20, 60, -32, 122], [20, 60, 32, 122]] },
  reach: { arms: [[30, 30, 90, 35], [45, 15, 105, 10]], legs: [[-30, 55, -55, 118], [25, 60, 35, 122]] },
  carry: { arms: [[-38, 42, 20, 52], [45, 38, 62, 18]], legs: [[-30, 55, -38, 120], [30, 55, 38, 120]] },
  cheer: { arms: [[-45, -25, -60, -85], [45, -25, 60, -85]], legs: [[-22, 60, -38, 122], [22, 60, 38, 122]] },
  sad: { arms: [[-18, 50, -18, 100], [18, 50, 18, 100]], legs: [[-14, 60, -18, 122], [14, 60, 18, 122]] }
};
const MOODS = ['neutral', 'happy', 'sad', 'surprised', 'scared'];
const PROPS = ['rock', 'backpack', 'house', 'tree', 'chair', 'bus', 'bridge', 'door', 'bed', 'clock', 'calendar',
  'money', 'ball', 'box', 'sun', 'moon', 'cloud', 'grass', 'water', 'crack', 'question', 'exclamation', 'heart', 'car', 'mountain'];
const WHO = ['hero', 'friend', 'parent', 'child', 'stranger'];
const INK = '#1d1d1f';
const ACCENTS = { hero: '#e5383b', friend: '#2a7de1', parent: '#2e9e5b', child: '#f4a100', stranger: '#8a8a8a' };

const line = (x1, y1, x2, y2, extra = '') => `<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" ${extra}/>`;
const shape = (d, fill = 'none') => `<path d="${d}" fill="${fill}"/>`;

// Props are drawn standing on (0,0) inside roughly a 200x200 box.
const PROP_ART = {
  rock: () => shape('M-70 0 L-85 -45 L-45 -100 L30 -110 L80 -60 L65 0 Z', '#b9b9b9'),
  backpack: () => shape('M-60 0 V-100 Q0 -165 60 -100 V0 Z', '#c98a4b') + shape('M-35 -10 H35 V-60 H-35 Z', '#e0a96d'),
  house: () => shape('M-100 0 V-120 H100 V0 Z', '#f3e0c0') + shape('M-120 -115 L0 -210 L120 -115 Z', '#c9655a') + shape('M-25 0 V-65 H25 V0 Z', '#8a5a3b'),
  tree: () => shape('M-15 0 V-110 H15 V0 Z', '#8a5a3b') + '<circle cx="0" cy="-165" r="75" fill="#8fcf82"/>',
  chair: () => shape('M-45 0 V-70 H45 V0 M-45 -70 V-160'),
  bus: () => shape('M-150 -30 V-160 H150 V-30 Z', '#ffd23f') + shape('M-125 -135 H-55 V-90 H-125 Z M-35 -135 H35 V-90 H-35 Z M55 -135 H125 V-90 H55 Z', '#bfe3ff') + '<circle cx="-90" cy="-28" r="28" fill="#444"/><circle cx="90" cy="-28" r="28" fill="#444"/>',
  car: () => shape('M-120 -30 V-80 H-70 L-40 -125 H50 L85 -80 H120 V-30 Z', '#7fb8ff') + '<circle cx="-70" cy="-28" r="28" fill="#444"/><circle cx="70" cy="-28" r="28" fill="#444"/>',
  bridge: () => shape('M-200 -60 H200 V-35 H-200 Z', '#c8a27a') + shape('M-200 -60 Q0 -190 200 -60 M-120 -105 V-60 M0 -125 V-60 M120 -105 V-60'),
  door: () => shape('M-55 0 V-190 H55 V0 Z', '#b07a4f') + '<circle cx="32" cy="-95" r="7" fill="#444"/>',
  bed: () => shape('M-130 0 V-90 M-130 -40 H130 V0') + shape('M-125 -45 H-60 V-75 H-125 Z', '#fff') + shape('M-55 -45 H125 V-70 H-55 Z', '#9cc5ff'),
  clock: () => '<circle cx="0" cy="-90" r="80" fill="#fff"/>' + shape('M0 -90 V-145 M0 -90 L40 -70'),
  calendar: () => shape('M-75 -10 V-150 H75 V-10 Z', '#fff') + shape('M-75 -150 H75 V-115 H-75 Z', '#e5383b') + shape('M-40 -80 H40 M-40 -45 H40'),
  money: () => shape('M-80 -20 V-100 H80 V-20 Z', '#a8dca0') + '<circle cx="0" cy="-60" r="24" fill="none"/>',
  ball: () => '<circle cx="0" cy="-45" r="45" fill="#ff8a65"/>',
  box: () => shape('M-65 0 V-110 H65 V0 Z', '#d9b48f') + shape('M-65 -110 L65 0'),
  sun: () => '<circle cx="0" cy="-60" r="50" fill="#ffd23f"/>' + shape('M0 -130 V-160 M0 10 V40 M-70 -60 H-100 M70 -60 H100 M-50 -110 L-72 -132 M50 -110 L72 -132 M-50 -10 L-72 12 M50 -10 L72 12'),
  moon: () => shape('M20 -130 Q-80 -110 -55 -40 Q-20 20 55 -20 Q-20 -25 -20 -70 Q-20 -110 20 -130 Z', '#fff2a8'),
  cloud: () => shape('M-80 -30 Q-110 -80 -55 -85 Q-45 -135 10 -115 Q60 -135 70 -85 Q120 -75 85 -30 Z', '#fff'),
  grass: () => shape('M-90 0 L-75 -35 L-60 0 L-40 -50 L-20 0 L0 -40 L18 0 L40 -55 L58 0 L75 -30 L90 0', '#8fcf82'),
  water: () => shape('M-150 -30 Q-110 -60 -75 -30 T0 -30 T75 -30 T150 -30 V0 H-150 Z', '#9cc5ff'),
  crack: () => shape('M-110 0 L-60 14 L-35 -6 L0 26 L25 4 L70 18 L110 -2 M0 26 L-12 55 M25 4 L48 -14'),
  question: () => shape('M-35 -120 Q-35 -170 5 -170 Q48 -165 40 -120 Q35 -95 0 -80 V-55 M0 -22 V-18'),
  exclamation: () => shape('M0 -170 V-70 M0 -35 V-30'),
  heart: () => shape('M0 -30 C-110 -100 -55 -190 0 -125 C55 -190 110 -100 0 -30 Z', '#ff6b81'),
  mountain: () => shape('M-190 0 L-40 -200 L40 -100 L90 -160 L190 0 Z', '#cbd5d9')
};

// The hero is Tom. His design comes only from personajes/tom/tom.js (see FICHA.md); here we choose pose and expression.
const TOM_MOOD = { happy: 'smile', sad: 'sad', surprised: 'wow', scared: 'sad', neutral: 'doubt' };
const TOM_POSE = {
  stand: {},
  walk: { R: [135, -250, 'fist'], L: [-135, -230, 'fist'], legs: [[-75, 0], [60, 0]] },
  run: { R: [150, -330, 'fist'], L: [-150, -270, 'fist'], legs: [[-115, -45], [95, 0]] },
  jump: { R: [185, -440, 'open'], L: [-185, -440, 'open'], legs: [[-60, -10], [70, -25]], lift: 60 },
  sit: { legs: [[70, 0], [115, 0]], drop: 76 },
  point: { R: [225, -390, 'point'] },
  reach: { R: [205, -330, 'open'] },
  carry: { R: [70, -290, 'fist'], L: [-70, -290, 'fist'] },
  cheer: { R: [200, -450, 'open'], L: [-200, -450, 'open'] },
  sad: { nod: 14 }
};

function tom({ x, y, scale, pose, mood, facing }) {
  const { R, L = [-118, -205, 'fist'], legs, drop = 0, lift = 0, nod = 0 } = TOM_POSE[pose] || {};
  const options = { mood: TOM_MOOD[mood] || 'smile', bill: false, L, nod, lx: facing === 'left' ? -0.7 : 0.7 };
  if (R) options.R = R;
  if (legs) {
    options.pies = legs.map(([fx, fy]) => [fx, 1, fy - drop - 14]);
    options.piernas = legs.map(([fx, fy], index) => {
      const hip = index ? 30 : -30;
      const bend = drop ? `${fx} -222` : `${(hip + fx) / 2 + 20} ${-112 + fy * 0.6}`;
      return `M${hip} -190 Q${bend} ${fx - 2} ${fy - drop - 28}`;
    });
  }
  const size = scale * 0.38;
  return `<g transform="translate(${x} ${y - (lift - drop) * size}) scale(${size})">${tomModel.svg('tom', [options])}</g>`;
}

function person({ x, y, scale, pose, mood, who, facing }) {
  if (who === 'hero') return tom({ x, y, scale, pose, mood, facing });
  const art = POSES[pose] || POSES.stand;
  const neck = pose === 'sad' ? [12, -88] : [0, -90];
  const hip = [0, 0];
  const limbs = [
    ...art.arms.map(([ex, ey, hx, hy]) => `<polyline points="${neck[0]},${neck[1] + 8} ${neck[0] + ex},${neck[1] + ey} ${neck[0] + hx},${neck[1] + hy}"/>`),
    ...art.legs.map(([kx, ky, fx, fy]) => `<polyline points="${hip[0]},${hip[1]} ${kx},${ky} ${fx},${fy}"/>`)
  ].join('');
  const [hx, hy] = [neck[0] + (pose === 'sad' ? 8 : 0), neck[1] - 42];
  const mouth = {
    happy: `M${hx - 16} ${hy + 12} Q${hx} ${hy + 30} ${hx + 16} ${hy + 12}`,
    sad: `M${hx - 16} ${hy + 24} Q${hx} ${hy + 8} ${hx + 16} ${hy + 24}`,
    surprised: `M${hx - 7} ${hy + 18} a7 9 0 1 0 14 0 a7 9 0 1 0 -14 0`,
    scared: `M${hx - 16} ${hy + 20} l8 -6 l8 6 l8 -6 l8 6`,
    neutral: `M${hx - 12} ${hy + 18} H${hx + 12}`
  }[mood] || '';
  const accent = ACCENTS[who] || ACCENTS.stranger;
  const size = scale * (who === 'child' ? 0.65 : who === 'parent' ? 1.15 : 1);
  return `<g transform="translate(${x} ${y - (pose === 'sit' ? 76 : 122) * size}) scale(${size * (facing === 'left' ? -1 : 1)} ${size})">
    ${line(neck[0], neck[1], hip[0], hip[1])}${limbs}
    <circle cx="${hx}" cy="${hy}" r="42" fill="#fff"/>
    <circle cx="${hx - 14}" cy="${hy - 8}" r="5" fill="${INK}" stroke="none"/><circle cx="${hx + 14}" cy="${hy - 8}" r="5" fill="${INK}" stroke="none"/>
    ${shape(mouth)}
    ${shape(`M${neck[0] - 20} ${neck[1]} Q${neck[0]} ${neck[1] + 16} ${neck[0] + 20} ${neck[1]} L${neck[0] - 34} ${neck[1] + 34}`, 'none').replace('fill="none"', `fill="none" stroke="${accent}" stroke-width="14"`)}
  </g>`;
}

const clamp = (value, min, max, fallback) => Number.isFinite(Number(value)) ? Math.min(max, Math.max(min, Number(value))) : fallback;
const pick = (value, list, fallback) => list.includes(value) ? value : fallback;

// Accept only known values, so model output can never inject markup.
function normalizeScene(scene = {}) {
  const actors = (Array.isArray(scene.actors) ? scene.actors : []).slice(0, 3).map((actor, index) => ({
    who: pick(actor?.who, WHO, index ? 'friend' : 'hero'),
    pose: pick(actor?.pose, Object.keys(POSES), 'stand'),
    mood: pick(actor?.mood, MOODS, 'neutral'),
    x: clamp(actor?.x, 0.1, 0.9, 0.3 + index * 0.35),
    facing: actor?.facing === 'left' ? 'left' : 'right'
  }));
  const props = (Array.isArray(scene.props) ? scene.props : []).slice(0, 4)
    .filter(prop => PROPS.includes(prop?.type))
    .map(prop => ({ type: prop.type, x: clamp(prop.x, 0.05, 0.95, 0.75), size: clamp(prop.size, 0.4, 2.5, 1), sky: Boolean(prop.sky) }));
  return { actors, props, shot: scene.shot === 'close' ? 'close' : 'wide' };
}

// Used when no plan is available: varied poses, so frames never repeat in a row.
function fallbackScene(index, total) {
  const poses = ['stand', 'walk', 'point', 'sad', 'reach', 'sit', 'carry', 'run', 'jump', 'cheer'];
  const pose = poses[Math.min(poses.length - 1, Math.floor((index / Math.max(1, total)) * poses.length))];
  return normalizeScene({
    actors: [{ pose, x: index % 2 ? 0.62 : 0.38, mood: pose === 'sad' ? 'sad' : pose === 'cheer' ? 'happy' : 'neutral' }],
    props: [{ type: index % 3 === 0 ? 'cloud' : index % 3 === 1 ? 'tree' : 'question', x: index % 2 ? 0.2 : 0.8, sky: index % 3 === 0 }]
  });
}

function sceneSvg(scene, width, height) {
  const unit = Math.min(width, height * 1.3) / 1080;
  const ground = Math.round(height * (height > width ? 0.72 : 0.82));
  const close = scene.shot === 'close';
  const props = scene.props.map(prop =>
    `<g transform="translate(${prop.x * width} ${prop.sky ? height * 0.28 : ground}) scale(${prop.size * unit * 1.4})">${PROP_ART[prop.type]()}</g>`).join('');
  const actors = scene.actors.map(actor => person({
    ...actor, x: actor.x * width, y: ground, scale: unit * (close ? 2.1 : 1.45)
  })).join('');
  return `<svg xmlns="http://www.w3.org/2000/svg" width="${width}" height="${height}">
    <rect width="100%" height="100%" fill="#fbf7ef"/>
    <g stroke="${INK}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round" fill="none">
      ${line(width * 0.04, ground + 4, width * 0.96, ground + 4)}${props}${actors}
    </g>
  </svg>`;
}

// One frame per spoken line, grouped by the script's own parts.
function narrationBeats(script = {}) {
  const beats = [];
  const add = (group, text) => { if (String(text || '').trim()) beats.push({ group, text: String(text).trim() }); };
  add(0, script.hook?.text || script.title);
  const sections = script.mainContent?.sections || [];
  sections.forEach((section, index) => [].concat(section.content || []).forEach(text => add(index + 1, text)));
  add(sections.length + 1, script.callToAction?.subscribe);
  return beats;
}

async function planScenes(beats, aiTextService, logger) {
  const scenes = [];
  if (aiTextService?.isAvailable?.()) {
    for (let start = 0; start < beats.length; start += 12) {
      const batch = beats.slice(start, start + 12);
      const prompt = `You are the storyboard artist of a stick-figure video. For each narration line, describe one drawing that shows what it says. Do not rewrite the lines.
Return only valid JSON: {"scenes":[{"description":"in English, what the picture shows: who, expression, action, place, key objects; thought bubbles when someone imagines something","shot":"wide|close","actors":[{"who":"${WHO.join('|')}","pose":"${Object.keys(POSES).join('|')}","mood":"${MOODS.join('|')}","x":0.35,"facing":"right|left"}],"props":[{"type":"${PROPS.join('|')}","x":0.75,"size":1,"sky":false}]}]}
Exactly ${batch.length} scenes, same order. "hero" is the protagonist (the "you" of the narration). Vary shot, pose and position between neighbors. One clear focal point. x goes from 0 (left) to 1 (right). size goes from 0.4 to 2.5: make things bigger as the story escalates.
Story so far: ${beats.slice(Math.max(0, start - 4), start).map(beat => beat.text).join(' ')}
Lines:
${batch.map((beat, index) => `${index + 1}. ${beat.text}`).join('\n')}`;
      try {
        const response = String(await aiTextService.generateText(prompt, { maxTokens: 2500, temperature: 0.4 }));
        const parsed = JSON.parse(response.match(/\{[\s\S]*\}/)[0]);
        batch.forEach((_, index) => {
          if (parsed.scenes?.[index]) {
            scenes[start + index] = { ...normalizeScene(parsed.scenes[index]), description: String(parsed.scenes[index].description || '').trim().slice(0, 600) };
          }
        });
      } catch (error) {
        logger?.warn?.(`Stickman storyboard failed for lines ${start + 1}-${start + batch.length}; using default poses: ${error.message}`);
      }
    }
  }
  return beats.map((_, index) => scenes[index] || fallbackScene(index, beats.length));
}

async function renderScene(scene, outputPath, { width = 1920, height = 1080 } = {}) {
  await fs.mkdir(path.dirname(outputPath), { recursive: true });
  await sharp(Buffer.from(sceneSvg(scene, width, height))).png().toFile(outputPath);
  return outputPath;
}

// The look of the AI-generated frames. Without a reference picture this text alone defines the hero.
// STICKMAN_LOOK: "color" (full color) or "ink" (black and white with color accents).
const CHARACTERS = 'Characters are white stick-figure people with round heads, very large expressive eyes, clear eyebrows and mouths, thin white limbs and rounded hands, wearing simple clothes.';
const LOOKS = {
  color: `Bright 2D cartoon illustration, thick black outlines, soft cel shading, saturated colors, detailed but softly blurred background. ${CHARACTERS}`,
  ink: `Black and white 2D cartoon illustration, bold black ink outlines, flat white fills, simple light-gray background. Only the one to three objects that matter most to the story are in full color; everything else stays black, white and gray. ${CHARACTERS}`
};
const HERO = 'The protagonist is TOM, 20, a 2D stick figure with volume (2.5D): big round white head, messy spiky white hair always with the same silhouette, large eyes with black pupils and two highlights, thick black eyebrows, no nose, no ears, no beard, thin white limbs with simple hands, dark gray hoodie (#4a4b5a) with a V neck and white drawstrings over a white shirt, dark shorts (#3d4257), plain dark gray sneakers with white soles, black backpack. Thick dark outlines (#2a1408), soft shading. Never change his face, hair, colors, proportions or clothes.';

function imagePrompt(beat, scene, hasReference) {
  const look = LOOKS[String(process.env.STICKMAN_LOOK || 'color').toLowerCase()] || LOOKS.color;
  return `${look} ${HERO}${hasReference ? ' Match the drawing style and the protagonist of the reference image exactly, but compose a new scene; do not copy its objects, text or layout.' : ''}
Scene: ${scene.description || beat.text}
It illustrates this narration (do not write it in the picture): "${beat.text}"
One clear focal point. Only short signs or price tags the scene needs, spelled correctly in the language of the narration. No captions, subtitles, watermarks, brand names or logos.`;
}

async function renderStickmanFrames({ script, aiTextService, outputDir, prefix, size, logger, generateImage, reference }) {
  const beats = narrationBeats(script);
  const scenes = await planScenes(beats, aiTextService, logger);
  const frames = [];
  for (const [index, beat] of beats.entries()) {
    const framePath = path.join(outputDir, `${prefix}_${String(index).padStart(3, '0')}.png`);
    if (generateImage) {
      // The first frame becomes the reference when none was supplied, to keep one character.
      const anchor = reference || frames[0]?.path;
      await generateImage(imagePrompt(beat, scenes[index], Boolean(anchor)), framePath, { references: anchor ? [anchor] : [], size });
      await fs.writeFile(framePath, await sharp(framePath).resize(size.width, size.height, { fit: 'cover' }).png().toBuffer());
    } else {
      await renderScene(scenes[index], framePath, size);
    }
    frames.push({ ...beat, path: framePath });
  }
  return frames;
}

// Share of the narration time each frame gets, proportional to its word count.
function frameDurations(frames, totalSeconds) {
  const words = frames.map(frame => frame.text.split(/\s+/).filter(Boolean).length + 1);
  const total = words.reduce((sum, count) => sum + count, 0);
  return words.map(count => (count / total) * totalSeconds);
}

const isStickman = script => String(script?.metadata?.strategy?.contentType || '').toLowerCase() === 'stickman';

module.exports = { renderStickmanFrames, renderScene, fallbackScene, normalizeScene, narrationBeats, frameDurations, isStickman, sceneSvg, imagePrompt };
