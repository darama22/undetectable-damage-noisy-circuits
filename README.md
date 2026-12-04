# How Much Can Light-Weight Checks Miss? Maximum Undetectable Damage in Noisy Quantum Circuits

Author: Daniel Ramírez Atienza · daniramirezatienza@gmail.com

A user who runs a circuit on an untrusted quantum cloud can usually afford only light-weight checks: a few expectation
values compared with trusted reference values. This repository computes how far a provider can shift the observable the
user cares about while passing every check, for a manipulation inserted at any layer of a noisy circuit.

## Contents

| Path | What it is |
|---|---|
| [`investigacion/paper/paper_final.pdf`](investigacion/paper/paper_final.pdf) | The paper (preprint) |
| [`investigacion/paper/paper_final.md`](investigacion/paper/paper_final.md) | Its Markdown source; `md_a_pdf.py` rebuilds the PDF |
| [`investigacion/paper/figures/`](investigacion/paper/figures/) | Figures and the script that draws them from saved data |
| [`investigacion/experimentos/`](investigacion/experimentos/) | Experiments 001–017: scripts, raw results (JSON) and notes |
| [`investigacion/demostraciones/`](investigacion/demostraciones/) | Long-form proofs |
| [`qguard/`](qguard/) | `qguard`, a Python tool that estimates the undetectable damage for a given circuit |

The research notes (log, hypotheses, results, glossary) are in Spanish; the paper is in English.

## Quick start

```bash
pip install -r requirements.txt
cd qguard
python -m pytest            # 60 tests
python -m qguard --help
```

Every number in the paper can be regenerated from the scripts and data in `investigacion/experimentos/`.

## License

MIT, see [LICENSE](LICENSE).
