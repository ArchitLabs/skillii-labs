"""Pipe a build log through Claude Code from a script: the docs' own
example, cat build-error.txt | claude -p "...", run from Python so the
answer, the exit status and the cost print as rows. No tools, no edits:
Claude reads only the log. ANTHROPIC_API_KEY comes from the environment."""
import json
import os
import subprocess
import textwrap
from pathlib import Path

from prices import PRICES_DATE, cost_usd

ROOT = Path(__file__).resolve().parent
CLAUDE = "/opt/homebrew/bin/claude"           # the Claude Code CLI
PROMPT = "concisely explain the root cause of this build error"
FLAGS = ["--bare",                             # API key only: no hooks, no CLAUDE.md
         "--model", "claude-opus-5-5",
         "--tools", "",                        # no tools: the log is all it reads
         "--max-budget-usd", "0.10",           # a hard stop on spend
         "--no-session-persistence",
         "--output-format", "json"]            # answer, usage and cost as JSON
QUIET = {"CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC": "1", "DISABLE_AUTOUPDATER": "1",
         "DISABLE_TELEMETRY": "1", "DISABLE_ERROR_REPORTING": "1"}


def pipe(log: str) -> tuple[int, dict]:
    """Run claude -p with the log on stdin; return its exit status and JSON."""
    home = ROOT / ".session-home"               # Claude Code's own files go here
    home.mkdir(exist_ok=True)
    env = {**os.environ, **QUIET, "HOME": str(home), "CLAUDE_CODE_TMPDIR": str(home)}
    proc = subprocess.run([CLAUDE, "-p", PROMPT, *FLAGS], input=log, cwd=ROOT,
                          env=env, capture_output=True, text=True, timeout=150)
    try:
        return proc.returncode, json.loads(proc.stdout)
    except ValueError:                          # no JSON: say so, never stderr
        return proc.returncode, {}


def cost_rows(out: dict) -> None:
    """Tokens and cost from the run's own per-model usage, at the dated prices."""
    usage = out.get("modelUsage") or {}
    keys = ("inputTokens", "cacheCreationInputTokens", "cacheReadInputTokens", "outputTokens")
    t = [sum(u.get(k, 0) for u in usage.values()) for k in keys]
    print(f"tokens in {t[0]:,}, cache write {t[1]:,}, cache read {t[2]:,}, out {t[3]:,}")
    total, unpriced = 0.0, []
    for model, use in usage.items():
        usd = cost_usd(model, use)
        if usd is None:                         # not in prices.py: Claude Code's estimate
            usd, unpriced = use.get("costUSD", 0.0), unpriced + [model]
        total += usd
    note = f" ({', '.join(unpriced)} at Claude Code's estimate)" if unpriced else ""
    print(f"cost: ${total:.4f} at the list prices of {PRICES_DATE}{note}")


def main() -> int:
    log = (ROOT / "build-error.txt").read_text()
    print(f"pipe: build-error.txt ({len(log.splitlines())} lines) into claude -p")
    print(f"prompt: {PROMPT}", flush=True)
    code, out = pipe(log)
    answer = " ".join(str(out.get("result") or out.get("subtype") or "no JSON result").split())
    for row in textwrap.wrap(f"claude: {answer.replace('**', '')}", 76, max_lines=6,
                             placeholder=" …"):
        print(row)
    print(f"exit status: {code}")
    if out:
        cost_rows(out)
    return code


if __name__ == "__main__":
    raise SystemExit(main())
