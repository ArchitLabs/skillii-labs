# Claude API Version 2026-10-21: Upgrade to SDK 2.0

The lab from the SKILLii explainer *Claude API Version 2026-10-21: Upgrade to SDK 2.0*.

One small Python app is run three times against Claude Opus 5.5 with the Anthropic Python SDK:

- **`app_v1.py` on SDK 1.x**: written for SDK 1.x, which sends API version `2023-06-01`. It builds a message by
  calling `MessageParam`, sends one request, and prints the request's `anthropic-version` header and the name of the
  header that carried the API key (never the key).
- **`app_v1.py` on SDK 2.x**: the same file, unchanged, on the latest SDK 2.x. Each step prints its result or the
  real error it raises, and the run goes on to the next step: calling `MessageParam` fails, and the request the SDK
  sends carries a different API version and key header without a line of the app changing.
- **`app_v2.py` on SDK 2.x**: the upgraded app. The message is a plain dict (`MessageParam` stays as its type
  annotation), and the SDK sends `anthropic-version: 2026-10-21` with the key in `Authorization`.

`with_sdk.sh` makes a separate virtual environment in this folder for one SDK major (`.sdk1` or `.sdk2`), installs
that major's latest release from PyPI quietly, and runs the script with it. Delete the two folders when you are done.

Prices in `prices.py` are Claude Opus 5.5's, as of 1 December 2026:
[check the models overview](https://platform.claude.com/docs/en/models/overview) before relying on them. The changes
are described in Anthropic's [Migrating to API version 2026-10-21](https://platform.claude.com/docs/en/api/migration-2026-10-21)
and [API versions](https://platform.claude.com/docs/en/api/versioning).

| Run | What it shows | Cost to run |
|---|---|---|
| `sh with_sdk.sh 1 app_v1.py` | The old app working on SDK 1.x and API version 2023-06-01 | one short reply; the recorded run prints its cost |
| `sh with_sdk.sh 2 app_v1.py` | The same app on SDK 2.x: the `MessageParam` error and the new request headers | one short reply; the recorded run prints its cost |
| `sh with_sdk.sh 2 app_v2.py` | The upgraded app working on SDK 2.x and API version 2026-10-21 | one short reply; the recorded run prints its cost |

## Run it

```
export ANTHROPIC_API_KEY=...   # your own key
sh with_sdk.sh 1 app_v1.py
sh with_sdk.sh 2 app_v1.py
sh with_sdk.sh 2 app_v2.py
```

It needs Python 3.10 or later as `python`. The model decides how much to think, so your token counts and cost will
differ from run to run.

## Recorded run

<!-- skillii-kit:run old-sdk -->
Recorded run of `sh with_sdk.sh 1 app_v1.py` (1 Dec 2026):

```text
anthropic SDK 1.17.0
1 message: ok, role=user
2 request: reply 11
3 headers: anthropic-version 2023-06-01, key sent in x-api-key
total cost: $0.000180
```

One run cost $0.00018 at the prices in the code.
<!-- /skillii-kit:run old-sdk -->

<!-- skillii-kit:run new-sdk-old-code -->
Recorded run of `sh with_sdk.sh 2 app_v1.py` (1 Dec 2026):

```text
anthropic SDK 2.15.0
1 message: TypeError: Cannot instantiate typing.Union
2 request: reply 11
3 headers: anthropic-version 2026-10-21, key sent in authorization
total cost: $0.000180
```

One run cost $0.00018 at the prices in the code.
<!-- /skillii-kit:run new-sdk-old-code -->

<!-- skillii-kit:run new-sdk-fixed -->
Recorded run of `sh with_sdk.sh 2 app_v2.py` (1 Dec 2026):

```text
anthropic SDK 2.15.0
1 message: ok, role=user
2 request: reply 11
3 headers: anthropic-version 2026-10-21, key sent in authorization
total cost: $0.000180
```

One run cost $0.00018 at the prices in the code.
<!-- /skillii-kit:run new-sdk-fixed -->
