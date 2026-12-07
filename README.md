[![make.fun · u-gabrieldo-one-shot-typescript-prompt-formula-7166b351](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/inifikry/ts-prompt-formula-makefun/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/inifikry/ts-prompt-formula-makefun/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
# One-Shot TypeScript Prompt Formula

Entry for the make.fun bounty
`u-gabrieldo-one-shot-typescript-prompt-formula-7166b351`.

A reusable prompt formula a developer pastes to an AI coding agent to
ship a clean, zero-bug TypeScript app in one shot. It sets the agent's
role (senior TypeScript engineer), names non-negotiable engineering
constraints (strict typing with no escape hatches, boundary validation,
explicit error handling, tests, clean build/lint/test gates), defines a
verification loop with the proof the agent must show before calling the
app done, and stays reusable across projects through `[APP]`, `[USER]`,
and `[STACK]` placeholders plus short variants.

## Run

```sh
python3 main.py
```

Writes the formula to `/output/entry.txt` (UTF-8 text, 1-1000 chars).
