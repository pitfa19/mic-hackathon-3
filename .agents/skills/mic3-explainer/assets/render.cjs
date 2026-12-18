// Copy beside scenes.json. Edit draw() for motion specific to the method.
const { createCanvas, loadImage } = require('@napi-rs/canvas');
const fs = require('node:fs');
const { spawn, execFileSync } = require('node:child_process');
const { once } = require('node:events');
process.chdir(__dirname);

const input = process.argv.slice(2).find(arg => arg !== '--proof') || 'scenes.json';
const scenes = JSON.parse(fs.readFileSync(input, 'utf8'));
const proof = process.argv.includes('--proof');
const fps = 30, rate = 24000, samples = rate / fps;
const canvas = createCanvas(1920, 1080), c = canvas.getContext('2d');
const white = '#fbfbfb', gray = '#c5c5c5', gold = '#ffd054', blue = '#67d7f0';
const images = new Map();
const clamp = t => Math.max(0, Math.min(1, t));

function label(s, x, y, size, color, width, align = 'center', font = 'Helvetica Neue') {
  c.fillStyle = color;
  c.textAlign = align;
  c.textBaseline = 'middle';
  c.font = (size === 30 ? 'bold ' : '') + size + 'px "' + font + '"';
  if (c.measureText(s).width > width) throw Error('Shorten label: ' + s);
  c.fillText(s, x, y);
}

function draw(scene, frame) {
  c.setTransform(1.5, 0, 0, 1.5, 0, 0);
  c.fillStyle = 'black';
  c.fillRect(0, 0, 1280, 720);
  label(scene.title, 56, 54, 30, white, 1168, 'left');
  const step = scene.cues.findLastIndex(cue => cue.start <= frame);
  const slot = 1180 / scene.panels.length;
  scene.panels.forEach((p, j) => {
    const cue = scene.cues[p.at ?? 0];
    const elapsed = frame - cue.start;
    if (elapsed < 0) return;
    const im = images.get(p.image);
    const scale = Math.min((slot - 32) / im.width, 390 / im.height);
    const w = im.width * scale, h = im.height * scale;
    const x = 50 + slot * (j + 0.5), left = x - w / 2, top = 347 - h / 2;
    c.save();
    c.globalAlpha = clamp((elapsed + 1) / 10);
    label(p.label, x, 114, 24, white, slot - 16);
    c.drawImage(im, left, top, w, h);
    if (p.focus && elapsed >= 10) {
      const [u, v, a, b] = p.focus;
      c.strokeStyle = gold;
      c.lineWidth = 2;
      c.strokeRect(left + u * w, top + v * h, a * w, b * h);
    }
    if (p.value != null) label(String(p.value), x, 578, 35, blue, slot - 12, 'center', 'Times New Roman');
    c.restore();
  });
  const note = scene.cues[step].note;
  if (note) label(note, 640, 645, 22, gray, 1160);
}

function stamp(frame) {
  return new Date(Math.round(frame * 1000 / fps)).toISOString().slice(11, 23).replace('.', ',');
}

async function main() {
  let frame = 0, index = 0;
  const audio = [], captions = [];
  if (!scenes.length) throw Error('No scenes');
  for (const scene of scenes) {
    if (!scene.cues.length || !scene.panels.length) throw Error('Empty scene: ' + scene.title);
    for (const p of scene.panels) {
      if (!scene.cues[p.at ?? 0]) throw Error('Unknown cue for ' + p.label);
      if (!images.has(p.image)) images.set(p.image, await loadImage(p.image));
    }
    for (const cue of scene.cues) {
      // Normalize each recording to mono 16-bit PCM. Time every reveal from actual speech.
      const pcm = execFileSync('ffmpeg', ['-v', 'error', '-i', cue.audio, '-vn',
        '-ac', '1', '-ar', String(rate), '-f', 's16le', '-'], {maxBuffer: 32 << 20});
      if (!pcm.length || !cue.text.trim()) throw Error('Empty cue: ' + cue.audio);
      const n = Math.ceil(pcm.length / (2 * samples));
      cue.start = frame;
      const lead = cue === scene.cues[0] ? 9 : 2;
      const tail = cue === scene.cues.at(-1) ? 15 : 6;
      const padded = Buffer.alloc((lead + n + tail) * 2 * samples);
      pcm.copy(padded, lead * 2 * samples);
      audio.push(padded);
      const first = frame + lead;
      captions.push(++index + '\n' + stamp(first) + ' --> ' + stamp(first + n) + '\n' + cue.text.trim() + '\n');
      frame = cue.end = first + n + tail;
    }
  }
  fs.mkdirSync('build', {recursive:true});
  fs.writeFileSync('build/timeline.json', JSON.stringify(scenes, null, 2));
  fs.writeFileSync('build/captions.srt', captions.join('\n'));
  console.log(frame + ' frames, ' + (frame / fps).toFixed(2) + ' seconds');
  if (proof) {
    for (const scene of scenes) for (const cue of scene.cues) {
      draw(scene, cue.end - 1);
      fs.writeFileSync('build/proof-' + cue.start + '.png', canvas.toBuffer('image/png'));
    }
    return;
  }
  fs.writeFileSync('build/voice.pcm', Buffer.concat(audio));
  const child = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgba',
    '-s', '1920x1080', '-r', String(fps), '-i', '-', '-an', '-c:v', 'libx264', '-preset',
    'veryfast', '-crf', '16', '-pix_fmt', 'yuv420p', 'build/picture.mp4'],
    {stdio:['pipe','inherit','inherit']});
  const closed = once(child, 'close');
  try {
    for (const scene of scenes) {
      console.log(scene.title);
      for (let f = scene.cues[0].start; f < scene.cues.at(-1).end; f++) {
        draw(scene, f);
        if (!child.stdin.write(canvas.data())) await once(child.stdin, 'drain');
      }
    }
  } finally {
    child.stdin.end();
  }
  if ((await closed)[0] !== 0) throw Error('Encoding failed');
  // Encode audio separately. Some FFmpeg builds stall with loudnorm and mov_text together.
  const ffmpeg = args => execFileSync('ffmpeg', ['-nostdin', '-v', 'error', '-y', ...args], {stdio:'inherit'});
  ffmpeg(['-f', 's16le', '-ar', String(rate), '-ac', '1', '-i', 'build/voice.pcm',
    '-af', 'loudnorm=I=-16:TP=-1.5:LRA=9', '-ar', '48000', '-c:a', 'aac', '-b:a', '160k',
    'build/audio.m4a']);
  ffmpeg(['-i', 'build/picture.mp4', '-i', 'build/audio.m4a', '-i', 'build/captions.srt',
    '-map', '0:v', '-map', '1:a', '-map', '2:s', '-c:v', 'copy', '-c:a', 'copy',
    '-c:s', 'mov_text', '-movflags', '+faststart', 'build/review.mp4']);
}
main().catch(e => { console.error(e); process.exitCode = 1; });
