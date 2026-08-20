<p align="center">
  <a href="https://actionway.ai">
    <img src="assets/actionway-sponsor-banner.svg" alt="Sponsored by Actionway" width="100%">
  </a>
</p>

<h1 align="center">Actionway Product Ad Creator</h1>

<p align="center">
  Turn one product image or app screenshot into a finished vertical ad from inside Codex.
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-111111.svg" alt="MIT License"></a>
  <a href="create-product-ads-with-actionway/SKILL.md"><img src="https://img.shields.io/badge/Codex-skill-111111.svg" alt="Codex Skill"></a>
  <a href="https://actionway.ai"><img src="https://img.shields.io/badge/powered%20by-Actionway-6C4DFF.svg" alt="Powered by Actionway"></a>
</p>

> [!NOTE]
> This open-source Codex skill and its launch post are sponsored by [Actionway](https://actionway.ai). The workflow, prompts, composer, demo receipt, and source code remain public and inspectable.

## What it does

Give Codex:

- one product image or app screenshot;
- one truthful product benefit;
- one call to action;
- an optional duration, tone, platform, or budget.

The skill plans the ad, discovers current Actionway video, voice, and music capabilities, shows the exact quote before every paid call, downloads the generated assets, and composes a clean 9:16 MP4 locally.

~~~text
Screenshot + product brief + CTA
                ↓
        Hook and ad script
                ↓
   Actionway video + TTS + music
                ↓
    Local text and audio composition
                ↓
       Final vertical MP4 + receipt
~~~

Exact headline and CTA text are added during local composition. This keeps product UI, logos, typography, and branding sharper than asking a video model to regenerate them.

## Microdex demo

The included example turns a screenshot of [Microdex](https://github.com/Kappaemme-git/microdex), an open-source iPhone companion for Codex, into a five-second vertical launch ad.

<p align="center">
  <a href="outputs/microdex-product-ad.mp4">
    <img src="demo/microdex-preview.png" alt="Microdex product ad preview" width="360">
  </a>
</p>

<p align="center">
  <strong><a href="outputs/microdex-product-ad.mp4">Watch or download the final Microdex ad</a></strong>
</p>

Actual Actionway charges for this demo:

| Component | Capability | Cost |
|---|---|---:|
| Product motion | HappyHorse Image to Video | $1.50 |
| Voiceover | MiniMax TTS | $0.004 |
| Music | Suno V5 | $0.20 |
| **Total** | | **$1.704** |

These prices document this specific execution. The current quote returned by Actionway is always authoritative.

The complete product positioning, creative decisions, prompts, job references, and charges are available in:

- [Microdex product brief](demo/microdex-product-brief.md)
- [Microdex ad brief](demo/microdex-ad-brief.md)
- [Execution receipt](demo/microdex-execution-receipt.md)

## Install

### 1. Install the skill in Codex

Run:

~~~bash
npx skills add Kappaemme-git/actionway-product-ad-creator \
  -g \
  -y \
  --skill create-product-ads-with-actionway \
  --agent codex
~~~

Restart Codex if the new skill does not appear immediately.

### 2. Connect Actionway

Install or connect the Actionway CLI through the onboarding flow at [actionway.ai](https://actionway.ai). The skill uses Actionway for paid media generation.

You can verify the connection with:

~~~bash
actionway --agent-host=codex whoami
~~~

If authentication is required, Codex can run:

~~~bash
actionway --agent-host=codex init
~~~

You approve access in the browser. Never paste credentials into a prompt.

### 3. Check local composition tools

The final composition helper requires:

- Python 3;
- Pillow;
- ffmpeg.

If they are unavailable, the skill can still deliver the generated components and explain the remaining composition step.

## Use

Attach a product image to Codex and use a request like:

~~~text
Use $create-product-ads-with-actionway to turn this product image into a
five-second vertical ad. The main benefit is "[your product benefit]" and
the CTA is "[your CTA]". Show every Actionway quote before spending.
~~~

For an app:

~~~text
Use $create-product-ads-with-actionway to create a vertical launch ad from
this app screenshot. Preserve the interface, add a clear voiceover, and use
the CTA "Download now". Show every quote before execution.
~~~

For a longer video without zoom:

~~~text
Use $create-product-ads-with-actionway to create a 10-second 720x1280 ad
from this image. Keep the camera static with no zoom, preserve the product
exactly, and add subtle environmental motion, voiceover, music, and my CTA.
Show every quote before spending.
~~~

You can replace Microdex with your own app, SaaS, physical product, open-source project, or launch asset. The result depends on the supplied image, truthful product information, selected capabilities, and approved budget.

## What happens after the prompt

1. Codex inspects the product image and turns the brief into a hook, script, motion direction, voiceover, and CTA.
2. It discovers and inspects suitable Actionway capabilities at runtime instead of relying on hardcoded models or prices.
3. Actionway returns the selected capability, effects, and exact USD quote.
4. Nothing is generated until you explicitly approve that individual paid call.
5. Codex waits for each job, downloads the assets, and avoids duplicate paid retries.
6. The bundled composer creates the final MP4 with readable overlays and balanced audio.
7. Codex returns the finished video plus a receipt containing models, charges, and job references.

## Spending and safety

- No Auto Pay.
- No silent paid retries.
- A fresh server quote before every paid component.
- Explicit approval for each paid call.
- Stable job references to prevent duplicate generations.
- No upload of a local image without permission.
- No fabricated product claims or endorsements.
- Product UI and exact text are preserved through local overlays.

## Project structure

~~~text
create-product-ads-with-actionway/
├── SKILL.md                       Codex workflow and guardrails
├── agents/openai.yaml             Skill metadata and default prompt
├── references/ad-playbook.md      Short-form creative guide
└── scripts/compose_product_ad.py  Deterministic MP4 composer

demo/                              Microdex briefs, proof, and receipt
outputs/microdex-product-ad.mp4    Final public demo
bin/install.js                     Skill installer
POST.md                            Ready-to-publish sponsored X post
~~~

## Creator workflow

The skill is focused on product ads, but Actionway supports a broader creator workflow. Codex can discover different capabilities for video, voice, music, images, and other media tasks from one place instead of requiring a separate integration and subscription for every model.

## Try Actionway

Invitation code: **AWUDGZYUJHA**

[Connect Actionway to your agent](https://actionway.ai/connect-agent?invite=AWUDGZYUJHA)

## License

[MIT](LICENSE)
