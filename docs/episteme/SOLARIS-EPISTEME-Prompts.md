# SOLARIS.AI × EPISTEME

**GitHub branch workflow · 25 December 2026**

Start **01 locally** and **02 in Codex Cloud** together. This edition preserves task numbers 01–12 and adds J1, J2 and J3 for local integration. The prompts include the Git commands for handoff. The model assignments are recommendations.

## Parallel schedule

| Round | On your computer | Codex Cloud | Local integration |
|---|---|---|---|
| 01 · Engine | 01 | 02 | J1 |
| 02 · Live observer | 03, then 04 → 05 | 06 alongside 04 → 05 | J2 |
| 03 · Laboratory | 07 | 08 | J3 |
| 04 · Acceptance | 09 → 10 → 11 → 12 | — | 12 is read-only |

Run 03 after J1. Start 04 and 06 together only once 03 passes. Local 05 can start when 04 passes, even if 06 is still running. Wait for 05 and 06 before J2. Both 07 and 08 need J2. Wait for J3 before the independent audit.

## Setup and synchronization

**Local setup**

Use a clean checkout of `fopearcano/solaris-ai` with full history, Git, Python 3.11+, Node.js and GitHub write access. For local integration authenticate GitHub CLI with `gh auth login` if needed. Start from `develop`. If you already have work in progress, keep it in its own worktree.

For a new local checkout, run the following once.

```sh
git clone --branch develop https://github.com/fopearcano/solaris-ai.git
cd solaris-ai
```

**Cloud setup**

Use a fresh Codex Cloud task on the displayed feature branch for 02, 06 and 08. Enable access to this repository and the pinned logic-pro dependency. The agent needs Git push access or connected GitHub tools that can update that branch. If neither is available, use the same prompt and branch in a separate authenticated local checkout.

**What runs automatically**

Run each prompt in the listed agent. The helper fetches the latest development base and switches branches. After testing, the agent commits and the helper pushes the assigned branch. At J1, J2, J3 and 11 it combines the inputs locally and opens or reuses a pull request into `develop`. GitHub Actions tests the proposed result and fast-forwards `develop` only after the checks pass.

**When to advance**

Check the published SHA and successful GitHub Actions run. At an integration step, confirm that the tested SHA reached `develop`. Seed branches all start together, so existence alone proves nothing. Keep manual progress marks current. If a check fails, use the repair prompt with the failure and rerun the affected checks.

**Release control**

Step 12 independently audits the candidate on `develop`. Only the owner decides whether and when to merge into `main`. These prompts never open a release PR or deploy.

**Resuming existing work**

Inspect prior commits and uncommitted changes before starting. Reuse verified work on the assigned branches and recheck affected behavior. Stop on divergence or conflicts. Never overwrite another task or force-push. If a model or effort is unavailable, choose an available equivalent and record the substitution.

[Development branches](https://github.com/fopearcano/solaris-ai/branches) · [Actions](https://github.com/fopearcano/solaris-ai/actions) · [Master specification](https://github.com/fopearcano/solaris-ai/blob/develop/SOLARIS_EPISTEME_CODEX_MASTER_PROMPT.md) · [Pinned logic-pro revision](https://github.com/fopearcano/logic-pro/commit/f8f961d70fe15f1276b28c17c6fa1911f8a84529)

Select the model and effort manually. Use Standard speed where available. In Claude Code, Extra High is `xhigh`. Never execute the entire master specification as a separate task.

## Assignments

| ID | Assignment | Environment | Tool | Model | Effort | Branch | Requires |
|---|---|---|---|---|---|---|---|
| 01 | Audit the local baseline | Local | Codex | GPT-6.3 Astra | High | `feature/runtime` | Start |
| 02 | Build the engine adapter | Cloud | Codex Cloud | GPT-6.2 Sol | Medium | `feature/engine` | Start |
| J1 | Integrate the adapter and modes | Local | Claude Code | Opus 5.6 | High | `integration/j1` | 01, 02 |
| 03 | Trace one live stimulus | Local | Claude Code | Opus 5.6 | High | `feature/runtime` | J1 |
| 04 | Reproduce past answers | Local | Claude Code | Opus 5.6 | Extra High | `feature/runtime` | 03 |
| 05 | Implement the live transport | Local | Claude Code | Opus 5.6 | High | `feature/runtime` | 04 |
| 06 | Build the inspector component | Cloud | Codex Cloud | GPT-6.3 Astra | High | `feature/inspector` | 03 |
| J2 | Connect and test the live UI | Local | Claude Code | Opus 5.6 | High | `integration/j2` | 05, 06 |
| 07 | Build the live comparison lab | Local | Claude Code | Opus 5.6 | Extra High | `feature/laboratory` | J2 |
| 08 | Build the archive simulator | Cloud | Codex Cloud | GPT-6.3 Astra | Extra High | `feature/archive` | J2 |
| J3 | Connect the archive to the lab | Local | Claude Code | Opus 5.6 | Extra High | `integration/j3` | 07, 08 |
| 09 | Audit observer isolation | Local | Codex | GPT-6.3 Astra | Extra High | `feature/feedback` | J3 |
| 10 | Enable opt-in feedback | Local | Claude Code | Opus 5.6 | Extra High | `feature/feedback` | 09 |
| 11 | Package and document | Local | Codex | GPT-6.2 Sol | Medium | `integration/candidate` | 10 |
| 12 | Verify the assembled build | Local | Codex | GPT-6.3 Astra | Extra High | `develop` | 11 |

## Prompts

Copy the complete block for the selected step. Each repair prompt follows its original task. Append the error and evidence before sending a repair prompt.

### 01 · Audit the local baseline

**Local · Codex · GPT-6.3 Astra · High**

Branch `feature/runtime` · Start locally alongside 02. Use a clean checkout of develop.

```text
SOLARIS.AI × EPISTEME • 01 • Audit the local baseline
Local | Codex | GPT-6.3 Astra | High | feature/runtime

Work only on 01 in fopearcano/solaris-ai. Follow the repository instructions. Read SOLARIS_EPISTEME_CODEX_MASTER_PROMPT.md at the repository root as the specification, especially sections 1–4, 9. This step replaces its instruction to execute the whole project. Do not start any other step. Keep logic-pro read-only at f8f961d70fe15f1276b28c17c6fa1911f8a84529. Keep main owner-controlled. Never push to main or develop, target main with a PR, merge a PR yourself, force-push, deploy, publish secrets or change automation. Preserve unrelated edits.

The owner authorizes scoped commits and a non-force push only to feature/runtime. Do not open a PR for this feature step. This instruction supersedes the specification’s default local-only handoff. The repository is public.

Start locally alongside 02. Use a clean checkout of develop. Use full Git history. If the current branch lacks the helper, fetch origin/develop and create a clean, separate worktree from it. Leave existing checkouts and unpublished work intact. From the repository root run python tools/episteme_sync.py prepare 01. Verify the working branch is feature/runtime and includes the current origin/develop. Inspect status and record the starting SHA.

Inspect the actual runtime and repository before proposing changes. Trace Conscience, Bus dispatch, Signal IDs and timestamps, AION, Cognition, Backpropagation, Inner MAP, Mysterium, the web routes and the existing EventSource. Check README, SETUP, ROADMAP, the module notes and the schematic generator. Inspect the pinned logic-pro public interfaces read-only.

Use an isolated Python 3.11+ environment. Run the existing tests, count discovered tests, smoke-test the CLI and start the original solaris-web on loopback in a disposable instance. Exercise Stimulate and React, record any pre-existing problems and save a browser baseline outside Git if available. Stop only your test instance.

Add a short docs/episteme/acceptance.md with the starting commit, observed baseline, code paths, observer isolation rules, and a table mapping the master requirements to reproducible checks. Mark future checks pending. Keep this useful for the next agent. Do not implement EPISTEME yet. If this branch already contains work from a previous run, inspect and verify it against the acceptance criteria. Record which steps can be resumed or skipped and capture the original behavior in an isolated checkout of the reference commit.

Work in parallel with 02. The only tracked file you may change is docs/episteme/acceptance.md. Record the base commit and which earlier failures already existed. Reserve pyproject.toml and the adapter for 02. Distinguish the existing synchronization tests from application coverage. Document reproducible smoke checks even if there are no application tests.

Acceptance check
A later session can recover the base commit and reproduce the original behavior. A run that discovers zero tests is identified explicitly.

Run all scope checks. On failure or an unmet requirement, give a reproducer and report FAIL or BLOCKED. Keep partial work safe and do not publish it.

Record step 01, its tested inputs, results, commands and remaining limitations in docs/episteme/acceptance.md. Inspect the diff and commit only the reviewed, in-scope files. Check the working tree is clean. Run python tools/episteme_sync.py publish 01. Confirm the new SHA on feature/runtime and a successful Solaris tests job for that commit. The integration job is skipped on feature pushes. Leave the branch available for the next step.

Report PASS only with the verified GitHub commit and successful checks. Include branch, starting and published SHAs, changed files, commands, results, CI link and any limitations. If CI is still running, report PENDING. Stop after this step.
```

<details>
<summary>Repair 01 · Local · Codex · GPT-6.3 Astra · High · feature/runtime</summary>

```text
Resume SOLARIS.AI × EPISTEME 01 on feature/runtime in fopearcano/solaris-ai. Read step 01 in docs/episteme/SOLARIS-EPISTEME-Prompts.md and retain its scope, contract, prerequisites and acceptance check. Inspect git status, the remote SHA and CI logs. Preserve uncommitted changes. If the original step already landed on develop, stop and identify the affected follow-up instead of replaying the old integration. Reproduce the failure, correct only its cause, add a regression check and rerun the original tests. Review the diff, commit only the fix and run python tools/episteme_sync.py publish 01 from the clean assigned branch. Follow the original publication and verification instructions. Keep main owner-controlled. Never push to main or develop, target main with a PR, merge a PR yourself, force-push, deploy, publish secrets or change automation. Preserve unrelated edits. Report the new SHA, evidence and any remaining blockers.

Failure and evidence
```

</details>

### 02 · Build the engine adapter

**Cloud · Codex Cloud · GPT-6.2 Sol · Medium**

Branch `feature/engine` · Start with 01 in a fresh cloud task on feature/engine.

```text
SOLARIS.AI × EPISTEME • 02 • Build the engine adapter
Cloud | Codex Cloud | GPT-6.2 Sol | Medium | feature/engine

Work only on 02 in fopearcano/solaris-ai. Follow the repository instructions. Read SOLARIS_EPISTEME_CODEX_MASTER_PROMPT.md at the repository root as the specification, especially sections 2–3, 9. This step replaces its instruction to execute the whole project. Do not start any other step. Keep logic-pro read-only at f8f961d70fe15f1276b28c17c6fa1911f8a84529. Keep main owner-controlled. Never push to main or develop, target main with a PR, merge a PR yourself, force-push, deploy, publish secrets or change automation. Preserve unrelated edits.

The owner authorizes scoped commits and a non-force push only to feature/engine. Do not open a PR for this feature step. This instruction supersedes the specification’s default local-only handoff. The repository is public.

Start with 01 in a fresh cloud task on feature/engine. Use a clean full-history checkout of fopearcano/solaris-ai. Select feature/engine as the task branch. From the repository root run python tools/episteme_sync.py prepare 02. Verify the working branch is feature/engine and includes the current origin/develop. Inspect status and record the starting SHA.

If the managed cloud checkout cannot use that Git remote, use authenticated GitHub tools for fopearcano/solaris-ai. Confirm the same prerequisites, compare feature/engine with develop and fast-forward feature/engine to the tested develop base only if it is behind with no unique work. Use an isolated checkout of that exact revision. Preserve prior work. If the branch diverged or you cannot verify and publish to the named branch, report BLOCKED. Never replace the remote or expose credentials.

Change only pyproject.toml (only the optional episteme extra), src/solaris/episteme_engine.py and tests/test_episteme_engine.py.

Add the episteme extra in pyproject.toml exactly as specified. Preserve all existing settings, console scripts and static assets. Implement a lazy adapter for the pinned logic-pro 0.1.0, import name logic_pro. No vendoring, baseline import on the live path, sibling checkout dependency or sys.path changes. Distinguish package absence from an incompatible or damaged installation. Expose a small documented API for engine health and access to the extended evaluator. Local J1 owns startup flags and runtime wiring.

Test separate, clean base and extended installs outside the checkout. Verify absent, incompatible and broken dependency behavior and the section 3 replay test using the real engine. If the optional Git install cannot run, use only a verified wheel built from the pinned revision and document the outstanding Git install check for J1. If neither source is available, mark BLOCKED. Do not introduce a fake engine.

Use unittest in tests/test_episteme_engine.py. Include a real replay regression that runs with the extra installed. Exercise base-only behavior in an isolated environment.

Acceptance check
Solaris boots without the extra. The pinned engine changes true to open, keeps A at the disputed instant and names notice as the reason for excluding B.

Use Python 3.11+. Keep tests discoverable via python -m unittest discover -s tests -v. Skip only genuinely engine-dependent cases in a base install missing logic-pro. Run those cases with the pinned extra installed. Run all scope checks. On failure or an unmet requirement, give a reproducer and report FAIL or BLOCKED. Keep partial work safe and do not publish it.

Inspect the diff and commit only the reviewed, in-scope files. Check the working tree is clean. Run python tools/episteme_sync.py publish 02. If using GitHub tools, publish the identical reviewed files as a commit with the verified branch tip as parent. Update only feature/engine without force and verify its remote tree matches the tested files. Confirm the new SHA on feature/engine and a successful Solaris tests job for that commit. The integration job is skipped on feature pushes. Leave the branch available for the next step.

Report PASS only with the verified GitHub commit and successful checks. Include branch, starting and published SHAs, changed files, commands, results, CI link and any limitations. If CI is still running, report PENDING. Stop after this step.
```

<details>
<summary>Repair 02 · Cloud · Codex Cloud · GPT-6.2 Sol · Medium · feature/engine</summary>

```text
Resume SOLARIS.AI × EPISTEME 02 on feature/engine in fopearcano/solaris-ai. Read step 02 in docs/episteme/SOLARIS-EPISTEME-Prompts.md and retain its scope, contract, prerequisites and acceptance check. Inspect git status, the remote SHA and CI logs. Preserve uncommitted changes. If the original step already landed on develop, stop and identify the affected follow-up instead of replaying the old integration. Reproduce the failure, correct only its cause, add a regression check and rerun the original tests. Review the diff, commit only the fix and run python tools/episteme_sync.py publish 02 from the clean assigned branch. Follow the original publication and verification instructions. Use its connected GitHub fallback if necessary. Keep main owner-controlled. Never push to main or develop, target main with a PR, merge a PR yourself, force-push, deploy, publish secrets or change automation. Preserve unrelated edits. Report the new SHA, evidence and any remaining blockers.

Failure and evidence
```

</details>

### J1 · Integrate the adapter and modes

**Local · Claude Code · Opus 5.6 · High**

Branch `integration/j1` · Once 01 and 02 pass on GitHub, combine runtime and engine locally.

```text
SOLARIS.AI × EPISTEME • J1 • Integrate the adapter and modes
Local | Claude Code | Opus 5.6 | High | integration/j1

Work only on J1 in fopearcano/solaris-ai. Follow the repository instructions. Read SOLARIS_EPISTEME_CODEX_MASTER_PROMPT.md at the repository root as the specification, especially sections 2–3, 9. This step replaces its instruction to execute the whole project. Do not start any other step. Keep logic-pro read-only at f8f961d70fe15f1276b28c17c6fa1911f8a84529. Keep main owner-controlled. Never push to main or develop, target main with a PR, merge a PR yourself, force-push, deploy, publish secrets or change automation. Preserve unrelated edits.

The owner authorizes scoped commits and a non-force push only to integration/j1 plus a same-repository PR from that branch into develop. Only GitHub Actions may advance develop. This instruction supersedes the specification’s default local-only handoff. The repository is public.

Once 01 and 02 pass on GitHub, combine runtime and engine locally. Use a clean full-history checkout of fopearcano/solaris-ai. Check the latest tested GitHub commits for feature/runtime and feature/engine. Review their diffs and confirm the scoped work is complete. The helper incorporates these commits locally. Stop on conflicts or a changed input. From the repository root run python tools/episteme_sync.py prepare J1. Verify the working branch is integration/j1 and includes the current origin/develop. Inspect status and record the starting SHA.

With the tested engine branch incorporated, implement mode resolution in configuration and web startup. Preserve both console scripts and packaging metadata. Support auto, off, observer and feedback. In auto, select observation with a working engine and explain installation when absent. Explicit requests must report a missing, broken or incompatible engine clearly. Keep unavailable modes visibly inactive until their implementations land. Real feedback stays disabled until 10.

Repeat the clean base and extra installation tests locally. Verify installed package provenance and run the master section 3 example. Carry any genuine installation limitation into the acceptance log. Inspect changes against the original baseline. Keep the base system runnable and leave observer behavior for 03.

Acceptance check
The adapter passes locally, the mode flags resolve correctly and the original CLI and web startup still work without the extra.

Use Python 3.11+. Keep tests discoverable via python -m unittest discover -s tests -v. Skip only genuinely engine-dependent cases in a base install missing logic-pro. Run those cases with the pinned extra installed. Run all scope checks. On failure or an unmet requirement, give a reproducer and report FAIL or BLOCKED. Keep partial work safe and do not publish it.

Record step J1, its tested inputs, results, commands and remaining limitations in docs/episteme/acceptance.md. Inspect the diff and commit only the reviewed, in-scope files. Check the working tree is clean. Run python tools/episteme_sync.py publish J1. The helper opens or reuses the integration/j1 → develop PR. Wait for Solaris tests and Fast-forward develop to succeed for this PR head. Run python tools/episteme_sync.py status J1 and verify the exact tested commit is now on origin/develop. Report the PR URL and resulting SHA. If CI fails or a ref moves, diagnose and retest on the assigned branch. Never bypass checks.

Report PASS only with the verified GitHub commit and successful checks. Include branch, starting and published SHAs, changed files, commands, results, CI link and any limitations. If CI is still running, report PENDING. Stop after this step.
```

<details>
<summary>Repair J1 · Local · Claude Code · Opus 5.6 · High · integration/j1</summary>

```text
Resume SOLARIS.AI × EPISTEME J1 on integration/j1 in fopearcano/solaris-ai. Read step J1 in docs/episteme/SOLARIS-EPISTEME-Prompts.md and retain its scope, contract, prerequisites and acceptance check. Inspect git status, the remote SHA and CI logs. Preserve uncommitted changes. If the original step already landed on develop, stop and identify the affected follow-up instead of replaying the old integration. Reproduce the failure, correct only its cause, add a regression check and rerun the original tests. Review the diff, commit only the fix and run python tools/episteme_sync.py publish J1 from the clean assigned branch. Follow the original publication and verification instructions. Keep main owner-controlled. Never push to main or develop, target main with a PR, merge a PR yourself, force-push, deploy, publish secrets or change automation. Preserve unrelated edits. Report the new SHA, evidence and any remaining blockers.

Failure and evidence
```

</details>

### 03 · Trace one live stimulus

**Local · Claude Code · Opus 5.6 · High**

Branch `feature/runtime` · Start when the tested J1 commit has reached develop.

```text
SOLARIS.AI × EPISTEME • 03 • Trace one live stimulus
Local | Claude Code | Opus 5.6 | High | feature/runtime

Work only on 03 in fopearcano/solaris-ai. Follow the repository instructions. Read SOLARIS_EPISTEME_CODEX_MASTER_PROMPT.md at the repository root as the specification, especially sections 4–6, 9. This step replaces its instruction to execute the whole project. Do not start any other step. Keep logic-pro read-only at f8f961d70fe15f1276b28c17c6fa1911f8a84529. Keep main owner-controlled. Never push to main or develop, target main with a PR, merge a PR yourself, force-push, deploy, publish secrets or change automation. Preserve unrelated edits.

The owner authorizes scoped commits and a non-force push only to feature/runtime. Do not open a PR for this feature step. This instruction supersedes the specification’s default local-only handoff. The repository is public.

Start when the tested J1 commit has reached develop. Use a clean full-history checkout of fopearcano/solaris-ai. Confirm the successful J1 PR from integration/j1 landed on develop. A seeded branch or an untested commit is insufficient. From the repository root run python tools/episteme_sync.py prepare 03. Verify the working branch is feature/runtime and includes the current origin/develop. Inspect status and record the starting SHA.

Implement the smallest working path through Solaris_Ai — Conscience. Add Episteme(Module) at src/solaris/modules/episteme.py with ID episteme. Connect construction, lifecycle, state, topology and a selectable node to the existing interface. Observe actual Stimulus and MeaningEvent objects. Correlate by IDs, even when a meaning arrives first. Preserve links such as stimulus_id and source_stimulus_id in the web serializer.

Enqueue immutable input for a bounded, per-session consumer. Keep diagnostics off the cognitive bus and global Signal ID sequence. Use the real adapter to answer two distinct questions about a live vision input. Surface the receipt and linked interpretation through the existing /events stream and a minimal inspector. Do not count the interpretation as a second witness. Treat AION absence as internal and preserve self.exists. Show visible failure or overflow instead of a confident result. Cancel and await the consumer on shutdown.

Run the live browser form, with tests for repeated inputs, reordered handlers, absence and observer-off behavior. Compare matched off and observer runs before adding advanced features. Leave advanced controls and laboratory work for later.

Keep the minimal inspector within the existing application files. The eventual standalone episteme-inspector.js, episteme-inspector.css and tests/episteme_inspector/ belong to cloud task 06. Verify auto and explicit observer startup now that observation exists.

Acceptance check
Submitting vision / light through Stimulate establishes receipt at that instant. The same input leaves “Was the room illuminated?” open. The interface shows the original signal ID, timestamp and linked meaning.

Use Python 3.11+. Keep tests discoverable via python -m unittest discover -s tests -v. Skip only genuinely engine-dependent cases in a base install missing logic-pro. Run those cases with the pinned extra installed. Run all scope checks. On failure or an unmet requirement, give a reproducer and report FAIL or BLOCKED. Keep partial work safe and do not publish it.

Record step 03, its tested inputs, results, commands and remaining limitations in docs/episteme/acceptance.md. Inspect the diff and commit only the reviewed, in-scope files. Check the working tree is clean. Run python tools/episteme_sync.py publish 03. Confirm the new SHA on feature/runtime and a successful Solaris tests job for that commit. The integration job is skipped on feature pushes. Leave the branch available for the next step.

Report PASS only with the verified GitHub commit and successful checks. Include branch, starting and published SHAs, changed files, commands, results, CI link and any limitations. If CI is still running, report PENDING. Stop after this step.
```

<details>
<summary>Repair 03 · Local · Claude Code · Opus 5.6 · High · feature/runtime</summary>

```text
Resume SOLARIS.AI × EPISTEME 03 on feature/runtime in fopearcano/solaris-ai. Read step 03 in docs/episteme/SOLARIS-EPISTEME-Prompts.md and retain its scope, contract, prerequisites and acceptance check. Inspect git status, the remote SHA and CI logs. Preserve uncommitted changes. If the original step already landed on develop, stop and identify the affected follow-up instead of replaying the old integration. Reproduce the failure, correct only its cause, add a regression check and rerun the original tests. Review the diff, commit only the fix and run python tools/episteme_sync.py publish 03 from the clean assigned branch. Follow the original publication and verification instructions. Keep main owner-controlled. Never push to main or develop, target main with a PR, merge a PR yourself, force-push, deploy, publish secrets or change automation. Preserve unrelated edits. Report the new SHA, evidence and any remaining blockers.

Failure and evidence
```

</details>

### 04 · Reproduce past answers

**Local · Claude Code · Opus 5.6 · Extra High**

Branch `feature/runtime` · After 03 passes, start 04 locally and 06 in the cloud together.

```text
SOLARIS.AI × EPISTEME • 04 • Reproduce past answers
Local | Claude Code | Opus 5.6 | Extra High | feature/runtime

Work only on 04 in fopearcano/solaris-ai. Follow the repository instructions. Read SOLARIS_EPISTEME_CODEX_MASTER_PROMPT.md at the repository root as the specification, especially sections 3–4, 9. This step replaces its instruction to execute the whole project. Do not start any other step. Keep logic-pro read-only at f8f961d70fe15f1276b28c17c6fa1911f8a84529. Keep main owner-controlled. Never push to main or develop, target main with a PR, merge a PR yourself, force-push, deploy, publish secrets or change automation. Preserve unrelated edits.

The owner authorizes scoped commits and a non-force push only to feature/runtime. Do not open a PR for this feature step. This instruction supersedes the specification’s default local-only handoff. The repository is public.

After 03 passes, start 04 locally and 06 in the cloud together. Use a clean full-history checkout of fopearcano/solaris-ai. Confirm the successful J1 PR from integration/j1 landed on develop. A seeded branch or an untested commit is insufficient. Verify step 03 passed on feature/runtime and inspect its acceptance record. From the repository root run python tools/episteme_sync.py prepare 04. Verify the working branch is feature/runtime and includes the current origin/develop. Inspect status and record the starting SHA.

Extend the observer with a per-session append-only log, an immutable review history and a deterministic input translator. Preserve source IDs, original timestamps and a monotonic session origin. Keep capture at, disclosure known and evaluation review distinct in integer milliseconds. Use a cursor to distinguish events at the same time. Deduplicate retransmissions, reject conflicting reuse, handle delayed observations and keep evidence distinct from interpretations. Support trusted structured observations, faults and replays.

Use snapshot, opinion and assess from the pin. Implement sampled at, ever and always with explicit policy, error budget and clock assumptions. Store verdicts, opinion components, support, opposition, excluded evidence and ordered reasons, verified constraints and compatible histories or reproducible detail references. Diff only identical questions under the same assumptions. Age a separate current opinion during silence without rewriting a past one. Keep operational failures distinct from open or inconsistent.

Bound all work and state. Serialize updates, reject stale results after reset, and make lost evidence or capacity exhaustion explicit. Test arbitrary order, chained relays, half-open faults, invalid lineage, collisions, clock assumptions, ambiguous IDs and same-millisecond reviews. Compare direct library calls with independent expected outcomes.

Cloud 06 is building only a standalone renderer. Do not depend on it or edit its files. The local runtime remains authoritative. Keep the full history and provenance accessible through bounded detail references for 05.

Acceptance check
A late correction changes the current answer to a past question. Replaying the saved earlier cursor still returns its original verdict and reasons, without any later evidence.

Use Python 3.11+. Keep tests discoverable via python -m unittest discover -s tests -v. Skip only genuinely engine-dependent cases in a base install missing logic-pro. Run those cases with the pinned extra installed. Run all scope checks. On failure or an unmet requirement, give a reproducer and report FAIL or BLOCKED. Keep partial work safe and do not publish it.

Record step 04, its tested inputs, results, commands and remaining limitations in docs/episteme/acceptance.md. Inspect the diff and commit only the reviewed, in-scope files. Check the working tree is clean. Run python tools/episteme_sync.py publish 04. Confirm the new SHA on feature/runtime and a successful Solaris tests job for that commit. The integration job is skipped on feature pushes. Leave the branch available for the next step.

Report PASS only with the verified GitHub commit and successful checks. Include branch, starting and published SHAs, changed files, commands, results, CI link and any limitations. If CI is still running, report PENDING. Stop after this step.
```

<details>
<summary>Repair 04 · Local · Claude Code · Opus 5.6 · Extra High · feature/runtime</summary>

```text
Resume SOLARIS.AI × EPISTEME 04 on feature/runtime in fopearcano/solaris-ai. Read step 04 in docs/episteme/SOLARIS-EPISTEME-Prompts.md and retain its scope, contract, prerequisites and acceptance check. Inspect git status, the remote SHA and CI logs. Preserve uncommitted changes. If the original step already landed on develop, stop and identify the affected follow-up instead of replaying the old integration. Reproduce the failure, correct only its cause, add a regression check and rerun the original tests. Review the diff, commit only the fix and run python tools/episteme_sync.py publish 04 from the clean assigned branch. Follow the original publication and verification instructions. Keep main owner-controlled. Never push to main or develop, target main with a PR, merge a PR yourself, force-push, deploy, publish secrets or change automation. Preserve unrelated edits. Report the new SHA, evidence and any remaining blockers.

Failure and evidence
```

</details>

### 05 · Implement the live transport

**Local · Claude Code · Opus 5.6 · High**

Branch `feature/runtime` · Begin once 04 passes. Cloud 06 can keep running.

```text
SOLARIS.AI × EPISTEME • 05 • Implement the live transport
Local | Claude Code | Opus 5.6 | High | feature/runtime

Work only on 05 in fopearcano/solaris-ai. Follow the repository instructions. Read SOLARIS_EPISTEME_CODEX_MASTER_PROMPT.md at the repository root as the specification, especially sections 4–5, 9. This step replaces its instruction to execute the whole project. Do not start any other step. Keep logic-pro read-only at f8f961d70fe15f1276b28c17c6fa1911f8a84529. Keep main owner-controlled. Never push to main or develop, target main with a PR, merge a PR yourself, force-push, deploy, publish secrets or change automation. Preserve unrelated edits.

The owner authorizes scoped commits and a non-force push only to feature/runtime. Do not open a PR for this feature step. This instruction supersedes the specification’s default local-only handoff. The repository is public.

Begin once 04 passes. Cloud 06 can keep running. Use a clean full-history checkout of fopearcano/solaris-ai. Confirm the successful J1 PR from integration/j1 landed on develop. A seeded branch or an untested commit is insufficient. Verify step 04 passed on feature/runtime and inspect its acceptance record. From the repository root run python tools/episteme_sync.py prepare 05. Verify the working branch is feature/runtime and includes the current origin/develop. Inspect status and record the starting SHA.

Extend the existing asyncio HTTP server and the single /events EventSource. Preserve legacy signal and snapshot messages, /topology, /stimulate, /react and /die. Add an episteme envelope with session, scope, sequence, revision, review time, kind, query and compact results or stable detail references. Send an authoritative snapshot on connect and reconnect. Stream finished reviews immediately.

Add documented routes for live state, claims, history, detail, queries and structured observations, faults and replay disclosures. Reserve separate lab scope for later. Validate bounded bodies before reading them, types, finite values, IDs, references, intervals and engine limits. Reject invalid writes atomically with clear JSON errors. Reject writes after death. Keep loopback as the default. No arbitrary file or code inputs.

Handle gaps, duplicates, stale sessions and reconnect in the client. Isolate slow clients, wake or close an overflowing stream, and remove abandoned queues. Test two actual HTTP/SSE clients, excessive payloads, a missed message, reconnect, worker failure, reset and shutdown. Distinguish a dropped visual update from lost source evidence.

Local 05 owns the server, routes, state store and existing EventSource. Implement and test a mapper from real server responses to the following stable interface. Use the existing minimal view until J2. Do not edit the new inspector files or wait for cloud 06.

Inspector interface v1
Expose window.SolarisEpisteme.mount(root, emit), returning {render(view), destroy()}. The host owns the EventSource and HTTP requests. The inspector renders a view and calls emit({type, payload}) for select, query, observe, fault, replay, detail, pin, compare, resume or highlight. Only the host validates and dispatches live commands. Browsing history is read-only. Define the precise field names for nested data in the inspector source and demonstrate them in its test fixtures. The local adapter handles any differences in the real server format.

Use a serializable view with session, scope, sequence, revision, reviewMs, mode, health, engineVersion, claims, selectedQuery, current, pinned, pendingCount, eventSeries, revisionSeries, provenance and timeline. Preserve original IDs as opaque identifiers. A review carries a cursor, query, verdict, opinion, exclusions, constraints, histories, change and detail reference. Support nulls, missing data and explicit errors. Never compute an engine verdict in JavaScript.

Acceptance check
A slow or reconnecting client recovers an authoritative state without duplicating reviews, altering cognition or delaying another client. The original controls still work.

Use Python 3.11+. Keep tests discoverable via python -m unittest discover -s tests -v. Skip only genuinely engine-dependent cases in a base install missing logic-pro. Run those cases with the pinned extra installed. Run all scope checks. On failure or an unmet requirement, give a reproducer and report FAIL or BLOCKED. Keep partial work safe and do not publish it.

Record step 05, its tested inputs, results, commands and remaining limitations in docs/episteme/acceptance.md. Inspect the diff and commit only the reviewed, in-scope files. Check the working tree is clean. Run python tools/episteme_sync.py publish 05. Confirm the new SHA on feature/runtime and a successful Solaris tests job for that commit. The integration job is skipped on feature pushes. Leave the branch available for the next step.

Report PASS only with the verified GitHub commit and successful checks. Include branch, starting and published SHAs, changed files, commands, results, CI link and any limitations. If CI is still running, report PENDING. Stop after this step.
```

<details>
<summary>Repair 05 · Local · Claude Code · Opus 5.6 · High · feature/runtime</summary>

```text
Resume SOLARIS.AI × EPISTEME 05 on feature/runtime in fopearcano/solaris-ai. Read step 05 in docs/episteme/SOLARIS-EPISTEME-Prompts.md and retain its scope, contract, prerequisites and acceptance check. Inspect git status, the remote SHA and CI logs. Preserve uncommitted changes. If the original step already landed on develop, stop and identify the affected follow-up instead of replaying the old integration. Reproduce the failure, correct only its cause, add a regression check and rerun the original tests. Review the diff, commit only the fix and run python tools/episteme_sync.py publish 05 from the clean assigned branch. Follow the original publication and verification instructions. Keep main owner-controlled. Never push to main or develop, target main with a PR, merge a PR yourself, force-push, deploy, publish secrets or change automation. Preserve unrelated edits. Report the new SHA, evidence and any remaining blockers.

Failure and evidence
```

</details>

### 06 · Build the inspector component

**Cloud · Codex Cloud · GPT-6.3 Astra · High**

Branch `feature/inspector` · Start with 04 after 03. Use the J1 version of develop and the interface below.

```text
SOLARIS.AI × EPISTEME • 06 • Build the inspector component
Cloud | Codex Cloud | GPT-6.3 Astra | High | feature/inspector

Work only on 06 in fopearcano/solaris-ai. Follow the repository instructions. Read SOLARIS_EPISTEME_CODEX_MASTER_PROMPT.md at the repository root as the specification, especially sections 5–6, 9. This step replaces its instruction to execute the whole project. Do not start any other step. Keep logic-pro read-only at f8f961d70fe15f1276b28c17c6fa1911f8a84529. Keep main owner-controlled. Never push to main or develop, target main with a PR, merge a PR yourself, force-push, deploy, publish secrets or change automation. Preserve unrelated edits.

The owner authorizes scoped commits and a non-force push only to feature/inspector. Do not open a PR for this feature step. This instruction supersedes the specification’s default local-only handoff. The repository is public.

Start alongside 04 after 03. Use the interface below. Use a clean full-history checkout of fopearcano/solaris-ai. Select feature/inspector as the task branch. Confirm the successful J1 PR from integration/j1 landed on develop. A seeded branch or an untested commit is insufficient. Verify the 03 PASS in docs/episteme/acceptance.md on the remote feature/runtime branch without merging that branch. From the repository root run python tools/episteme_sync.py prepare 06. Verify the working branch is feature/inspector and includes the current origin/develop. Inspect status and record the starting SHA.

If the managed cloud checkout cannot use that Git remote, use authenticated GitHub tools for fopearcano/solaris-ai. Confirm the same prerequisites, compare feature/inspector with develop and fast-forward feature/inspector to the tested develop base only if it is behind with no unique work. Use an isolated checkout of that exact revision. Preserve prior work. If the branch diverged or you cannot verify and publish to the named branch, report BLOCKED. Never replace the remote or expose credentials.

Change only src/solaris/web/static/episteme-inspector.js, src/solaris/web/static/episteme-inspector.css and test files under tests/episteme_inspector/.

Implement the inspector as a dependency-free vanilla JS, CSS and SVG component, matching the existing dark monospace Solaris interface. Keep styles scoped. Use a labelled synthetic fixture only in tests to develop against the interface below. The live transport is being built independently on feature/runtime. Do not invent runtime answers, alter existing static files, create a second EventSource or add routes. Local J2 owns application wiring and real browser acceptance.

Include searchable claims, observation and notice controls, source and verification details, clock and error assumptions, current and pinned reviews, pending updates and return to live. Separate categorical verdict from belief, disbelief and uncertainty. Provide accessible plots on a fixed 0–1 scale with missing samples, correction markers, and separate event and review time axes. Implement “Why did this change?”, a provenance graph, alternate histories, conflict details and an accessible timeline with cursor, previous/next, pin and compare.

Handle safe text rendering, focus, scrolling, reduced motion, narrow screens and long lists. Test mount, render, destroy, emitted callbacks, pinning and gaps with clearly labelled fixture data and no live requests. Run a real browser component test where available. Always run executable component checks, record any missing visual coverage for J2 and label this result component-only.

Inspector interface v1
Expose window.SolarisEpisteme.mount(root, emit), returning {render(view), destroy()}. The host owns the EventSource and HTTP requests. The inspector renders a view and calls emit({type, payload}) for select, query, observe, fault, replay, detail, pin, compare, resume or highlight. Only the host validates and dispatches live commands. Browsing history is read-only. Define the precise field names for nested data in the inspector source and demonstrate them in its test fixtures. The local adapter handles any differences in the real server format.

Use a serializable view with session, scope, sequence, revision, reviewMs, mode, health, engineVersion, claims, selectedQuery, current, pinned, pendingCount, eventSeries, revisionSeries, provenance and timeline. Preserve original IDs as opaque identifiers. A review carries a cursor, query, verdict, opinion, exclusions, constraints, histories, change and detail reference. Support nulls, missing data and explicit errors. Never compute an engine verdict in JavaScript.

Include a dependency-free test entry point at tests/episteme_inspector/run.mjs. Run node tests/episteme_inspector/run.mjs and node --check on the new script. Ensure failed assertions return a nonzero exit code.

Acceptance check
The new component renders recorded data and emits actions without owning the network or computing verdicts.

Run all scope checks. On failure or an unmet requirement, give a reproducer and report FAIL or BLOCKED. Keep partial work safe and do not publish it.

Inspect the diff and commit only the reviewed, in-scope files. Check the working tree is clean. Run python tools/episteme_sync.py publish 06. If using GitHub tools, publish the identical reviewed files as a commit with the verified branch tip as parent. Update only feature/inspector without force and verify its remote tree matches the tested files. Confirm the new SHA on feature/inspector and a successful Solaris tests job for that commit. The integration job is skipped on feature pushes. Leave the branch available for the next step.

Report PASS only with the verified GitHub commit and successful checks. Include branch, starting and published SHAs, changed files, commands, results, CI link and any limitations. If CI is still running, report PENDING. Stop after this step.
```

<details>
<summary>Repair 06 · Cloud · Codex Cloud · GPT-6.3 Astra · High · feature/inspector</summary>

```text
Resume SOLARIS.AI × EPISTEME 06 on feature/inspector in fopearcano/solaris-ai. Read step 06 in docs/episteme/SOLARIS-EPISTEME-Prompts.md and retain its scope, contract, prerequisites and acceptance check. Inspect git status, the remote SHA and CI logs. Preserve uncommitted changes. If the original step already landed on develop, stop and identify the affected follow-up instead of replaying the old integration. Reproduce the failure, correct only its cause, add a regression check and rerun the original tests. Review the diff, commit only the fix and run python tools/episteme_sync.py publish 06 from the clean assigned branch. Follow the original publication and verification instructions. Use its connected GitHub fallback if necessary. Keep main owner-controlled. Never push to main or develop, target main with a PR, merge a PR yourself, force-push, deploy, publish secrets or change automation. Preserve unrelated edits. Report the new SHA, evidence and any remaining blockers.

Failure and evidence
```

</details>

### J2 · Connect and test the live UI

**Local · Claude Code · Opus 5.6 · High**

Branch `integration/j2` · After 05 and 06 pass, connect runtime and inspector locally.

```text
SOLARIS.AI × EPISTEME • J2 • Connect and test the live UI
Local | Claude Code | Opus 5.6 | High | integration/j2

Work only on J2 in fopearcano/solaris-ai. Follow the repository instructions. Read SOLARIS_EPISTEME_CODEX_MASTER_PROMPT.md at the repository root as the specification, especially sections 4–6, 9. This step replaces its instruction to execute the whole project. Do not start any other step. Keep logic-pro read-only at f8f961d70fe15f1276b28c17c6fa1911f8a84529. Keep main owner-controlled. Never push to main or develop, target main with a PR, merge a PR yourself, force-push, deploy, publish secrets or change automation. Preserve unrelated edits.

The owner authorizes scoped commits and a non-force push only to integration/j2 plus a same-repository PR from that branch into develop. Only GitHub Actions may advance develop. This instruction supersedes the specification’s default local-only handoff. The repository is public.

After 05 and 06 pass, connect runtime and inspector locally. Use a clean full-history checkout of fopearcano/solaris-ai. Confirm the successful J1 PR from integration/j1 landed on develop. A seeded branch or an untested commit is insufficient. Check the latest tested GitHub commits for feature/runtime and feature/inspector. Review their diffs and confirm the scoped work is complete. The helper incorporates these commits locally. Stop on conflicts or a changed input. From the repository root run python tools/episteme_sync.py prepare J2. Verify the working branch is integration/j2 and includes the current origin/develop. Inspect status and record the starting SHA.

Connect the component from feature/inspector to the local 05 transport. Resolve field differences in the host adapter. Keep a single EventSource. Register new assets in the HTTP router and verify package inclusion. Replace the minimal view from 03. Remove any synthetic fixture path from production. Validate real observations and notices on the server.

Complete the cyan EPISTEME graph node, legend, state card, keyboard activation, scope and health, observation versus feedback links, selective pulses, and two-way trace highlighting. Keep AION, graph controls and amber sensory channel intact. Do not imply causal edges without evidence.

Test the running application in a browser at desktop and phone widths. Exercise Stimulate, live structured evidence, a real replay disclosure, the two plot modes, proof links, pinned updates, keyboard navigation, zoom, pan, reconnect and untrusted text. Verify the observer keeps running, metrics and IDs are real and a historical view emits no write. Check shutdown. Confirm no regressions in the base app.

Inspector interface v1
Expose window.SolarisEpisteme.mount(root, emit), returning {render(view), destroy()}. The host owns the EventSource and HTTP requests. The inspector renders a view and calls emit({type, payload}) for select, query, observe, fault, replay, detail, pin, compare, resume or highlight. Only the host validates and dispatches live commands. Browsing history is read-only. Define the precise field names for nested data in the inspector source and demonstrate them in its test fixtures. The local adapter handles any differences in the real server format.

Use a serializable view with session, scope, sequence, revision, reviewMs, mode, health, engineVersion, claims, selectedQuery, current, pinned, pendingCount, eventSeries, revisionSeries, provenance and timeline. Preserve original IDs as opaque identifiers. A review carries a cursor, query, verdict, opinion, exclusions, constraints, histories, change and detail reference. Support nulls, missing data and explicit errors. Never compute an engine verdict in JavaScript.

Acceptance check
A user can trace a withdrawal to its source, inspect the earlier answer, receive new evidence while pinned and return to the current answer without changing the running observer.

Use Python 3.11+. Keep tests discoverable via python -m unittest discover -s tests -v. Skip only genuinely engine-dependent cases in a base install missing logic-pro. Run those cases with the pinned extra installed. Run all scope checks. On failure or an unmet requirement, give a reproducer and report FAIL or BLOCKED. Keep partial work safe and do not publish it.

Record step J2, its tested inputs, results, commands and remaining limitations in docs/episteme/acceptance.md. Inspect the diff and commit only the reviewed, in-scope files. Check the working tree is clean. Run python tools/episteme_sync.py publish J2. The helper opens or reuses the integration/j2 → develop PR. Wait for Solaris tests and Fast-forward develop to succeed for this PR head. Run python tools/episteme_sync.py status J2 and verify the exact tested commit is now on origin/develop. Report the PR URL and resulting SHA. If CI fails or a ref moves, diagnose and retest on the assigned branch. Never bypass checks.

Report PASS only with the verified GitHub commit and successful checks. Include branch, starting and published SHAs, changed files, commands, results, CI link and any limitations. If CI is still running, report PENDING. Stop after this step.
```

<details>
<summary>Repair J2 · Local · Claude Code · Opus 5.6 · High · integration/j2</summary>

```text
Resume SOLARIS.AI × EPISTEME J2 on integration/j2 in fopearcano/solaris-ai. Read step J2 in docs/episteme/SOLARIS-EPISTEME-Prompts.md and retain its scope, contract, prerequisites and acceptance check. Inspect git status, the remote SHA and CI logs. Preserve uncommitted changes. If the original step already landed on develop, stop and identify the affected follow-up instead of replaying the old integration. Reproduce the failure, correct only its cause, add a regression check and rerun the original tests. Review the diff, commit only the fix and run python tools/episteme_sync.py publish J2 from the clean assigned branch. Follow the original publication and verification instructions. Keep main owner-controlled. Never push to main or develop, target main with a PR, merge a PR yourself, force-push, deploy, publish secrets or change automation. Preserve unrelated edits. Report the new SHA, evidence and any remaining blockers.

Failure and evidence
```

</details>

### 07 · Build the live comparison lab

**Local · Claude Code · Opus 5.6 · Extra High**

Branch `feature/laboratory` · After J2 reaches develop, start 07 locally and 08 in the cloud together.

```text
SOLARIS.AI × EPISTEME • 07 • Build the live comparison lab
Local | Claude Code | Opus 5.6 | Extra High | feature/laboratory

Work only on 07 in fopearcano/solaris-ai. Follow the repository instructions. Read SOLARIS_EPISTEME_CODEX_MASTER_PROMPT.md at the repository root as the specification, especially sections 6–7, 9. This step replaces its instruction to execute the whole project. Do not start any other step. Keep logic-pro read-only at f8f961d70fe15f1276b28c17c6fa1911f8a84529. Keep main owner-controlled. Never push to main or develop, target main with a PR, merge a PR yourself, force-push, deploy, publish secrets or change automation. Preserve unrelated edits.

The owner authorizes scoped commits and a non-force push only to feature/laboratory. Do not open a PR for this feature step. This instruction supersedes the specification’s default local-only handoff. The repository is public.

After J2 reaches develop, start 07 locally and 08 in the cloud together. Use a clean full-history checkout of fopearcano/solaris-ai. Confirm the successful J2 PR from integration/j2 landed on develop. A seeded branch or an untested commit is insufficient. From the repository root run python tools/episteme_sync.py prepare 07. Verify the working branch is feature/laboratory and includes the current origin/develop. Inspect status and record the starting SHA.

Add Laboratory to the same web app. Use a separate deterministic clock, ID, log, state and streaming scope. Implement run, pause, step, restart, speed, historical review, custom observations, delayed disclosure, fault intervals and replay controls. No synthetic evidence or lab action may enter live cognition. Do not reveal future evidence or answers in JSON or the UI.

Load logic_pro.trials.TRIALS and the public comparison helpers lazily. Preserve all five packaged trials and all 25 steps. Show Reconstructed baseline and Extended SJ-STL on identical evidence, policy, question, clock offsets, error budget and review time. List ignored notices. Produce results through Python and allow genuine agreement. Assert direct engine parity and independent outcomes for replay, witnesses, visibility versus identity, rooms and bell. Add focused conflicting-evidence and shared-clock experiments from the specification and pinned tests. Cloud 08 owns the archive calculation only. Reserve src/solaris/episteme_archive.py and tests/test_episteme_archive.py for that task. Keep the lab usable without them. J3 will connect the archive controls.

Verify that playback speed and restart do not change results. Test step ordering when several questions share a millisecond, disclosure boundaries, stale responses, safety of rendered text and switch-back to live. Inspect the running UI.

Keep the host and lab clock ready for the following standalone function. Do not create a stub evaluator or make the lab import the absent module.

Archive interface v1
Expose a pure simulate(request) function in src/solaris/episteme_archive.py. Accept a validated JSON-compatible mapping with scenario, keep, loss and query. Specify allowed scenario names from the pinned demo, default query gap, optional loss and the distinction between omitted keep and an empty collection. Return a JSON-compatible mapping containing the declared model, recovery, cheapest proof, selected set, check result, witnesses, read cost, storage cost and limitations. Use explicit input or capacity errors. No live session, mutable global state, HTTP, UI, file deletion or independent reasoning engine.

Acceptance check
The 1,000 ms phone verdict changes from true to open at disclosure and is reversible by scrubbing. The bell can have rung even though no sound reached the input. All packaged steps and both focused experiments pass.

Use Python 3.11+. Keep tests discoverable via python -m unittest discover -s tests -v. Skip only genuinely engine-dependent cases in a base install missing logic-pro. Run those cases with the pinned extra installed. Run all scope checks. On failure or an unmet requirement, give a reproducer and report FAIL or BLOCKED. Keep partial work safe and do not publish it.

Record step 07, its tested inputs, results, commands and remaining limitations in docs/episteme/acceptance.md. Inspect the diff and commit only the reviewed, in-scope files. Check the working tree is clean. Run python tools/episteme_sync.py publish 07. Confirm the new SHA on feature/laboratory and a successful Solaris tests job for that commit. The integration job is skipped on feature pushes. Leave the branch available for the next step.

Report PASS only with the verified GitHub commit and successful checks. Include branch, starting and published SHAs, changed files, commands, results, CI link and any limitations. If CI is still running, report PENDING. Stop after this step.
```

<details>
<summary>Repair 07 · Local · Claude Code · Opus 5.6 · Extra High · feature/laboratory</summary>

```text
Resume SOLARIS.AI × EPISTEME 07 on feature/laboratory in fopearcano/solaris-ai. Read step 07 in docs/episteme/SOLARIS-EPISTEME-Prompts.md and retain its scope, contract, prerequisites and acceptance check. Inspect git status, the remote SHA and CI logs. Preserve uncommitted changes. If the original step already landed on develop, stop and identify the affected follow-up instead of replaying the old integration. Reproduce the failure, correct only its cause, add a regression check and rerun the original tests. Review the diff, commit only the fix and run python tools/episteme_sync.py publish 07 from the clean assigned branch. Follow the original publication and verification instructions. Keep main owner-controlled. Never push to main or develop, target main with a PR, merge a PR yourself, force-push, deploy, publish secrets or change automation. Preserve unrelated edits. Report the new SHA, evidence and any remaining blockers.

Failure and evidence
```

</details>

### 08 · Build the archive simulator

**Cloud · Codex Cloud · GPT-6.3 Astra · Extra High**

Branch `feature/archive` · After J2 reaches develop, start alongside 07 in a fresh cloud task.

```text
SOLARIS.AI × EPISTEME • 08 • Build the archive simulator
Cloud | Codex Cloud | GPT-6.3 Astra | Extra High | feature/archive

Work only on 08 in fopearcano/solaris-ai. Follow the repository instructions. Read SOLARIS_EPISTEME_CODEX_MASTER_PROMPT.md at the repository root as the specification, especially sections 7, 9. This step replaces its instruction to execute the whole project. Do not start any other step. Keep logic-pro read-only at f8f961d70fe15f1276b28c17c6fa1911f8a84529. Keep main owner-controlled. Never push to main or develop, target main with a PR, merge a PR yourself, force-push, deploy, publish secrets or change automation. Preserve unrelated edits.

The owner authorizes scoped commits and a non-force push only to feature/archive. Do not open a PR for this feature step. This instruction supersedes the specification’s default local-only handoff. The repository is public.

After J2 reaches develop, start alongside 07 in a fresh cloud task. Use a clean full-history checkout of fopearcano/solaris-ai. Select feature/archive as the task branch. Confirm the successful J2 PR from integration/j2 landed on develop. A seeded branch or an untested commit is insufficient. From the repository root run python tools/episteme_sync.py prepare 08. Verify the working branch is feature/archive and includes the current origin/develop. Inspect status and record the starting SHA.

If the managed cloud checkout cannot use that Git remote, use authenticated GitHub tools for fopearcano/solaris-ai. Confirm the same prerequisites, compare feature/archive with develop and fast-forward feature/archive to the tested develop base only if it is behind with no unique work. Use an isolated checkout of that exact revision. Preserve prior work. If the branch diverged or you cannot verify and publish to the named branch, report BLOCKED. Never replace the remote or expose credentials.

Change only src/solaris/episteme_archive.py and tests/test_episteme_archive.py.

Build the isolated finite archive service against the tested J2 base and the pinned logic-pro source. Install the exact engine in a disposable environment. Verify its revision or use a verified pinned wheel. Use lazy imports. Inspect logic_pro.trials.archive_demo(). Rebuild only fixture inputs in Solaris. Use the actual Archive, History, Record, recovery, cheapest, select and check APIs.

Test independent outcomes alongside the pinned calls. Include the reference retention set, local loss with and without the backup, D discredited across copies, E lost after D fails, the blocked-image case and the single-outage bound. Distinguish empty proof, impossible proof, an unknown model and a capacity error. Bound work before exact searches and return witnesses where supported. Test invalid keys, repeatability, no state leakage and unchanged inputs. Local J3 owns server, UI, responsiveness and clean-install checks.

Archive interface v1
Expose a pure simulate(request) function in src/solaris/episteme_archive.py. Accept a validated JSON-compatible mapping with scenario, keep, loss and query. Specify allowed scenario names from the pinned demo, default query gap, optional loss and the distinction between omitted keep and an empty collection. Return a JSON-compatible mapping containing the declared model, recovery, cheapest proof, selected set, check result, witnesses, read cost, storage cost and limitations. Use explicit input or capacity errors. No live session, mutable global state, HTTP, UI, file deletion or independent reasoning engine.

Acceptance check
The example retains D, D.backup and E. D.extra is dispensable. Removing the backup raises the cheapest read after local loss from 1 to 8 units. Losing E after D is discredited leaves the question unresolvable. The pure function never mutates its inputs.

Use Python 3.11+. Keep tests discoverable via python -m unittest discover -s tests -v. Skip only genuinely engine-dependent cases in a base install missing logic-pro. Run those cases with the pinned extra installed. Run all scope checks. On failure or an unmet requirement, give a reproducer and report FAIL or BLOCKED. Keep partial work safe and do not publish it.

Inspect the diff and commit only the reviewed, in-scope files. Check the working tree is clean. Run python tools/episteme_sync.py publish 08. If using GitHub tools, publish the identical reviewed files as a commit with the verified branch tip as parent. Update only feature/archive without force and verify its remote tree matches the tested files. Confirm the new SHA on feature/archive and a successful Solaris tests job for that commit. The integration job is skipped on feature pushes. Leave the branch available for the next step.

Report PASS only with the verified GitHub commit and successful checks. Include branch, starting and published SHAs, changed files, commands, results, CI link and any limitations. If CI is still running, report PENDING. Stop after this step.
```

<details>
<summary>Repair 08 · Cloud · Codex Cloud · GPT-6.3 Astra · Extra High · feature/archive</summary>

```text
Resume SOLARIS.AI × EPISTEME 08 on feature/archive in fopearcano/solaris-ai. Read step 08 in docs/episteme/SOLARIS-EPISTEME-Prompts.md and retain its scope, contract, prerequisites and acceptance check. Inspect git status, the remote SHA and CI logs. Preserve uncommitted changes. If the original step already landed on develop, stop and identify the affected follow-up instead of replaying the old integration. Reproduce the failure, correct only its cause, add a regression check and rerun the original tests. Review the diff, commit only the fix and run python tools/episteme_sync.py publish 08 from the clean assigned branch. Follow the original publication and verification instructions. Use its connected GitHub fallback if necessary. Keep main owner-controlled. Never push to main or develop, target main with a PR, merge a PR yourself, force-push, deploy, publish secrets or change automation. Preserve unrelated edits. Report the new SHA, evidence and any remaining blockers.

Failure and evidence
```

</details>

### J3 · Connect the archive to the lab

**Local · Claude Code · Opus 5.6 · Extra High**

Branch `integration/j3` · After 07 and 08 pass, connect the archive and lab locally.

```text
SOLARIS.AI × EPISTEME • J3 • Connect the archive to the lab
Local | Claude Code | Opus 5.6 | Extra High | integration/j3

Work only on J3 in fopearcano/solaris-ai. Follow the repository instructions. Read SOLARIS_EPISTEME_CODEX_MASTER_PROMPT.md at the repository root as the specification, especially sections 4–7, 9. This step replaces its instruction to execute the whole project. Do not start any other step. Keep logic-pro read-only at f8f961d70fe15f1276b28c17c6fa1911f8a84529. Keep main owner-controlled. Never push to main or develop, target main with a PR, merge a PR yourself, force-push, deploy, publish secrets or change automation. Preserve unrelated edits.

The owner authorizes scoped commits and a non-force push only to integration/j3 plus a same-repository PR from that branch into develop. Only GitHub Actions may advance develop. This instruction supersedes the specification’s default local-only handoff. The repository is public.

After 07 and 08 pass, connect the archive and lab locally. Use a clean full-history checkout of fopearcano/solaris-ai. Confirm the successful J2 PR from integration/j2 landed on develop. A seeded branch or an untested commit is insufficient. Check the latest tested GitHub commits for feature/laboratory and feature/archive. Review their diffs and confirm the scoped work is complete. The helper incorporates these commits locally. Stop on conflicts or a changed input. From the repository root run python tools/episteme_sync.py prepare J3. Verify the working branch is integration/j3 and includes the current origin/develop. Inspect status and record the starting SHA.

Connect the simulator from feature/archive to the independent laboratory in 07. Use a bounded worker off the heartbeat, reject stale results and handle reset, failure, overflow and death explicitly. Validate HTTP inputs. Add archive controls and results to the existing inspector. Use the actual service and keep all simulations separate from live evidence.

Show the declared model, settled, guaranteed, conditional, unresolvable and inconsistent states. Distinguish unknown cases, witness pairs, decisive groups, storage versus verification cost, read assumptions and the single-outage bound. Show how a lost disk differs from a discredited source. Exercise the blocked-image case in the UI.

Recheck all 25 packaged steps, both additional experiments, archive scenarios and direct library agreement. Test concurrent clients, reset with work pending and shutdown. Measure AION responsiveness during a real archive search. Run the combined app in a browser. Keep feedback off until the next audit passes.

Archive interface v1
Expose a pure simulate(request) function in src/solaris/episteme_archive.py. Accept a validated JSON-compatible mapping with scenario, keep, loss and query. Specify allowed scenario names from the pinned demo, default query gap, optional loss and the distinction between omitted keep and an empty collection. Return a JSON-compatible mapping containing the declared model, recovery, cheapest proof, selected set, check result, witnesses, read cost, storage cost and limitations. Use explicit input or capacity errors. No live session, mutable global state, HTTP, UI, file deletion or independent reasoning engine.

Acceptance check
The example retains D, D.backup and E. D.extra is dispensable. Removing the backup raises the cheapest read after local loss from 1 to 8 units. Losing E after D is discredited leaves the question unresolvable. Live evidence is unchanged.

Use Python 3.11+. Keep tests discoverable via python -m unittest discover -s tests -v. Skip only genuinely engine-dependent cases in a base install missing logic-pro. Run those cases with the pinned extra installed. Run all scope checks. On failure or an unmet requirement, give a reproducer and report FAIL or BLOCKED. Keep partial work safe and do not publish it.

Record step J3, its tested inputs, results, commands and remaining limitations in docs/episteme/acceptance.md. Inspect the diff and commit only the reviewed, in-scope files. Check the working tree is clean. Run python tools/episteme_sync.py publish J3. The helper opens or reuses the integration/j3 → develop PR. Wait for Solaris tests and Fast-forward develop to succeed for this PR head. Run python tools/episteme_sync.py status J3 and verify the exact tested commit is now on origin/develop. Report the PR URL and resulting SHA. If CI fails or a ref moves, diagnose and retest on the assigned branch. Never bypass checks.

Report PASS only with the verified GitHub commit and successful checks. Include branch, starting and published SHAs, changed files, commands, results, CI link and any limitations. If CI is still running, report PENDING. Stop after this step.
```

<details>
<summary>Repair J3 · Local · Claude Code · Opus 5.6 · Extra High · integration/j3</summary>

```text
Resume SOLARIS.AI × EPISTEME J3 on integration/j3 in fopearcano/solaris-ai. Read step J3 in docs/episteme/SOLARIS-EPISTEME-Prompts.md and retain its scope, contract, prerequisites and acceptance check. Inspect git status, the remote SHA and CI logs. Preserve uncommitted changes. If the original step already landed on develop, stop and identify the affected follow-up instead of replaying the old integration. Reproduce the failure, correct only its cause, add a regression check and rerun the original tests. Review the diff, commit only the fix and run python tools/episteme_sync.py publish J3 from the clean assigned branch. Follow the original publication and verification instructions. Keep main owner-controlled. Never push to main or develop, target main with a PR, merge a PR yourself, force-push, deploy, publish secrets or change automation. Preserve unrelated edits. Report the new SHA, evidence and any remaining blockers.

Failure and evidence
```

</details>

### 09 · Audit observer isolation

**Local · Codex · GPT-6.3 Astra · Extra High**

Branch `feature/feedback` · When J3 reaches develop, audit the combined code in a fresh local Codex session.

```text
SOLARIS.AI × EPISTEME • 09 • Audit observer isolation
Local | Codex | GPT-6.3 Astra | Extra High | feature/feedback

Work only on 09 in fopearcano/solaris-ai. Follow the repository instructions. Read SOLARIS_EPISTEME_CODEX_MASTER_PROMPT.md at the repository root as the specification, especially sections 4–5, 7–9. This step replaces its instruction to execute the whole project. Do not start any other step. Keep logic-pro read-only at f8f961d70fe15f1276b28c17c6fa1911f8a84529. Keep main owner-controlled. Never push to main or develop, target main with a PR, merge a PR yourself, force-push, deploy, publish secrets or change automation. Preserve unrelated edits.

The owner authorizes scoped commits and a non-force push only to feature/feedback. Do not open a PR for this feature step. This instruction supersedes the specification’s default local-only handoff. The repository is public.

When J3 reaches develop, audit the combined code in a fresh local Codex session. Use a clean full-history checkout of fopearcano/solaris-ai. Confirm the successful J3 PR from integration/j3 landed on develop. A seeded branch or an untested commit is insufficient. From the repository root run python tools/episteme_sync.py prepare 09. Verify the working branch is feature/feedback and includes the current origin/develop. Inspect status and record the starting SHA.

Independently audit the implementation against the master and the base identified in docs/episteme/acceptance.md. Inspect actual code and run it. Do not rely on earlier agents’ summaries. Add missing deterministic regression tests. Do not implement feedback or change production behavior in this audit.

Run matched off and observer sessions with controlled clocks, inputs and seeds, including active lab playback, a genuine external stimulus, an AION timeout, an action and a negative reaction. Compare ordered cognitive traces and ID allocation, the last 12 entries read by Backpropagation, /react targeting, Habit weights, thresholds, Inner MAP facts, actions and AION behavior. Exclude only documented observer diagnostics. Exercise queue saturation, stale work after reset, disconnect, missing evidence and cancellation. Check lab disclosure boundaries and a real archive search under load.

Record the tested implementation commit, reproducible commands, measured results and unresolved findings in the acceptance document. For a defect, give the smallest reproducer and file locations. Mark this step FAIL or BLOCKED until every isolation check passes. After a repair rerun this step.

Use a fresh review session. Check each integration record and inspect the combined branch, including the three cloud contributions. Compare actual production content with the tested revision. Record the implementation commit before any audit-only test or documentation commits. A change to production behavior invalidates this approval until the affected checks are rerun.

Acceptance check
Only a documented PASS from matched sessions with a running lab permits step 10. A failed, skipped or unexecuted comparison cannot authorize cognitive feedback.

Use Python 3.11+. Keep tests discoverable via python -m unittest discover -s tests -v. Skip only genuinely engine-dependent cases in a base install missing logic-pro. Run those cases with the pinned extra installed. Run all scope checks. On failure or an unmet requirement, give a reproducer and report FAIL or BLOCKED. Keep partial work safe and do not publish it.

Record step 09, its tested inputs, results, commands and remaining limitations in docs/episteme/acceptance.md. Limit changes to that record and regression tests. Inspect the diff and commit only the reviewed, in-scope files. Check the working tree is clean. Run python tools/episteme_sync.py publish 09. Confirm the new SHA on feature/feedback and a successful Solaris tests job for that commit. The integration job is skipped on feature pushes. Leave the branch available for the next step.

Report PASS only with the verified GitHub commit and successful checks. Include branch, starting and published SHAs, changed files, commands, results, CI link and any limitations. If CI is still running, report PENDING. Stop after this step.
```

<details>
<summary>Repair 09 · Local · Codex · GPT-6.3 Astra · Extra High · feature/feedback</summary>

```text
Reproduce the failed SOLARIS.AI × EPISTEME 09 check on feature/feedback in fopearcano/solaris-ai. Keep this review read-only. Report the tested SHA, command, expected and actual behavior, the owning step and the smallest correction. Identify the appropriate development branch for the fix and the checks to repeat once it lands. Do not commit or update any remote ref during this review. Keep main untouched.

Failure and evidence
```

</details>

### 10 · Enable opt-in feedback

**Local · Claude Code · Opus 5.6 · Extra High**

Branch `feature/feedback` · Start only after 09 records a PASS for this exact implementation.

```text
SOLARIS.AI × EPISTEME • 10 • Enable opt-in feedback
Local | Claude Code | Opus 5.6 | Extra High | feature/feedback

Work only on 10 in fopearcano/solaris-ai. Follow the repository instructions. Read SOLARIS_EPISTEME_CODEX_MASTER_PROMPT.md at the repository root as the specification, especially sections 4, 6, 8–9. This step replaces its instruction to execute the whole project. Do not start any other step. Keep logic-pro read-only at f8f961d70fe15f1276b28c17c6fa1911f8a84529. Keep main owner-controlled. Never push to main or develop, target main with a PR, merge a PR yourself, force-push, deploy, publish secrets or change automation. Preserve unrelated edits.

The owner authorizes scoped commits and a non-force push only to feature/feedback. Do not open a PR for this feature step. This instruction supersedes the specification’s default local-only handoff. The repository is public.

Start only after 09 records a PASS for this exact implementation. Use a clean full-history checkout of fopearcano/solaris-ai. Confirm the successful J3 PR from integration/j3 landed on develop. A seeded branch or an untested commit is insufficient. Verify step 09 passed on feature/feedback and inspect its acceptance record. From the repository root run python tools/episteme_sync.py prepare 10. Verify the working branch is feature/feedback and includes the current origin/develop. Inspect status and record the starting SHA.

Confirm the recorded step 09 PASS belongs to this implementation and rerun the isolation tests. If the evidence is missing or fails, stop before enabling feedback and report the exact failure.

Add explicit opt-in feedback to config and web startup. Default to observation when installed. Allow only valid, current live revisions to publish a compact namespaced, revision-linked advisory to Inner MAP. Prefer a separate typed advisory channel. Preserve the existing trace window and unrelated facts. Deduplicate repeated publication and prevent self-observation.

Implement one bounded, configurable Mysterium contribution for a settled claim reopened by a source correction. Clear only that contribution on resolution, invalidation, disablement, reset or death. Preserve unrelated pressure and decay. Display the initiating revision, actual contribution and only proven downstream effects. Do not change unrelated learning, thresholds or historical records.

Test observer parity again, plus repeated notices, correction loops, invalid or stale states, historical browsing, lab playback, disabling and shutdown. Demonstrate the transition from live structured evidence on a disposable instance. Never feed back lab results.

Ensure auto still selects observer mode. Only explicit opt-in can enable feedback. Re-run the off/observer comparisons after implementation. If they differ, disable the new path for the test instance and return FAIL with a reproducer.

Acceptance check
A live correction creates one bounded contribution only with feedback enabled. Resolution or disabling removes that contribution. Ordinary pressure remains, and lab or historical activity produces no writes.

Use Python 3.11+. Keep tests discoverable via python -m unittest discover -s tests -v. Skip only genuinely engine-dependent cases in a base install missing logic-pro. Run those cases with the pinned extra installed. Run all scope checks. On failure or an unmet requirement, give a reproducer and report FAIL or BLOCKED. Keep partial work safe and do not publish it.

Record step 10, its tested inputs, results, commands and remaining limitations in docs/episteme/acceptance.md. Inspect the diff and commit only the reviewed, in-scope files. Check the working tree is clean. Run python tools/episteme_sync.py publish 10. Confirm the new SHA on feature/feedback and a successful Solaris tests job for that commit. The integration job is skipped on feature pushes. Leave the branch available for the next step.

Report PASS only with the verified GitHub commit and successful checks. Include branch, starting and published SHAs, changed files, commands, results, CI link and any limitations. If CI is still running, report PENDING. Stop after this step.
```

<details>
<summary>Repair 10 · Local · Claude Code · Opus 5.6 · Extra High · feature/feedback</summary>

```text
Resume SOLARIS.AI × EPISTEME 10 on feature/feedback in fopearcano/solaris-ai. Read step 10 in docs/episteme/SOLARIS-EPISTEME-Prompts.md and retain its scope, contract, prerequisites and acceptance check. Inspect git status, the remote SHA and CI logs. Preserve uncommitted changes. If the original step already landed on develop, stop and identify the affected follow-up instead of replaying the old integration. Reproduce the failure, correct only its cause, add a regression check and rerun the original tests. Review the diff, commit only the fix and run python tools/episteme_sync.py publish 10 from the clean assigned branch. Follow the original publication and verification instructions. Keep main owner-controlled. Never push to main or develop, target main with a PR, merge a PR yourself, force-push, deploy, publish secrets or change automation. Preserve unrelated edits. Report the new SHA, evidence and any remaining blockers.

Failure and evidence
```

</details>

### 11 · Package and document

**Local · Codex · GPT-6.2 Sol · Medium**

Branch `integration/candidate` · After 10, assemble the candidate locally and publish its PR to develop.

```text
SOLARIS.AI × EPISTEME • 11 • Package and document
Local | Codex | GPT-6.2 Sol | Medium | integration/candidate

Work only on 11 in fopearcano/solaris-ai. Follow the repository instructions. Read SOLARIS_EPISTEME_CODEX_MASTER_PROMPT.md at the repository root as the specification, especially sections 2, 5–6, 9–10. This step replaces its instruction to execute the whole project. Do not start any other step. Keep logic-pro read-only at f8f961d70fe15f1276b28c17c6fa1911f8a84529. Keep main owner-controlled. Never push to main or develop, target main with a PR, merge a PR yourself, force-push, deploy, publish secrets or change automation. Preserve unrelated edits.

The owner authorizes scoped commits and a non-force push only to integration/candidate plus a same-repository PR from that branch into develop. Only GitHub Actions may advance develop. This instruction supersedes the specification’s default local-only handoff. The repository is public.

After 10, assemble the candidate locally and publish its PR to develop. Use a clean full-history checkout of fopearcano/solaris-ai. Confirm the successful J3 PR from integration/j3 landed on develop. A seeded branch or an untested commit is insufficient. Check the latest tested GitHub commits for feature/feedback. Review their diffs and confirm the scoped work is complete. The helper incorporates these commits locally. Stop on conflicts or a changed input. From the repository root run python tools/episteme_sync.py prepare 11. Verify the working branch is integration/candidate and includes the current origin/develop. Inspect status and record the starting SHA.

Build the Solaris distribution from this checkout. Install it outside the repository in two clean Python 3.11+ environments, one base and one with the pinned episteme extra. Check both console entry points, default and explicit modes, missing and broken dependency handling, version and provenance, and actual HTTP delivery of every frontend asset. Run the relevant base and integration tests. If Git transport fails, follow the verified-wheel fallback and clearly mark the untested path.

Update README.md, SETUP.md and a focused EPISTEME guide. Document the commands you actually verified, the one-way dependency, signal mapping, capture/known/review/cursor semantics, sampled verdicts, stream recovery, isolation, archive assumptions, reversible feedback, tests and a short replay walkthrough. Use the real wiring to update the architecture documentation and relevant diagram source. Regenerate tracked diagrams only through their generator. Distinguish the reconstructed baseline and illustrative policy from validated findings.

Fix packaging or documentation defects within this scope. Check the generated diff and keep local environments, credentials, screenshots and caches out of commits.

Run this on the assembled local branch including the tested J1, J2 and J3 integrations. Check that the isolated component and archive tests are discoverable or explicitly documented. Preserve the audit record. Exclude session logs and private test data from the distribution.

Acceptance check
A fresh installation can launch the existing app without the extra and the observer with the extra. A reader can reproduce the replay from the documented commands without relying on a sibling checkout.

Use Python 3.11+. Keep tests discoverable via python -m unittest discover -s tests -v. Skip only genuinely engine-dependent cases in a base install missing logic-pro. Run those cases with the pinned extra installed. Run all scope checks. On failure or an unmet requirement, give a reproducer and report FAIL or BLOCKED. Keep partial work safe and do not publish it.

Record step 11, its tested inputs, results, commands and remaining limitations in docs/episteme/acceptance.md. Inspect the diff and commit only the reviewed, in-scope files. Check the working tree is clean. Run python tools/episteme_sync.py publish 11. The helper opens or reuses the integration/candidate → develop PR. Wait for Solaris tests and Fast-forward develop to succeed for this PR head. Run python tools/episteme_sync.py status 11 and verify the exact tested commit is now on origin/develop. Report the PR URL and resulting SHA. If CI fails or a ref moves, diagnose and retest on the assigned branch. Never bypass checks.

Report PASS only with the verified GitHub commit and successful checks. Include branch, starting and published SHAs, changed files, commands, results, CI link and any limitations. If CI is still running, report PENDING. Stop after this step.
```

<details>
<summary>Repair 11 · Local · Codex · GPT-6.2 Sol · Medium · integration/candidate</summary>

```text
Resume SOLARIS.AI × EPISTEME 11 on integration/candidate in fopearcano/solaris-ai. Read step 11 in docs/episteme/SOLARIS-EPISTEME-Prompts.md and retain its scope, contract, prerequisites and acceptance check. Inspect git status, the remote SHA and CI logs. Preserve uncommitted changes. If the original step already landed on develop, stop and identify the affected follow-up instead of replaying the old integration. Reproduce the failure, correct only its cause, add a regression check and rerun the original tests. Review the diff, commit only the fix and run python tools/episteme_sync.py publish 11 from the clean assigned branch. Follow the original publication and verification instructions. Keep main owner-controlled. Never push to main or develop, target main with a PR, merge a PR yourself, force-push, deploy, publish secrets or change automation. Preserve unrelated edits. Report the new SHA, evidence and any remaining blockers.

Failure and evidence
```

</details>

### 12 · Verify the assembled build

**Local · Codex · GPT-6.3 Astra · Extra High**

Branch `develop` · Once 11 reaches develop, audit that exact commit in a fresh local Codex session.

```text
SOLARIS.AI × EPISTEME • 12 • Verify the assembled build
Local | Codex | GPT-6.3 Astra | Extra High | develop

Work only on 12 in fopearcano/solaris-ai. Follow the repository instructions. Read SOLARIS_EPISTEME_CODEX_MASTER_PROMPT.md at the repository root as the specification, especially sections 1–10 and Final demonstration. This step replaces its instruction to execute the whole project. Do not start any other step. Keep logic-pro read-only at f8f961d70fe15f1276b28c17c6fa1911f8a84529. Keep main owner-controlled. Never push to main or develop, target main with a PR, merge a PR yourself, force-push, deploy, publish secrets or change automation. Preserve unrelated edits.

This is a read-only review. Do not edit tracked files, commit or open a PR. Use temporary directories for builds and evidence.

Once 11 reaches develop, audit that exact commit in a fresh local Codex session. Use a clean full-history checkout of fopearcano/solaris-ai. Confirm the successful 11 PR from integration/candidate landed on develop. A seeded branch or an untested commit is insufficient. After preparation require HEAD to equal the tested integration/candidate SHA on origin/develop. If it changed, report the discrepancy before testing. From the repository root run python tools/episteme_sync.py prepare 12. Verify the working branch is develop and includes the current origin/develop. Inspect status and record the starting SHA.

Conduct the final independent acceptance run from the actual branch. Compare the full diff with the recorded base. Verify the pinned dependency, clean installs and entry points, run the full project suite and the direct engine comparisons, then repeat observer parity and opt-in feedback tests. Run git diff --check against the base and review status, changed paths and dependency boundaries. Do not reset or modify the user's running system.

Start a disposable installed Solaris instance on loopback. Use a real browser at desktop and narrow phone widths. Exercise Stimulate with light, React, topology and zoom/pan, keyboard navigation, the phone replay before and after the notice, the disputed frame, historical pinning, return to live, bell, archive, feedback off/on using live evidence, reconnect and Die. Inspect focus, clipping, stale state, console errors and responsiveness. Save before/after replay and phone screenshots outside tracked files. Shut down only instances you started.

If a check fails, provide a concrete reproducer, expected versus actual behavior and the relevant file or step. If browser execution is blocked, try available tooling and provide the reproducible test command and missing checks. Do not certify an unverified build. After a fix rerun this audit on the new HEAD.

Use a fresh review session, with no product modifications. Confirm J1, J2 and J3 are represented in this checkout and no cloud fixture is used as live evidence. Confirm ordinary startup leaves feedback off. Distinguish completed tests from skipped ones. Record results only in your response.

Acceptance check
A user can watch true become open, identify the withdrawn vote, see both possible histories, recover the original answer and inspect a settling record while Solaris keeps running. All required checks have evidence.

Report PASS, FAIL or BLOCKED. Include branch, base and final HEAD, integrated commits, exact dependency revision, test commands and results, browser evidence, omissions, unresolved risks, decisions affecting interpretation, install and launch commands, URL, feedback state and the shortest working replay walkthrough. Keep the report in your reply. No product edits, commits, pushes, merges or deployments. Stop here.
```

<details>
<summary>Repair 12 · Local · Codex · GPT-6.3 Astra · Extra High · develop</summary>

```text
Reproduce the failed SOLARIS.AI × EPISTEME 12 check on develop in fopearcano/solaris-ai. Keep this review read-only. Report the tested SHA, command, expected and actual behavior, the owning step and the smallest correction. Identify the appropriate development branch for the fix and the checks to repeat once it lands. Do not commit or update any remote ref during this review. Keep main untouched.

Failure and evidence
```

</details>
