# Design & 3D animation skills

![Nine-layer 3D camera lens separating into glass elements, aperture blades and precision rings before reassembly](assets/optics.gif)

A team library of 71 agent skills from 14 GitHub projects. Choose a small set for the task. Each folder under [skills](skills/) contains an upstream SKILL.md plus its local resources and license notices.

**[Browse the catalog](CATALOG.md)** · [Top skills to add separately](TOP-SKILLS.md) · [Research and selection](SOURCES.md) · [Pinned revisions](catalog.json)

Open **index.html** locally for instant search, category filters and ready-to-copy commands. No server is needed.

## Interactive 3D examples

| [Flight Lab · Helicopter](examples/FlightLab.html) | [V8 · Four-stroke engine](examples/V8.html) |
| --- | --- |
| [![Helicopter rotor assembly separating and reassembling](examples/FlightLab.gif)](examples/FlightLab.gif) | [![Running V8 engine zooming into a moving piston](examples/V8.gif)](examples/V8.gif) |
| Open **Exploded view** to separate the rotor assembly. Change blade tilt in **Lift test** and watch the airflow. | Pick a cylinder, slow the crankshaft and use the cutaway controls to follow the four strokes. |
| [Download FlightLab.html](https://github.com/Dhanushamsanathan/design-3d-animation-skills/raw/refs/heads/main/examples/FlightLab.html) | [Download V8.html](https://github.com/Dhanushamsanathan/design-3d-animation-skills/raw/refs/heads/main/examples/V8.html) |

**Try the controls.** The previews above loop automatically. Download either HTML file and open it in a desktop browser with WebGL 2 enabled. If GitHub shows source code, select **Download raw file**. Each demo runs on its own.

Flight Lab is a custom classroom model with simplified lift and airflow. V8 is the original [Teardown](https://github.com/elvarofficial/teardown) example built from [v8-live](skills/teardown/sims/v8-live). [Third-party notices](examples/NOTICES.txt)

## Choose your starting set

| Project | Install together | Add when needed |
|---|---|---|
| Interactive STEM or exploded product | teardown, motion-design, threejs-interaction | threejs-lighting, threejs-performance |
| Web 3D | threejs-fundamentals, threejs-animation, threejs-materials | threejs-shaders, threejs-asset-pipeline |
| Cinematic product shot | blender-core, blender-hardsurface-modeling, blender-camera-framing, blender-lighting-lookdev | blender-rendering, blender-compositing |
| Character performance | blender-core, blender-character-rigging, blender-animation | blender-facial-shapekeys, blender-clothing |
| Interface design | frontend-design, ui-ux-pro-max | impeccable for critique or figma-designer for Figma |
| Web motion | motion-design, gsap-core, gsap-timeline | gsap-scrolltrigger, gsap-performance |
| Scientific explanation | manim or motion-canvas | threejs for rendered 3D, algorithmic-art for generative diagrams |

## Use with Codex

From the repository root, use Python 3.9+ to search and verify the files. The installer copies only the named skill folders and adds blender-core for Blender selections. Existing folders are skipped, including locally customized copies. It does not execute upstream scripts.

```sh
python3 tools/skills.py list lighting
python3 tools/skills.py verify
python3 tools/skills.py install motion-design threejs-animation teardown --dry-run
python3 tools/skills.py install motion-design threejs-animation teardown
```

The default destination is $CODEX_HOME/skills or ~/.codex/skills. For project-only use, pass an explicit destination such as `--dest /path/to/project/.agents/skills`. To install manually, copy the entire selected folder. Start a new Codex conversation and name the skills in your brief.

> Use motion-design, teardown and threejs-interaction. Build an offline 3D model of a bicycle hub for ages 9–12. Let students pause, orbit, separate the parts, click a bearing and reassemble the model. Show what spins and what stays still. Check the classroom projector resolution.

## Runtime setup

- **Three.js and GSAP** supply guidance. Install the libraries in your app when needed. The Three.js collection targets r186. The standalone threejs skill covers frame-based capture.
- **Teardown** includes the Three.js simulator kit and three example machines. From the installed teardown directory, use Node.js 20+, run `npm ci`, then `npx playwright install chromium`. Try `node sims/build.mjs v8-live`. Video capture uses FFmpeg and audio uses Python 3. Set CHROMIUM to the full browser executable if the headless shell cannot initialize WebGL.
- **Blender** requires a separate Blender installation. The upstream collection targets 5.2 LTS and 5.3. Start with blender-core and use a copy of the scene for any script that changes it.
- **Design** tools vary. UI UX Pro Max uses local Python scripts. The Figma and Stitch workflows can need connected accounts. Oil Motion's primary instructions are in Chinese.
- **Animation** tools may require Node.js, Rust, uv, FFmpeg or downloaded packages. Read the selected skill before setup. Inspect network access and external service requirements before using private assets.

## Team review

Keep only the skills a project uses active. Review new scripts and their dependencies before running them. The hash check detects changes against the bundled manifest. It does not establish script safety. Test playback, framing, accessibility, performance and export on the receiving device. Keep source notices with redistributed copies.

For updates, use the commit and source path in catalog.json, compare the incoming files, review changed dependencies and licenses, refresh the hashes and catalog, then verify again. No automatic updates or Git hooks are installed.
