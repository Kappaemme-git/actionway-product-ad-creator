# Microdex Vertical Ad Demo

## Product facts

- Product: Microdex
- Category: open-source iPhone companion for Codex
- Supported benefit: control a Codex runtime on the user's own Mac from an iPhone
- CTA: Open source on GitHub
- Format: 5 seconds, 9:16, 720p

## Source image

Direct public image URL:

https://raw.githubusercontent.com/Kappaemme-git/microdex/main/microdex-preview.png

The image is owned by the Microdex project and already published in its public repository.

## Hook and overlays

- Headline: `Control Codex from your iPhone`
- CTA: `Open source on GitHub`

## Voiceover

> Meet Microdex. Control Codex from your iPhone, wherever you build.

## Video prompt

> A premium vertical launch shot of the Microdex iPhone interface. Use a slow cinematic push-in with subtle depth and a soft light sweep across the hardware-inspired controls. Add restrained green indicator glow and gentle background parallax. Preserve the complete app layout, Microdex name, interface geometry, buttons, icons, colors, and proportions. Smooth coherent motion, no cuts, no new objects, no text distortion, no interface morphing.

## Music prompt

> Minimal futuristic instrumental for a five-second mobile developer-tool advertisement. Clean electronic pulse, polished and optimistic, subtle build, no vocals, no imitation of an existing artist or song.

## Suggested capability intents

- Video: `animate one app screenshot into a short vertical advertisement while preserving the interface`
- Voice: `convert a short advertising script to speech`
- Music: `generate instrumental background music for a short product advertisement`

Discover and inspect the current Actionway capabilities at runtime. Do not hardcode a provider or price.

## Local composition

After downloading the approved Actionway assets:

```bash
python3 create-product-ads-with-actionway/scripts/compose_product_ad.py \
  --video outputs/microdex-motion.mp4 \
  --voice outputs/microdex-voiceover.mp3 \
  --music outputs/microdex-music.mp3 \
  --headline "Control Codex from your iPhone" \
  --cta "Open source on GitHub" \
  --duration 5 \
  --output outputs/microdex-product-ad.mp4
```
