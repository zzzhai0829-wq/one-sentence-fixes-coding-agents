# One Sentence That Fixes Coding Agents

[![make.fun · u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/zzzhai0829-wq/one-sentence-fixes-coding-agents/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/zzzhai0829-wq/one-sentence-fixes-coding-agents/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

Entry for the make.fun bounty **[One Sentence That Fixes Coding Agents](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)** — one system prompt line that fixes the broken verification loop in AI coding agents.

## The sentence

> Before you claim a fix is done, run the project's own test suite and paste the real output; if a test fails or no test covers the change, say what you could not verify instead of calling it fixed.

One sentence, 196 characters. It targets the failure mode every engineer recognises: the agent declares a fix done without ever proving it works. The line closes that loop with two concrete, checkable behaviours — run the project's own tests and paste the real output — and names the exact fallback when proof is missing: admit it instead of claiming success. It is written as an instruction, not advice, so it pastes into a system prompt or CLAUDE.md unchanged, and it is short enough to remember and act on.

## Why this line wins

- **On subject:** it is a system prompt line for a coding agent, aimed at a real failure mode (the broken verification loop).
- **Precise enough to paste unchanged:** "the project's own test suite" and "paste the real output" leave no room for the agent to substitute its own judgement for evidence.
- **Closes a skipped loop:** the agent would otherwise skip running tests and jump straight to "done"; this line makes proof a precondition of the claim.
- **Short and doable:** 196 characters, one sentence, one rule an agent can follow every time.

## How it works

`main.py` (Python 3, no dependencies, no network) writes the sentence — and nothing else — to `/output/entry.txt`. It is fully deterministic: running it twice produces byte-identical output. `OUTPUT_PATH` overrides the output path.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
