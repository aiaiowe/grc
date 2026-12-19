# AIAIOWE governance, risk and compliance

The master copy of our risk register and control assessments. The trust
center at https://aiaiowe.uk/trust/ is built from a pinned, signed commit of
this repository.

| Path | What |
| :- | :- |
| `risks/register.yaml` | Risk register, including accepted risks |
| `risks/METHOD.md` | Scales, rules and who may accept a risk |
| `controls/` | Status of every control: ISO/IEC 27001:2022, NIST SP 800-53B Low and Moderate, Cyber Essentials v3.3 |
| `controls/evidence.yaml` | Public evidence the controls point to |
| `trust/` | Keys allowed to accept changes, copied from [aiaiowe/trust](https://github.com/aiaiowe/trust) |

## Rules

- We say a control **maps to** a framework. We hold no certificates.
- Every change to `main` is signed by a hardware-held root key. AI agents draft changes on branches; they cannot accept them.
- No raw evidence here: see rule 5 in `risks/METHOD.md`.
- CI fails if an evidence id is missing, a risk lacks an owner or dates, or a review date has passed.

## Embargoed risks

A risk that would help an attacker before it is fixed, such as an unpatched
vulnerability, is held in a private annex until the fix ships, then moved
here with what happened. This file states how many embargoed entries exist
and their highest rating.

Embargoed entries: 0.
