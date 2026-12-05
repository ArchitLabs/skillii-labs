# Claude Code in VS Code and JetBrains: Setup and Tips

The lab from the SKILLii explainer *Claude Code in VS Code and JetBrains: Setup and Tips*.

The VS Code extension and the JetBrains plugin are the best place to review Claude's edits as diffs. A script is one
thing that still belongs to the terminal: the Claude Code docs say scripting and the Agent SDK are CLI-only.
`explain_log.py` runs the docs' own example from a script:

```
cat build-error.txt | claude -p 'concisely explain the root cause of this build error'
```

It pipes a failed build log (`build-error.txt`) into one non-interactive Claude Code run and prints:

1. what it piped and the prompt;
2. Claude's explanation, cut to six rows;
3. the exit status, which a script can branch on;
4. the tokens, and the cost, priced from the run's own per-model usage at the prices in `prices.py`.

The run is bare (`--bare`: an API key only, no hooks, no CLAUDE.md), has no tools (`--tools ""`), so Claude reads only
the log, and stops at `--max-budget-usd 0.10`. It changes no file.

Prices in `prices.py` are as of 5 December 2026:
[check What's new in Claude Opus 5.5](https://platform.claude.com/docs/en/models/opus-5-5/whats-new-opus-5-5) or the
[pricing page](https://platform.claude.com/docs/en/about-claude/pricing) before relying on them.

| Script | What it shows | Cost to run |
|---|---|---|
| `explain_log.py` | A build log piped through `claude -p` from a script, with its exit status and cost | a few cents on a typical run; `--max-budget-usd 0.10` stops a run near ten cents (the recorded run below prints its cost) |

## Run it

Install Claude Code (see the [quickstart](https://code.claude.com/docs/en/quickstart)), then:

```
export ANTHROPIC_API_KEY=...   # your own key; bare mode uses only this
python explain_log.py
```

`CLAUDE` in `explain_log.py` is the path of the `claude` command on the recording machine; change it to the output of
`which claude` on yours. The model writes its own explanation, so your words, token counts and cost will differ from
run to run.

## Recorded run

<!-- skillii-kit:run pipe-log -->
Recorded run of `python explain_log.py` (5 Dec 2026):

```text
pipe: build-error.txt (12 lines) into claude -p
prompt: concisely explain the root cause of this build error
claude: Root cause: `app/settings.py` does `import yaml`, but PyYAML isn't
in `requirements.txt`, so it never gets installed. The install log shows
only `requests` and `pytest` were installed. When pytest loads
`tests/conftest.py`, it imports `app.settings`, which hits `import yaml` and
fails before any tests run. Fix: Add PyYAML to `requirements.txt`. Note that
the package name differs from the import name: ``` PyYAML==6.0.2 ``` Then …
exit status: 0
tokens in 319, cache write 0, cache read 0, out 385
cost: $0.0090 at the list prices of 5 Dec 2026
```

One run cost $0.009 at the prices in the code.
<!-- /skillii-kit:run pipe-log -->
