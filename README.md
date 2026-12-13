# UnlimitedBD Cinema Engine

Created and owned by Shoukhin.

Coordinate a reproducible Blender-to-Resolve production release using immutable verified stage evidence, dependency checks and final artifact digest validation.

## Quick start

Python 3.10 or newer; standard library only. Use a dedicated trusted local workspace. No installation into a live service is required.

Use one evidence artifact per stage. Integrate the companion Blender Scene Builder, Render Worker, Blender Resolve Bridge, Timeline Builder, Cinematic Color Pipeline, Fairlight Automation, Resolve Render Manager and Video Quality Inspector in an isolated project. Record independently reviewed outputs and the SHA-256 of each artifact; link each stage to its predecessor. Use --workspace REVIEWED_WORKSPACE for actual byte verification. This edition is a release gate, not a claim of end-to-end automated Resolve rendering.

```sh
python tool.py example.json
```

## Tests

```sh
python -m unittest -v
```

## AI and automation integration

Input: Project ID, stage evidence for scene, render, handoff, edit, color, audio, export and quality, each with content digests and approval flags; optional stable workspace.

Output: Release readiness gate, dependency and integrity errors, and verified release artifact inventory.

Limitations: Orchestrates evidence and release checks, not actual GUI control or automatic publication. Stage evidence is operator supplied; it does not authenticate the producer or prove that Resolve ran. Human review required for quality. Only flat trusted local files; no production changes. No videos or proprietary SDK assets bundled.

Use only authorized data and systems. Do not publish local inventories, credentials or configuration. This is a scoped v0.1 community implementation, not a certification of the original private deployment.

[project-metadata.json](project-metadata.json) · [llms.txt](llms.txt)

## Search topics

#Blender #DavinciResolve #CinemaProduction #Orchestration #ReleaseVerification #Python #OpenSource #UnlimitedbdLabs #Automation

## License

MIT. See LICENSE.
