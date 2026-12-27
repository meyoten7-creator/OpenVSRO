# Test report · 1.188 · Phase 0 review increment

**2026-12-27 UTC · branch `feature/vsro188-phase0-evidence` · not release-ready.** Clean Linux native gates passed. All three restored databases failed consistency checks. No farm, Windows client, SMC operation or autonomous gameplay was tested.

[Reviewed output excerpts](phase0/tests/observations.txt) · [19 build outputs and hashes](phase0/tests/linux-artifacts.json) · [database report](phase0/DATABASE.md) · [impact records](FEATURE-DELIVERY-MATRIX.md) · [handover](phase0/HANDOVER.md)

## What was built

* Original tested native sources: `47fe999f7e005a5ecfa2508ed51416668094a131`. Linked `master` at branch creation: `24ab7b42afe80642f3f795b5ee6818493c0c8538`; only the specification differs. Native candidate **`54496e6580871f9bfd633fcce53a9bcb607ac59f`**. A fresh empty build tree was made from the branch base excluding backup media, with exactly the ten native/build/test paths from this commit overlaid and compared byte for byte. Later changes are evidence, tools, docs and review packaging. [Rescan comparison](phase0/source/comparison.json).
* Debian 12 Linux x86-64, two CPUs, about 3.8 GiB RAM, no swap. Local packages outside the checkout: GCC/G++ 14.3.0, binutils system linker, Ninja 1.11.1, unixODBC 2.3.11, GDB 13.1, Python 3.11.18. `CXX=x86_64-linux-gnu-g++-14` with locally unpacked compiler, include and library paths. No production connection or hosted CI run. See [Linux prerequisites](../LINUX.md).
* Linux executables in `build/linux/bin`: AgentServer, CertificationServer, DownloadServer, FarmManager, GatewayServer, GlobalManager, MachineManager, SR_GameServer and SR_ShardManager. Also `libGFXFileManager.so`. Building these does **not** start them. Test programs in `build/linux/tests`. No binaries included for deployment.

## Commands and results

Run from the respective clean source trees, with `CXX` set to the installed GCC 14+ compiler. Baseline: `python3 Platform/Linux/build.py`, `ninja -j2 -f build/linux/build.ninja tests`, `ninja -j2 -f build/linux/build.ninja servers gamemath`; run `build/linux/tests/GameMath /path/to/new-baseline-file` twice with different filenames and compare. Use a private scratch directory for those outputs. In the review checkout:

```sh
python3 Platform/Linux/build.py
ninja -j2 -f build/linux/build.ninja servers tests gamemath characterload itemwire
build/linux/tests/GameMath ../candidate-math.txt
cmp ../baseline-math.txt ../candidate-math.txt
sha256sum ../candidate-math.txt
DEBUGINFOD_URLS='' python3 Platform/Linux/check_layouts.py
ninja -n -f build/linux/build.ninja servers tests gamemath characterload itemwire
# Explicit rerun, independent of Ninja's result stamps
build/linux/tests/CharacterLoad
build/linux/tests/ItemWire
python3 -IB tests/phase0.py
python3 -IB tools/phase0/matrix.py
python3 -I tools/check_reinvention.py tests/CharacterLoad.cpp tests/ItemWire.cpp \
  SilkroadOnline/Server/SR_GameServer/{Lobby,AsyncQuery_CharDataLoader}.{h,cpp} \
  SilkroadOnline/Server/SR_GameServer/{GObjRelationMgr.cpp,InstanceCOS.h}
python3 -I tools/test_check_reinvention.py
git diff --check 24ab7b42 HEAD
```

`../baseline-math.txt` and `../candidate-math.txt` above are reproducible example destinations; the recorded files were named `math1.txt`, `math2.txt`, `candidate-math.txt` in a separate scratch log directory. Use Bash for brace expansion. The two new targets are **explicit**, like `gamemath`; neither `tests` alone nor an existing CI badge implies they ran. No publication workflow was invoked.

| Gate | Observed | Scope |
|---|---|---|
| Baseline | PASS, 0 | 96/96 test-build steps, then 581/581 server/GameMath steps. Two equal math outputs. |
| Clean native candidate | PASS, 0 | 683/683 Ninja steps; dry run reports no work. Eight test executables ran under Ninja. Build emitted warnings, including existing `PointerContainers.cpp`, `RefDataObj.h` and Lua `tmpnam` diagnostics; not a warnings-clean claim. |
| Existing regressions | PASS, 0 | `StlChecks` 56/0, `ThreadDep` 64 threads with DEP, `LockFree`, `PointerContainers`, `ChunkPool`, `LinuxPlatform`. |
| `CharacterLoad` | FAIL (1) → PASS (0) | Nine printed groups including queue/relay, 1,024 reuse cycles, failed and canceled record checkout, shutdown drain and one-time handoff. Direct rerun identical. [Ownership details](phase0/OWNERSHIP.md). |
| `ItemWire` | PASS, 0 | Four ordinary expendables, 1 and max each: lookup, stack bounds, factory add/remove, inventory 10 bytes, ground 26/30. Repeated directly. `--bad`, `--lab </dev/null`, `printf 'invalid\n' \| … --lab` each rejected with 1 **before connection**. [Boundary](phase0/GM.md). |
| `GameMath` | PASS, 0 | 600,000 lines byte-identical to both baseline runs. SHA-256 `f2b0d0859544e01c614d1a0b65d1d36f66a57ae52acfbf5d7235a467fcfb568a`. Same-platform comparison, not a Windows run. |
| Linux layout script | PASS for subset, 0 | 50/93 compared, **0 differences** against `tests/expected/PacketLayouts.txt`. 43 not compared. No `--update`. Not MSVC packet validation. |
| Offline tools | PASS, 0 | 24 Python tests (discovery, isolation, guards, lexical extraction, evidence and delivery); 245 feature records and 86 action scopes pass link/dependency checks; reinvention gate clean, self-test 4/4. The offline tests verify that **failures remain failures** in the evidence. |
| IDE regeneration | Native Windows BLOCKED | Direct Linux `python3 -B tools/gen_ide_projects.py` failed (1): Windows-style source folders not split by POSIX `os.path`. Reverted incidental CRLF-only props output. In a disposable checkout only, adapted path splitting to `ntpath` and converted paths on filesystem access: both aliases, 46 projects, seven folders, 4,925 files, one configuration, `git diff --ignore-cr-at-eol --exit-code -- ide OpenVSRO.sln` 0. The alias targets do not add IDE projects. This diagnostic does not certify native generation. |

### Negative cases actually observed

1. Against the old lobby, a prepare with no registered Agent returned `0x418` **and removed the existing entry**. Reproduced before the fix. The test now retains it across states 0–3. It also checks duplicate entry refusal, stale success/failure on same or different PC after Agent close, mismatched state/target/JID/CharID/job, a missing entry and one-shot claim under ID reuse.
2. The first cancellation regression found one retained record in **each** of slots 4/26/31/49/55. A callback-only fix still failed the separate `COverlapJobManager::ReleaseAll` path. Final release on return to the pool passes both; handed-off records remain checked out until the receiving owner returns them.
3. The native task queue tests a refused post, matched failure, missing PC and wrong CharID. A test observer checks the **actual relay writer** (0xA008 containing the 0xB002 failure, JID and WORD `0x417`) before forwarding to a disconnected engine. No socket/session or successful send. Stale work emits no new reply. The worker's `Execute`, PC factory success, secondary data on a real login, concurrent thread shutdown, partial factory failure and transfer are **not** covered.

## SQL and native integration

[Private lab prerequisites and exact tool invocations](../../tools/phase0/README.md). The isolated batches used the documented Python functions with private connection factories instead of a terminal prompt. SQL Server Developer 2022 16.0.4335.5, `pymssql` 2.3.7, FreeTDS ODBC 1.3.17 for the native check. Loopback only, no SQL Agent, no external access, no live restore. Do not use the commands on a shared instance. Reports: [backup sets](phase0/database/backup-sets.json), [profiles](phase0/database/catalog/summary.json), [read-back](phase0/database/readback.json), [reference checks](phase0/database/checks/checks.json).

| Gate | Result | Meaning |
|---|---|---|
| Inventory and isolated restore | PASS for restore only | 74 inputs, 0 discovery issues, 3 full sets; `VERIFYONLY` and isolated restore succeeded for each. An earlier trial stopped on the first consistency failure; final run used fresh paths. |
| `DBCC CHECKDB` | **FAIL**, audit exit **2** | ACCOUNT 2, LOG 2, SHARD 5 consistency errors, all 2508, zero reported allocation errors. No repair, migration, deployment or gameplay writes. A tool run that returns these rows is not an integrity pass. |
| Read-only extraction / checks / local read-back | PASS, 0 | 264 tables profiled, 453 module definitions and 127 private reference streams checked, 101 FK anti-joins. All 11 SQL scripts compared, **zero executed**. SQL script compatibility and semantic anomalies are not cleared by a digest. |
| Separate `ItemWire --lab` | PASS, 0 | Restricted reader on separate restored LOG/SHARD test copies, same class of CHECKDB findings outside selected tables. Effective SELECT restricted to 0 LOG and 123 SHARD reference tables. Native `RegisterRefTables` and four reference/factory/serialization checks passed. No login data or inventory reads. An earlier wrapper exited 1 after the probe on a reader-name cleanup precondition; shutdown and disable verified separately. Final candidate batch passed including reader disable and engine exit 0. Disposable reader secret removed. |

## Review package rebuild · 1.188-phase0.1

A **second** clean Linux x86-64 build ran from an isolated `git archive` of the native paths at `54496e6580871f9bfd633fcce53a9bcb607ac59f` on 2026-12-27 UTC. No SQL media included. [Commands and operator notes](../../releases/1.188-phase0.1/README.md) · [Release manifest, binary hashes before and after stripping](../../releases/1.188-phase0.1/manifest.json).

| Gate | Observed result |
|---|---|
| Optimized rebuild | PASS, exit 0. GCC 14.3.0 `-O2 -DNDEBUG -DOPENVSRO_NO_UI`; 683/683 steps and all eight native tests. Ninja dry run: no work. Build was **not warning-free**: 1,100 warning lines, including 891 repeated `COverlapJob::Init` warnings. The earlier build log had 230 warning lines. No direct `file:line: warning` in the eight changed C++ files. |
| Repeated tests | PASS, exit 0. `CharacterLoad` nine groups, `ItemWire` four refs plus fixture summary; 600,000 `GameMath` lines matched the first build byte for byte, Linux layouts 50/93 with zero differences. The restricted SQL probe was **not** repeated against this rebuilt executable. |
| Packaging | PASS, exit 0. `package-linux.sh` staged copies only, retained the originals and used `strip --strip-debug`. The existing-package negative check refused an overwrite. Independent extraction verified 14 digests, ten ELF64 x86-64 binaries with execute bits, three notices and one readme. Direct dependencies resolved using `/lib64/ld-linux-x86-64.so.2 --list` in the lab build environment. This does not exercise driver setup, dynamically loaded plugins or server start. |

`OpenVSRO-Linux-x64-1.188-phase0.1.tar.gz` · 9,724,999 bytes · SHA-256 `a8b751bc6eece7a417c8c0f173a1ef1faad23376bba084268af65f8850871487`. This private server review archive is **not in Git**. It is not the GitHub release workflow, a Windows package, a live test or a release approval. All three DB consistency failures and the manual gates below still apply.

## Blocked acceptance and exact next runs

**Windows build:** use a fresh Windows x64 checkout, Visual Studio 2026/v145, Windows SDK, MFC for the launcher, Git and Python. No databases or proprietary packs are required to compile. Verify the [SDK discrepancy](phase0/RESOURCES.md) first. [Installation](../INSTALL.md) and [CI definitions](../../.github/workflows/modernize.yml) take precedence over old 32-bit instructions. In Command Prompt run each command separately, stopping on failure:

```bat
powershell -NoProfile -ExecutionPolicy Bypass -File tools\setup.ps1
python -I tools\gen_ide_projects.py
git diff --exit-code -- ide OpenVSRO.sln
build.cmd servers gameserver gfxfilemanager client launcher replacer smc_all
build.cmd tests gamemath characterload itemwire
build.cmd NO_UI=1 servers gameserver gfxfilemanager
python -I tools\check_imports.py build\noui\bin
build.cmd PCH=0 UNITY=0 OUT=build\nopch servers gameserver gfxfilemanager client launcher replacer smc_all
build.cmd WIRE_CHECK=1 servers gameserver gfxfilemanager client launcher replacer smc_all
python -I tools\check_packets.py
python -I tools\check_layouts.py
git diff --exit-code -- ide OpenVSRO.sln tests/expected
```

`check_imports.py` must inspect only the no-window build. A GUI client imports window DLLs by design. Preserve the normal `build\bin` for [real rendering checks](phase0/RESOURCES.md#verify-on-windows); `build\wire` is for inspecting objects and symbols only.

No `cl`, MSBuild, Windows SDK, D3DX runtime, Win32 UI or target PDBs here. Do not replace golden outputs. On a dedicated, isolated, fully provisioned **clean** test farm only, set `VSRO188_TEST_RUN` to a disposable server tree with reviewed `Server.cfg`, data, DLLs, full matching DBs including Certification, and no production routes. After explicit test authorization use `python tests/run_servers.py --bin build/bin --run "%VSRO188_TEST_RUN%" --dry` for startup and controlled shutdown. It copies binaries; never target an installation in use. The standard scripted smoke test is not evidence of autonomous actors or of console parsing.

| Required manual run | Pass criterion | Current state |
|---|---|---|
| `CHAR-005` | Real client select/enter/ready, agent close during fetch, same and other character reselect, DB failure, normal logout, queue refusal, reset and world transfer. One matching relay and correct whisper list, no second PC or lost inventory. Repeat under overlap load; audit failures, shutdown order, memory and pool usage. | BLOCKED |
| `CHAR-006/007`, `AI-003`, `OFF-001/002/003` | Test one authoritative actor; concurrent reservations denied. Run with client machine and management closed. Check combat, movement, progression, inventory, save, opt-out, reconnect, crash and restart, exact persisted state. Measure tick and DB pressure before increasing population. | BLOCKED; not implemented |
| Database-dependent change | Obtain clean signed-off media. Re-run restore/verification and object mapping. For a future migration require preflight, fresh install, rerun, negative grants, constraints, procedure errors, multi-row effects, rollback, duplicate requests and interruption. | FAIL for current integrity; migration tests NOT APPLICABLE to this code-only change |
| `GM-002`, `CLIENT-003`, assets | [Original console reproduction](phase0/GM.md), native client and second observer. Verify denied operator and honest outcomes. Isolate reported side-icon crash before extension; verify locale, widths, toggles, reopen, relog, DDJ, fallbacks and unmodified pack read-back. | BLOCKED |
| `SMC-001`, `CFG-001` | First resolve the [dashboard request disagreement](22-SMC-INTEGRATION-MATRIX.md) offline. Load 16 signed-off native plugins, compare ABI, check grant and denial on the server, audit outcome, stale revision, refresh after an acknowledged change, service offline, invalid apply and rollback. | FAIL for the static dashboard contract; runtime BLOCKED. No new panel or live setting |

For all remaining rows use the row's [specific acceptance test](phase0/features/impact.csv) plus disabled-state parity, ownership, denial, duplicate, timeout, concurrency, reload/restart, reconnect, audit and recovery cases as applicable. Unrun tests stay blocked, not passed by association.
