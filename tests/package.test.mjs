import assert from 'node:assert/strict';
import { execFileSync, spawnSync } from 'node:child_process';
import { mkdtempSync, readFileSync, statSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join, resolve } from 'node:path';
import test from 'node:test';

const root = resolve(import.meta.dirname, '..');
const skillRoot = resolve(root, 'create-product-ads-with-actionway');
const skill = readFileSync(resolve(skillRoot, 'SKILL.md'), 'utf8');
const readme = readFileSync(resolve(root, 'README.md'), 'utf8');
const post = readFileSync(resolve(root, 'POST.md'), 'utf8');
const demo = readFileSync(resolve(root, 'demo/microdex-ad-brief.md'), 'utf8');
const productBrief = readFileSync(resolve(root, 'demo/microdex-product-brief.md'), 'utf8');
const receipt = readFileSync(resolve(root, 'demo/microdex-execution-receipt.md'), 'utf8');
const pkg = JSON.parse(readFileSync(resolve(root, 'package.json'), 'utf8'));

test('ships the product-ad skill, reference, composer, and installer', () => {
  assert.match(skill, /^name: create-product-ads-with-actionway$/m);
  assert.match(skill, /exact USD quote/i);
  assert.match(skill, /compose_product_ad\.py/);
  assert.ok(statSync(resolve(skillRoot, 'references/ad-playbook.md')).isFile());
  assert.ok(statSync(resolve(skillRoot, 'scripts/compose_product_ad.py')).isFile());
  assert.equal(pkg.bin['codex-actionway-product-ad-creator'], 'bin/install.js');
  assert.ok(statSync(resolve(root, 'bin/install.js')).isFile());
});

test('documents sponsorship, Microdex demo, open source, and referral CTA', () => {
  assert.match(readme, /sponsored by \[Actionway\]/i);
  assert.match(readme, /Microdex demo/i);
  assert.match(post, /Sponsored by @Actionway_ai/i);
  assert.match(post, /github\.com\/Kappaemme-git\/actionway-product-ad-creator/i);
  assert.match(post, /invite=AWUDGZYUJHA/i);
  assert.match(demo, /raw\.githubusercontent\.com\/Kappaemme-git\/microdex/i);
  assert.match(productBrief, /Control Codex from your iPhone/i);
  assert.match(productBrief, /must remain awake and online/i);
  assert.match(receipt, /Total Actionway charge: \*\*\$1\.704\*\*/i);
});

test('composer produces a playable vertical MP4 when ffmpeg is available', (context) => {
  const ffmpeg = spawnSync('ffmpeg', ['-version'], { encoding: 'utf8' });
  if (ffmpeg.error || ffmpeg.status !== 0) {
    context.skip('ffmpeg is not available');
    return;
  }

  const temp = mkdtempSync(join(tmpdir(), 'actionway-ad-test-'));
  const video = join(temp, 'motion.mp4');
  const voice = join(temp, 'voice.wav');
  const output = join(temp, 'ad.mp4');

  execFileSync('ffmpeg', [
    '-y', '-f', 'lavfi', '-i', 'color=c=0x151515:s=720x1280:d=1',
    '-c:v', 'libx264', '-pix_fmt', 'yuv420p', video
  ], { stdio: 'ignore' });
  execFileSync('ffmpeg', [
    '-y', '-f', 'lavfi', '-i', 'sine=frequency=440:duration=1', voice
  ], { stdio: 'ignore' });

  execFileSync('python3', [
    resolve(skillRoot, 'scripts/compose_product_ad.py'),
    '--video', video,
    '--voice', voice,
    '--headline', 'Control Codex',
    '--cta', 'Try Microdex',
    '--duration', '1',
    '--output', output
  ], { stdio: 'ignore' });

  assert.ok(statSync(output).size > 1_000);
});
