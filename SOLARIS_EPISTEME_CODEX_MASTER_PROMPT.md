# Codex master prompt • Solaris.ai × EPISTEME

Implement this feature end to end in **fopearcano/solaris-ai**. Work autonomously through inspection, implementation, automated tests, live browser verification, documentation and local commits. Give me a brief plan, then execute it in this session. A design document alone is insufficient.

## 1. What we are building

Integrate the extended **Subjective Justification Signal Temporal Logic (SJ-STL)** from **fopearcano/logic-pro** into Solaris as a native peer module called **EPISTEME**. Let me follow a claim from the signal that prompted it to its original interpretation, a later correction, the revised verdict, what evidence remains and what Solaris can still establish. Show the whole process in real time in the existing Solaris web interface.

The central experiment asks whether an observer can revise its interpretation of the world while preserving an accurate account of what reached its own inputs. The second asks which records it can afford to forget without losing the ability to correct itself.

Keep these questions visible throughout the design.

1. What did Solaris receive, and when?
2. What did it believe then, and on what evidence?
3. What changed, which reasons failed, and which survived?
4. Which alternative histories remain compatible with the evidence?
5. What could still settle the question? What would be lost by forgetting a record?

EPISTEME is one peer in the modular network. Preserve AION/IMPULSE, the Subtraction Principle, the opposition expressed by Logos and the existing roles of Memory/Senses, Cognition, Mysterium, Synthesis, Ego and Inner MAP. Give every displayed inference a traceable computational basis.

## 2. Scope and repository boundaries

- **Write only in** https://github.com/fopearcano/solaris-ai. The inspected main revision was `0afb2f8cd0cff8a11d6813328aeddbc21b2af8ac`. Inspect the current checkout and applicable instructions. Adapt to newer code, preserve local changes and report relevant drift. Use a feature branch such as `feat/episteme` or the assigned isolated worktree. Never reset my work. Make coherent, tested local commits. Leave publishing, merging and deployment to me unless separately authorized.
- **Read-only dependency** https://github.com/fopearcano/logic-pro. Use distribution `logic-pro`, import `logic_pro`, version 0.1.0 at commit `f8f961d70fe15f1276b28c17c6fa1911f8a84529`. Pin that revision in a Solaris optional extra, for example as below. Keep all adapter code, configuration, integration tests and UI in Solaris. Never edit, vendor, fork, duplicate, or write a reverse dependency into logic-pro. Do not rely on an arbitrary package of the same name, a floating branch, a sibling directory or sys.path hacks.
- The standalone baseline is a **reconstruction** from demonstrations. Its original Gemini implementation and equations were unavailable. Use the extended engine for Solaris. Use the reconstructed baseline only for an explicitly labelled lab comparison. Load comparison and trial helpers lazily since those modules also import the baseline. The shared opinion policy is illustrative. Avoid claims of measured superiority, consciousness or validated accuracy.

Preserve the other settings in Solaris's pyproject.toml when adding the extra.

```toml
[project.optional-dependencies]
episteme = [
  "logic-pro @ git+https://github.com/fopearcano/logic-pro.git@f8f961d70fe15f1276b28c17c6fa1911f8a84529",
]
```

Keep a base install working without logic-pro. Use lazy imports. Default to an observing module when the extra is installed. Provide explicit off, observer and feedback modes in both configuration and web startup. Without the extra, auto mode should boot ordinary Solaris and show installation guidance. An explicit request for a missing or incompatible engine should fail clearly. Distinguish an unavailable package from a broken installation. Test a clean install from outside the source tree. If Git transport is unavailable, use a verified wheel built from the pinned revision in a temporary environment and disclose the untested installation path. Never silently substitute a local imitation.

## 3. Inspect the actual interfaces first

Read Solaris's README, SETUP, ROADMAP, concepts, whitepaper and module notes as relevant. Trace the implementation from `src/solaris/conscience.py` through `runtime/bus.py`, `runtime/signals.py`, lifecycle, `core/aion_impulse.py`, `modules/base.py` and the affected peer modules. Inspect `web/__main__.py`, `web/server.py`, `web/topology.py` and `web/static/{index.html,app.js,app.css}`. Run existing tests and smoke-test the original app. Capture its visual baseline if possible.

Inspect the pinned logic-pro README, `docs/model.md`, the event and opinion models, `extended/{revision,temporal,archive}.py`, `compare.py`, `trials.py` and tests. Verify the following against the installed package before coding.

```python
from logic_pro import Observation, Fault, Replay, Policy
from logic_pro.extended import Query, snapshot, assess
from logic_pro.extended.archive import Archive, Record, History

events = (
    Observation("A", "cam-1", "phone", 0, "present", 0, verified=True),
    Observation("B", "cam-2", "phone", 1000, "present", 1000, verified=True),
    Replay("notice", "B", "A", 3000),
)
question = Query("phone", (1000,))
before = snapshot(events, review=2000)
after = snapshot(events, review=3000)
assert assess(before, question).verdict == "true"
assert assess(after, question).verdict == "open"
assert after.opinion("phone", at=1000).support == ("A",)
assert after.excluded[0].reasons == ("notice",)
```

Use these real APIs for computation. Keep an adapter boundary so a new engine version can be tested independently. Do not recreate the logic in JavaScript or infer engine results from scenario names.

## 4. Build the runtime integration

Implement an `Episteme(Module)` peer at `src/solaris/modules/episteme.py` with stable ID `episteme`. Factor translation, review storage, experiments and streaming into small Solaris-owned modules as appropriate. Wire it into Conscience construction, startup, observation, shutdown, topology and documentation. No circular imports or process-global session state.

### First working demonstration

Start with one vertical slice. Through the existing Stimulate form, submit a vision payload such as “light”. Watch the original signal travel into Solaris. In EPISTEME, inspect the receipt, its linked meaning and timestamp, then ask what the input establishes. Seeing the word “light” verifies that the channel delivered that payload. It leaves the claim “the room was illuminated” open without a separate verified observation. Make this distinction visible before adding more advanced controls. Complete the remaining work once this path runs.

### Live inputs

- Subscribe to the relevant typed bus signals. Start with `Stimulus` and `MeaningEvent`. Correlate actual identifiers such as `stimulus_id` and `source_stimulus_id`. Retain actions and reactions as context when their links are known. An interpretation of a stimulus cannot count as a second independent observation.
- Make the live path useful without the lab. For an ordinary external stimulus, record the fact that a specified input channel delivered a signal. Link it to the originating bus ID. Give the user a way to ask about reception at that instant. An opaque payload, a novelty score, a repeated message or high intensity does not verify a claim about the outside world.
- Also provide a documented structured observation path for trusted producers, with an explicit claim, source, kind, capture time, strength, verification flag and optional clock group. Support fault and replay notices. Make this accessible through validated web controls. Keep the existing free-text Stimulate form compatible. Avoid publishing corrections as ordinary sensory stimuli.
- Treat AION's absence as an internal timeout. Preserve the existing `self.exists` interpretation. An internal timeout alone establishes neither environmental silence nor the absence of a particular object. Distinguish experienced absence, explicit negative evidence, missing records and unresolved history. Do not claim that a record was forgotten unless its loss was recorded.
- Use nonnegative integer milliseconds relative to a stable session origin. Preserve each signal's original ID and timestamp. Distinguish nominal capture time `at`, arrival or disclosure time `known`, and query `review`. Use a separate deterministic clock for lab runs. Handle collisions explicitly. Reuse an ID for retransmission, reject conflicting reuse, and never manufacture a second observation by nudging a timestamp.

### Review and explanation

- Maintain an ordered, replayable, append-only event log per session and a versioned review history per query. Store immutable review records with their evidence boundary, assumptions, policy, run and revision, timestamp and causal IDs. Reproduce earlier reviews without later notices leaking into them. Account for distinct steps at the same millisecond using an event cursor as well as a time.
- Use `snapshot(events, review)`, `view.opinion(claim, at=...)` and `assess(view, query, max_errors=..., clock_offsets=...)`. Support `at`, `ever` and `always` at explicitly listed sample times. Show which instant the opinion describes, normally the final sample. Keep uncertainty, error budgets and clock assumptions separate. A sampled result never proves continuous presence between samples.
- Maintain separate fields for belief, disbelief and uncertainty, their supporting and opposing IDs, categorical verdict, verified constraints, exclusions with original IDs and ordered reasons, and compatible projected histories. Verdicts are `true`, `false`, `open` and `inconsistent`. A high belief can coexist with an open verdict. A model with no compatible history is inconsistent. A missing engine, invalid input or failed calculation is an operational error.
- Keep a selected claim under review. On new evidence or a correction, recompute affected questions through the library, including earlier instants. Use full replay for correctness where needed. Age a separate current-time opinion on a modest clock tick even during silence. Historical opinions stay anchored to their selected sample. Avoid adding no-op revisions indefinitely.
- Diff successive reviews of the **same question**. Show old and new verdicts, changed opinion, withdrawn and surviving reasons, disclosure IDs, exact source and fault interval and a short deterministic explanation. Resolve provenance from the log. Separate constraints considered from minimal proofs and actual causal links from mere sequence in time.

### Isolation and lifecycle

In observer mode the integration must leave ordinary cognition unchanged. The current Bus invokes handlers concurrently, catches exceptions and dispatches by exact signal type. Backpropagation reads the last 12 entries of `bus.trace`. The web React endpoint searches the trace for an Action. Even harmless-looking extra bus messages can change attribution.

- Receive real inputs through the bus. Send observer diagnostics, laboratory commands and visualization events via a separate bounded channel into the web broadcaster. Keep them out of the cognitive trace and its global signal ID sequence. Ignore self-generated feedback. Do not publish observer-mode MapUpdates or inject synthetic lab events into live Solaris.
- Keep handlers short. Enqueue immutable input and serialize updates per session. Handle out-of-order arrival, duplicates, cancellation and reset. Do expensive finite searches outside the heartbeat, with bounded work and stale-result rejection. Surface worker failures. A queue overflow or truncated log must visibly invalidate affected guarantees. Never drop evidence silently and keep a confident answer.
- Bound history, state, queues and payloads. Keep summaries compact and fetch large details on demand. A full history limit may pause intake with a visible status until an explicit new session. Do not silently evict required evidence. Cancel and await owned work on stop. No stale tasks or lab results may appear after reset or death.

## 5. Real-time transport

Extend the existing localhost, Python asyncio, HTTP and Server-Sent Events implementation. Reuse the current `/events` connection, JSON envelope and initial snapshot. Preserve `signal` and `snapshot` messages, `/topology`, `/stimulate`, `/react`, `/die`, the CLI and the web runner.

- Add an additive `episteme` envelope understood by the existing EventSource handler. Include stream/session ID, live or lab scope, increasing sequence, revision, review time, kind, selected query and compact real results or a stable detail reference. Serialize original correlation IDs instead of losing them at the HTTP boundary.
- Provide an authoritative snapshot on connection and reconnect. Detect missing, duplicate, stale and cross-session messages. Recover via a fresh snapshot and revision cursor. A slow client must not stall others. Close or wake an overflowed stream so the client reconnects. Remove abandoned queues and tasks.
- Add small documented endpoints for state and history, detail inspection, structured input, lab commands and archive simulation. Prefer existing HTTP conventions. Bound request bodies before reading them, validate types, finite values, IDs, event references, intervals and library limits. Reject invalid requests atomically with useful JSON errors and appropriate HTTP status. Reject writes after death. Keep the server local by default. No arbitrary file paths, executable inputs or new external services.
- Preserve the existing periodic snapshot for lightweight vitals. A completed review should stream immediately. Coalesce only redundant visual updates. Expose a visible disconnected, stale, unavailable, busy or failed state when appropriate. Keep live evidence and synthetic fixtures clearly separate even with multiple clients.

## 6. Visual design and interaction

Build this into **Solaris_Ai — Conscience**. Keep the existing dark monospace aesthetic, role-specific SVG shapes, amber sensory channel, graph controls, header vitals, state cards, trace, Stimulate, React and Die. Preserve usability on a small laptop and a phone. Use the existing vanilla JavaScript, CSS and SVG approach. Do not introduce a separate dashboard application, a second backend, an iframe of the offline report or an external chart service.

The first useful interaction should be selecting the EPISTEME node and watching the reasons for a claim change. Give EPISTEME a distinctive, restrained cyan accent and an accessible label. Keep the main graph visible when space allows. On narrow screens, use a full-width inspector with a clear return to the graph.

### A. Network and live status

- Add EPISTEME to the hand-maintained topology, module state and legend. Ensure graph bounds fit, labels remain legible and zoom, pan and reset still work. Distinguish inactive, observing, reviewing, revised and error states. Show the real mode, engine version, selected scope and stream health.
- Render real input subscriptions and actual feedback routes. Use a separate visual convention for observational links. The current pulse index uses origin and signal type. Filter pulses so an edge lights only when that input was actually handled. Do not imply that every neighboring module participates or that diagnostics are cognitive signals.
- Make the EPISTEME state card and graph node keyboard-selectable. Selecting a related event in the live trace should open its evidence or revision when available. Selecting evidence should highlight relevant nodes and the originating signal.

### B. Claim inspector

- Provide searchable claim selection, a concise current answer and the most recent reason it changed. Make the question and its time explicit. Expose error budget, clock offsets and whether the reading was verified. Show the current review alongside a selected historical review.
- Plot belief, disbelief and uncertainty as labelled values and a time series with a legend, fixed 0–1 scale, precise hover or focus values and visible correction markers. Use text and symbols as well as color. Show the categorical verdict separately. Mark gaps instead of connecting missing samples.
- Let users switch between the opinion evolving over event time and the revision history of a fixed past question over review time. Clearly label axes. Never plot reviews of different claims as if they were one continuous belief.
- Make a visible **Why did this change?** section. Show removed support, surviving support, independence assumptions and the relevant notice. Include representative opposite timelines for open results and conflicting constraints for inconsistencies. Limit rendering of long lists and expose counts and details.

### C. Justification graph and timeline

- Draw a separate, inspectable provenance graph from actual records. Distinguish sources, original observations, relays, corrections, claims and verdicts. Label relationships including support, opposition, copy and withdrawal. Let me follow a copy back to its original evidence and see exactly why it stopped counting.
- Show a synchronized timeline with capture, arrival, correction and review markers. Add a draggable or keyboard-accessible review cursor, previous/next revision, pin-before, compare-with-now and return-to-live. Scrubbing live history changes only what I am viewing. It must leave the running observer untouched. Show incoming update counts while pinned.
- Use concise explanations in plain English. For the replay experiment, explain that B repeats A's earlier frame and therefore leaves the disputed instant open. Derive the names and times from the evidence.
- Keep focus, scroll, selection and zoom stable during refresh. Respect reduced motion, avoid flashing, provide text alternatives, and render user-provided strings through safe text nodes. The current state panel builds HTML dynamically. Ensure untrusted claim names, payloads and reasons cannot become markup. Register any new static assets in the HTTP router and verify they ship in the installed package.

## 7. Experimental laboratory

Create a clearly labelled **Laboratory** within the same interface, with an independent log, deterministic virtual clock, session ID and state. Add scenario selection, run, pause, single-step, restart, speed and review controls. Support custom evidence, explicit fault intervals, replay disclosures and delayed observations. Reject impossible input with an actionable message. Pause stops the lab clock only. Reset affects the lab only. Replay must reproduce results regardless of playback speed.

Run the real Python engine for each step. Reuse `logic_pro.trials.TRIALS` and the public comparison API where practical. Show both models on exactly the same evidence, review time, question, clock assumptions, policy and error budget. Label the panels **Reconstructed baseline** and **Extended SJ-STL**. Expose ignored notices in the baseline. Both use a common categorical evaluator, so agreement is a valid result. Avoid showing future evidence, future answers or sealed ground truth before its scheduled disclosure.

Implement these acceptance scenarios. Preserve all five packaged comparison trials and all 25 steps at the pinned revision. Add the other checks as focused experiments.

| Experiment | What I must see |
| --- | --- |
| Phone replay | At 0 ms A sees a phone. At 1,000 ms B appears to see it. At 2,000 ms C sees it. At 3,000 ms B is disclosed as a replay of A. Both initially establish presence at 1,000 ms. Extended changes true to open, removes B's vote and retains A and C at their actual times. The baseline lists the ignored notice. Scrubbing back restores the original judgment. |
| Two witnesses | With at most one wrong original, each instant alone is open. Presence at least once is true. Disclosing a replay reopens that conclusion. Show the compatible timelines. |
| Visibility and identity | Hold provisional belief through a brief occlusion. Looking away cannot create stronger support. Sustained clear emptiness increases disbelief. A later sighting can establish presence while identity remains open. |
| Three rooms | X survives because it predates the fault. Independent evidence keeps Y established. The forwarded report for Z loses support. A fresh visit settles the current question while the historical gap stays open. |
| Bell and silence | At 1,000 ms the input log establishes that no sound reached the input. Whether the bell rang is open. At 3,000 ms an independent recording of the earlier instant establishes that it rang. Keep both statements visible together. The original observation remains valid. |
| Conflicting evidence | Independent verified reports disagree at the same instant. With zero allowed errors show inconsistent. With one allowed error show open. Preserve both reports. |
| Shared clock | Use the pinned shared-clock test. A single offset applies to every reading on that clock within a history. Compare the result against two independent clocks. |
| Archive and forgetting | Let me distinguish a lost disk from a discredited camera, inspect what is still recoverable and compare a proposed retention set with the full archive. |

### Archive and forgetting

Use the real `logic_pro.extended.archive.Archive` API with explicit finite `History` and `Record` inputs. Use `logic_pro.trials.archive_demo()` as a reference. If that helper only exposes a result dictionary, build the small **fixture data** in Solaris and call the library for the reasoning. Keep the declared model visible in the lab.

- Show `recovery`, `cheapest`, `select` and `check`. Name the states settled, guaranteed, conditional, unresolvable and inconsistent. Provide witness pairs and decisive groups where available. Unknown scenarios and missing models are outside the guarantee. Never label an unmodelled live claim unresolvable by default.
- In the supplied example, retain D, D.backup and E. D.extra is dispensable. Removing the backup still permits a verdict after local loss but raises the cheapest read cost from 1 to 8 units. Discrediting D affects all its physical copies. E can still settle the claim. Losing E in that case leaves it unresolvable. Include the conditional blocked-image case.
- Show verification cost and storage cost separately. These are model units. Minimum proof cost assumes hindsight. Show an empty proof for an already settled question and distinguish it from an impossible proof. State the declared bounds and single-outage assumption. Simulate every deletion on an isolated model. Never delete recordings, mutate the live log or equate pruning a Habit weight with losing an observation.
- Keep the engine's exact-search limits. For larger inputs, report the limitation explicitly and keep the main event loop responsive. Do not invent a categorical result from an incomplete search.

## 8. Controlled cognitive feedback

After observer mode passes its parity tests, implement a small, reversible feedback path behind **explicit opt-in**. Keep it off by default. Only live, validated reviews can reach it. Lab playback, history browsing and the reconstructed baseline can never alter live cognition.

1. Publish a namespaced, compact, revision-linked summary to Inner MAP. Do not overwrite sensory facts or earlier review records. Guard against self-observation and repeated publication.
2. Implement one bounded, reversible effect for a meaningful live transition, such as a previously settled question becoming open after a source correction. Prefer a separate capped contribution to Mysterium that disappears on resolution or disablement. Preserve independent pressure and its decay. Keep the coupling configurable. Visualize the initiating revision, its resulting change and any real downstream effect. Do not draw a causal edge to an action without evidence.
3. Ensure feedback diagnostics cannot displace ordinary signals in the Backpropagation attribution window. If necessary use a separate typed advisory channel consumed by Inner MAP and Mysterium. Document its behavior. Avoid indiscriminate changes to Logos, Ego, Habit, Synthesis, Anticipation, decision thresholds or action selection. Any suggested extra couplings belong in a clearly labelled future-work section.
4. Disabling feedback must remove its active contribution and stop new writes. Do not claim to undo past actions or unrelated learning. Add tests for repeated corrections, invalid states, stale results, feedback loops, disabling and shutdown.

## 9. Engineering and acceptance gates

Work in reviewable increments. Keep the application runnable at every stage. Use these commit boundaries where practical.

1. Dependency pin, modes, adapter, public API checks and base-install compatibility.
2. Observer, event translation, historical review, non-interference tests and lifecycle.
3. Real-time transport, topology, live inspector, graph and timeline.
4. Comparison laboratory, all acceptance experiments and archive simulator.
5. Opt-in feedback, full regression checks, packaging and documentation.

For each stage run the relevant tests and fix regressions before proceeding. Include automated tests in the Solaris repository. Keep runtime dependencies minimal. Development-only browser tooling is fine. Use the project's actual environment and commands. These are expected starting points.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -e '.[episteme]'
python -m unittest discover -s tests -v
python -m solaris.web --host 127.0.0.1 --port 8765
```

Also run any existing project-specific test command. Test separate clean environments with and without the extra. Confirm the installed console entry points and packaged assets work outside the project root.

### Required checks

- Compare committed fixture outcomes with direct calls into the pinned engine in addition to independent expected verdict assertions. Test temporal causality, unsupported notices, chained relays, duplicate delivery, arbitrary delivery order, same-millisecond reviews, half-open fault windows, bad lineage, ambiguous capture IDs, differing sources, error budgets and identity separation.
- With deterministic signals, clock and random seeds, compare observer on versus off. Verify equivalent cognitive trace, actions, attribution, Habit weights, thresholds, Inner MAP facts and AION behavior apart from the new observer's own diagnostics. Run a lab session during this check. Exercise negative reactions and at least one real live input.
- Test actual HTTP and SSE behavior with multiple clients, disconnect/reconnect, stale revisions, queue saturation, malformed or oversized input, session reset, worker errors and shutdown. Test that an expensive archive operation does not freeze AION. Report measured responsiveness or known limits honestly.
- Start Solaris. Open the **running** interface at `http://127.0.0.1:8765/` or the actual chosen port. Use a browser in the same environment as the server, or a supported port preview. Test desktop and narrow mobile widths. Run the replay experiment, inspect the disputed frame, scrub back and return to live. Run the bell and archive experiments. Check a real input, feedback off/on, keyboard navigation, zoom, pan, reconnection, existing Stimulate and React controls, and shutdown using a disposable test instance. Check browser console errors, clipping, focus and graph legibility. Capture before/after screenshots of the replay and one narrow-screen view if possible.
- A simulated DOM check alone does not establish visual correctness. If browser verification is genuinely blocked, try available browser tooling, keep the integration runnable, provide a reproducible browser test and state exactly which checks remain unverified. Do not present an unrun test as passing.
- Validate `git diff --check`, inspect the final changes and verify that no logic-pro source or unrelated user file has been modified. Keep generated caches, local environments, credentials, personal chat material and test debris out of version control.

## 10. What to deliver

Update the Solaris README and setup instructions. Add a focused EPISTEME guide documenting the one-way dependency, enabled modes, actual signal mapping, time model, revision algorithm, archive limitations, feedback controls, stream contract and test commands. Update the wiring diagram source or relevant architecture documentation to match the real implementation.

Finish with a concise summary containing the branch and local commits, exact dependency revision, commands to install and launch, the local URL, test results, visual evidence, any unverified behavior and the shortest walkthrough for observing a belief change. State whether feedback is active. List implementation decisions that materially affect the interpretation of results.

## Final demonstration

I should be able to open Solaris, select EPISTEME, run the replay scenario and watch a previously justified answer become open. I should be able to see the exact evidence it lost, inspect why both histories remain possible, return to the earlier verdict and test which surviving record could settle the question. Solaris must continue running throughout.
