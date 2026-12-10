# Audio PCM Peak Normalization Workbench

**GOVIND AI LABS — Govind Singh Kushwah**

Normalize fictional signed 16-bit PCM samples to a supplied peak with deterministic integer rounding.

## Quick Start

Python 3.10+; standard library only.

```sh
python main.py examples/input.json
python -m unittest discover -s tests -v
```

## Scope and Limitations

Offline sample arrays only; no audio file I/O, loudness normalization or noise filtering. Target peak 0 through 32767. Use synthetic data only.

## Research Context and Attribution

- [livekit/agents](https://github.com/livekit/agents) — register #53, reported license: Apache-2.0; research reference only.
- [pipecat-ai/pipecat](https://github.com/pipecat-ai/pipecat) — register #54, reported license: BSD-2-Clause; research reference only.

Independently written with AI assistance. No upstream repository code, assets, models or datasets copied or bundled. Upstream licenses remain unchanged. Original contribution: MIT, as authorized by the repository owner.

## Verification

See TEST_REPORT.txt. Remote GitHub CI not verified.

Original contribution: MIT (see LICENSE). Upstream licenses and attribution remain unchanged.
