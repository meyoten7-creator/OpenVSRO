# Phase 0 handover · OpenVSRO vSRO 1.188

**Review only · 27 December 2026 UTC.** One GameServer change and two native regression programs are ready for code review. No autonomous player was created. No farm or production operation was performed. The full specification and even the full Phase 0 acceptance gate remain **open**.

[Audit delta](../00-AUDIT-STATUS.md) · [Matrix](../FEATURE-DELIVERY-MATRIX.md) · [Test report](../TEST-REPORT.md) · [Reproduction](../../../tools/phase0/README.md) · [Linux packaging and rollback](../../../releases/1.188-phase0.1/README.md)

## Start here

* Repository selected by the owner: `meyoten7-creator/OpenVSRO`, base `master` at `24ab7b42afe80642f3f795b5ee6818493c0c8538`, branch `feature/vsro188-phase0-evidence`. This choice overrides the different owner named in Parts 10–11. **Native SMC** supersedes the earlier standalone CPM. No separate desktop manager. No merge, tag, public release, deployment, live DB writes or automatic remediation authorized.
* Initial clean discovery: `47fe999f7e005a5ecfa2508ed51416668094a131`. No root `AGENTS.md`. The supplied nine-part instructions were an exact prefix of the eleven-part `AGENT.md` at the linked base. Base specification SHA-256 `46784544201717937183cbb45cffb138f2e8a5e0755b7dfdcc4a43b14a5e5716`. Only progress links have been appended. The baseline code, SQL and media are unchanged between those two commits.
* Native code and builds: **`54496e6580871f9bfd633fcce53a9bcb607ac59f`**. The [file list and scan comparison](source/comparison.json) distinguish it from later evidence, tests of the tools and packaging. The evidence commit is `76e106f9684188e1a39e626e24d0b6a0b0b17b3c`. The [manifest](../../../releases/1.188-phase0.1/manifest.json) identifies the separate Linux archive; no binaries are committed. `git rev-parse HEAD` identifies the exact review checkout. A local commit is not proof of push or pull request. Compare with `git ls-remote --heads origin master feature/vsro188-phase0-evidence` and the PR head before review.

## What is and is not delivered

| AGENT scope | Current evidence | Not delivered |
|---|---|---|
| Part 1 · source, catalog, ownership | [Load trace and decision record](OWNERSHIP.md). `CHAR-005` prevents a refused prepare evicting another attempt, limits completion to the right outstanding job, binds blocked names to the adopted PC and frees unclaimed login rows on cancellation or drain. | Complete gameplay audit, successful live select/relog, durable reservation, AI controller, combat, navigation, progress, parties, economy, offline handoff and performance capacity. |
| Part 2 · DB, client, resources and GM | [Verified isolated restores and profiles](DATABASE.md), [resource discovery](RESOURCES.md), [command 7 trace and item diagnostic](GM.md). `QA-001` alone passes within the Linux test harness. | Clean DB approval; full semantic verification of every source/SQL edge; archive content, real item visibility, command correction, in-game UI, DDJ, text and other later features. No scripts, triggers or assets added. |
| Parts 3–6, 8–9 · research | [Versioned sources, selected files, public claim register](references/README.md). No reuse of external code or assets. | Comprehensive vendor coverage, feature parity, native evidence for each concept, pack read-back or tool certification. |
| Part 7 · live actions | [86 scoped operations and 19 concept mappings](features/README.md). None enabled. | Typed runtime commands, approvals, scheduling, durable outcomes and all real service integration tests. |
| Parts 10–11 · repository delivery | [Existing SMC review](../22-SMC-INTEGRATION-MATRIX.md), linked feature records, [native results](tests/observations.txt), reproducible tools and source-only packaging. | Windows, plugins at runtime, real client, farm, resilience and production acceptance. No changes to the SMC/plugin ABI, protocol or client. |

**245 review units, not 245 shipped features:** one PASS (bounded diagnostic), three FAIL and 241 BLOCKED. `DATA-001` is an actual CHECKDB failure. `GM-001` fails the static outcome check for `/MakeItem`; this does not diagnose every command. `CFG-001` fails the dashboard-vs-receiver contract review. Neither static finding has been fixed or reproduced on a farm. **Do not use the dashboard shard-edit controls on this revision.** Other IDs, including `CHAR-005`, still need acceptance outside the test harness. The [impact records](features/impact.csv) contain per-ID acceptance criteria and explicit unknowns, not permission to implement against assumed data.

## Exact next task

1. **`CHAR-006`, save correlation, regression first.** Follow [the case table](OWNERSHIP.md#next-engineering-task--char-006). Start with a delayed saver for a canceled attempt and a replacement with the same JID. Using the existing disconnected native test pattern, prove the replacement cannot receive the old result, be detached or receive a successful transfer. Disambiguate empty work, refused post and partial SQL completion. Trace the existing saver, reset/ACK and SM handoff before choosing a correction. Do not mask a failed write by returning success. Independently repeat `CHAR-005` with a real DB worker before accepting the login change.
2. **Data owner in parallel:** obtain fresh, matching, integrity-checked ACCOUNT, LOG, SHARD and Certification media. All three supplied sets restored but failed CHECKDB with nine 2508 diagnostics. Investigate the seven affected tables and unresolved item/binding and nest/tactic relationships separately. Re-review any changed media and engine compatibility before reusing a tool pinned to these hashes. The labs were shut down, restricted probe access disabled; no backups, secrets, private SQL definitions or extracted player records are included in this increment. Do not run the existing patch set as a blanket fix.
3. **Windows lab in parallel:** run [exact build gates](../TEST-REPORT.md#blocked-acceptance-and-exact-next-runs) and [rendering checklist](RESOURCES.md#verify-on-windows). Obtain a licensed clean 1.188 client and its five packs, known no-update lab endpoint, matching GS navigation and region assignment, side-icon reproduction steps and private symbols. Require positive and denied cases. Resolve the SMC request mismatch in offline tests before considering a configuration write; lab only after authorization.
4. Only after the relevant gates: `CHAR-007` cross-owner exclusion and recovery, then `AI-003` one genuine persistent PC on its owning GS without client emulation. Prove the controller invariant before expanding to combat, navigation, progression and an opt-in handover. No claim of supported concurrency or unattended gameplay yet.

## Recheck from repository root

```sh
git status --short --branch
git log -3 --oneline
git diff --check 24ab7b42 HEAD
python3 -IB tools/phase0/matrix.py
python3 -IB tests/phase0.py
# GCC 14+, Ninja and unixODBC development headers; GDB for the last step
python3 Platform/Linux/build.py
ninja -j2 -f build/linux/build.ninja servers tests gamemath characterload itemwire
build/linux/tests/CharacterLoad
build/linux/tests/ItemWire
DEBUGINFOD_URLS='' python3 Platform/Linux/check_layouts.py
```

The two new targets are explicit. Current CI's ordinary `tests` step does not run them. Do not update packet baselines. See [test report](../TEST-REPORT.md) for the math comparison, expected diagnostics, Windows steps, SQL restrictions and remaining manual tests. Use a new writable output directory for every evidence run. Keep any real-client traces, credentials, restored databases and unscreened output private.
