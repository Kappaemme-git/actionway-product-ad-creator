#!/usr/bin/env node

import { spawnSync } from 'node:child_process';

if (process.argv.includes('--help') || process.argv.includes('-h')) {
  console.log(`
Actionway Product Ad Creator

Install the create-product-ads-with-actionway skill for Codex.

Usage:
  npx skills add Kappaemme-git/actionway-product-ad-creator -g -y \\
    --skill create-product-ads-with-actionway --agent codex
`);
  process.exit(0);
}

console.log('Installing Actionway Product Ad Creator for Codex...\n');
const result = spawnSync('npx', [
  '--yes',
  'skills',
  'add',
  'Kappaemme-git/actionway-product-ad-creator',
  '-g',
  '-y',
  '--skill',
  'create-product-ads-with-actionway',
  '--agent',
  'codex'
], { stdio: 'inherit' });

if (result.error) {
  console.error('Installation failed:', result.error.message);
  process.exit(1);
}
process.exit(result.status ?? 1);
