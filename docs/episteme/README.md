# SOLARIS.AI × EPISTEME

The [prompt list](SOLARIS-EPISTEME-Prompts.md) and [offline checklist](SOLARIS-EPISTEME-Prompts.html) coordinate local and cloud work. Download the HTML guide to open it in a browser. The checklist is manual. Starting a task in your coding agent is what runs the commands.

## Start

Use a clean checkout of this repository with Git, Python 3.11+ and, for local integration, an authenticated GitHub CLI. The user controls releases. Never update `main` or create a release PR as part of this procedure.

```sh
git clone --branch develop https://github.com/fopearcano/solaris-ai.git
cd solaris-ai
python tools/episteme_sync.py prepare 01
```

For an existing checkout, fetch `origin/develop` and open it in a clean worktree before using the helper. Start 01 on the workstation and 02 in a separate Codex Cloud task. Run from the repository root. Start the next tasks only after the prerequisites in the guide pass.

| Round | Local branch | Cloud branch | Local integration PR into develop |
| --- | --- | --- | --- |
| 1 | 01 on `feature/runtime` | 02 on `feature/engine` | J1 on `integration/j1` |
| 2 | 03, then 04 → 05 on `feature/runtime` | 06 on `feature/inspector`, starting alongside 04 | J2 on `integration/j2` |
| 3 | 07 on `feature/laboratory` | 08 on `feature/archive` | J3 on `integration/j3` |
| 4 | 09 → 10 on `feature/feedback` | — | 11 on `integration/candidate` |

Step 12 independently audits the resulting `develop` commit without publishing anything.

## Synchronization

* `python tools/episteme_sync.py prepare STEP` checks the remote and working tree, fetches the relevant branches and switches to the assigned one. At a join it incorporates the actual feature commits. Review inputs before running project code. Stop on conflicts and preserve existing changes.
* Work on that branch only. Run the tests and commit the intended files. Inspect the complete diff before publishing. The repository is public.
* `python tools/episteme_sync.py publish STEP` verifies ancestry, rejects changes to the automation and pushes the exact commit to the assigned branch. At J1, J2, J3 and 11 it opens or reuses one pull request against `develop`. Each integration branch contains both its inputs and its local wiring. Feature pushes alone cannot move `develop`.
* GitHub Actions tests the proposed merge. A separate job without a checkout rechecks the source, target and revisions, then advances only `refs/heads/develop` without force. The candidate must already contain the current base. Repository-wide auto-merge is not required.
* Check the workflow and run `python tools/episteme_sync.py status STEP` to refresh remote references. Confirm the tested SHA is reachable from `origin/develop` before advancing to the next round. Confirm that a feature SHA actually changed before treating it as finished. Branches initially point to the same setup commit.
* If the base advances, an input changes or CI fails, inspect the failure, merge the relevant newer commits on the working branch, retest and publish a new commit. Do not force-push. If a cloud session lacks Git push access, use its connected GitHub tools to publish the same file set to the assigned branch, then verify the remote SHA. If neither route can publish, report the missing access.

The original master document supplies the product requirements. The branch guide supersedes its local-only handoff policy solely for the named development branches. All production and release decisions remain with the owner.
