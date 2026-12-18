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

function label(s, x, y, size, color, width, align = 'center', font = 'Helvetica Neue') {
  c.fillStyle = color;
  c.textAlign = align;
  c.textBaseline = 'middle';
  c.font = (size === 30 ? 'bold ' : '') + size + 'px "' + font + '"';
  if (c.measureText(s).width > width) throw Error('Shorten label: ' + s);
  c.fillText(s, x, y);
}

// Coordinates stay in the original image, including during a paired zoom.
const full = [0, 0, 1, 1];
function checkRect(r, name) {
  if (!Array.isArray(r) || r.length !== 4 || !r.every(Number.isFinite) ||
      r[0] < 0 || r[1] < 0 || r[2] <= 0 || r[3] <= 0 ||
      r[0] + r[2] > 1 || r[1] + r[3] > 1) {
    throw Error('Expected [left, top, width, height] inside the image: ' + name);
  }
}

function draw(scene, frame) {
  c.setTransform(1.5, 0, 0, 1.5, 0, 0);
  c.fillStyle = 'black';
  c.fillRect(0, 0, 1280, 720);
  label(scene.title, 56, 54, 30, white, 1168, 'left');
  const step = scene.cues.findLastIndex(cue => cue.start <= frame);
  const active = scene.cues[step];
  const slot = 1180 / scene.panels.length;
  const crop = active.crop ?? full;
  const prior = scene.cues[step - 1]?.crop ?? full;
  const t = Math.min(1, (frame - active.start + 1) / Math.min(12, active.speechEnd - active.start));
  const [u, v, a, b] = crop.map((p, i) => prior[i] + (p - prior[i]) * t*t*(3-2*t));
  scene.panels.forEach((p, j) => {
    const cue = scene.cues[p.at ?? 0];
    if (frame < cue.start) return;
    const im = images.get(p.image);
    const sw = im.width * a, sh = im.height * b;
    const scale = Math.min((slot - 32) / sw, 350 / sh);
    const w = sw * scale, h = sh * scale;
    const x = 50 + slot * (j + 0.5), left = x - w / 2, top = 300 - h / 2;
    c.save();
    const selected = active.panels == null || active.panels.includes(j);
    label(p.label, x, 101, 24, active.panels ? (selected ? gold : gray) : white, slot - 16);
    c.drawImage(im, im.width * u, im.height * v, sw, sh, left, top, w, h);
    const focus = active.focus === undefined ? p.focus : active.focus;
    if (focus && selected) {
      const [fx, fy, fw, fh] = focus;
      const box = [left + (fx-u)*w/a, top + (fy-v)*h/b, fw*w/a, fh*h/b];
      c.save();
      c.beginPath();
      c.rect(left, top, w, h);
      c.clip();
      for (const [color, width] of [['#101018', 5], [gold, 2.5]]) {
        c.strokeStyle = color;
        c.lineWidth = width;
        c.strokeRect(...box);
      }
      c.restore();
    }
    if (p.value != null && step >= (p.valueAt ?? 0))
      label(String(p.value), x, 508, 32, blue, slot - 12, 'center', 'Times New Roman');
    c.restore();
  });
  if (active.note) label(active.note, 640, 554, 22, gray, 1160);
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
      for (const at of [p.at ?? 0, p.valueAt ?? p.at ?? 0]) {
        if (!Number.isInteger(at) || !scene.cues[at] || at < (p.at ?? 0))
          throw Error('Invalid reveal cue for ' + p.label);
      }
      if (p.focus != null) checkRect(p.focus, p.label);
      if (!images.has(p.image)) images.set(p.image, await loadImage(p.image));
    }
    for (const cue of scene.cues) {
      const step = scene.cues.indexOf(cue);
      const [x,y,w,h] = cue.crop ?? full;
      checkRect(cue.crop ?? full, scene.title);
      if (cue.panels != null && (!Array.isArray(cue.panels) || !cue.panels.length ||
          cue.panels.some(i => !Number.isInteger(i) || !scene.panels[i] || (scene.panels[i].at ?? 0) > step)))
        throw Error('Pointing to an unrevealed panel: ' + cue.text);
      scene.panels.forEach((p, i) => {
        if ((p.at ?? 0) > step || (cue.panels && !cue.panels.includes(i))) return;
        const r = cue.focus === undefined ? p.focus : cue.focus;
        if (r == null) return;
        checkRect(r, cue.text);
        if (r[0] < x || r[1] < y || r[0]+r[2] > x+w || r[1]+r[3] > y+h)
          throw Error('Focus outside final crop: ' + cue.text);
      });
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
      cue.speechStart = first;
      cue.speechEnd = first + n;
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
      draw(scene, cue.speechStart);
      fs.writeFileSync('build/onset-' + cue.start + '.png', canvas.toBuffer('image/png'));
      draw(scene, cue.speechEnd - 1);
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
