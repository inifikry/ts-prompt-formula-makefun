#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula.

Writes a reusable prompt formula to /output/entry.txt: the text a
developer pastes to an AI coding agent to ship a clean, zero-bug
TypeScript app in a single pass.
"""

import os

ENTRY = """You are a senior TypeScript engineer shipping production code. Build [APP]: [one-line purpose] for [USER], using [STACK, e.g. Node 22 + TypeScript 5.x].

Non-negotiable rules: strict mode on; no `any`, `as any`, `@ts-ignore`, `@ts-expect-error`, or `// eslint-disable`. Every function has explicit types. Validate all external input at the boundary (zod or equivalent); every failure path returns a typed Result or throws a named error, never an empty catch. Test each feature (happy path + one failure path). `npm test`, `npm run build`, and `npm run lint` must all pass with zero warnings.

Before calling it done, verify from a clean checkout: run build, lint, and tests; fix every failure, never loosen a rule to pass. Then show proof: the three commands' output, the test list, and one end-to-end run of the main flow.

Variants: set [APP], [USER], [STACK]; append "CLI only, no UI" or "minimal UI" as needed."""

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY.strip() + "\n"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
