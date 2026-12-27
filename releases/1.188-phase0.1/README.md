# OpenVSRO 1.188-phase0.1 · Linux review build

**Not a production release. Do not deploy.** No tag, merged change, public distribution, binary package or permission to operate a farm is implied. This Git folder is source-only. The separate `OpenVSRO-Linux-x64-1.188-phase0.1.tar.gz` contains nine Linux servers, their file-manager library, notices and checksums for private lab review. No client, SMC binaries, backup, PDB, production keys, databases or configuration are in that archive. The release workflow that publishes on `master` has not been run.

[Manifest](manifest.json) · [Exact changed paths and Git-content SHA-256](SHA256SUMS) · [Test report](../../docs/native-intelligence/TEST-REPORT.md) · [Delivery matrix](../../docs/native-intelligence/FEATURE-DELIVERY-MATRIX.md) · [Handover](../../docs/native-intelligence/phase0/HANDOVER.md)

## Release notes

`CHAR-005` addresses a specific character-selection race: a rejected prepare could delete an existing lobby entry, and a delayed load could be applied to a new selection for the same account. GS now correlates the outstanding load with its entry and returns unadopted rows to their pools even on the drain path. This is not a fix for late saves, a durable lock or an autonomous actor. `CharacterLoad` reproduces the original failure and tests the new ownership rules. `QA-001` adds an independent `ItemWire` diagnostic. [Affected components and caveats](../../docs/native-intelligence/phase0/OWNERSHIP.md).

| Component | Compatibility / action |
|---|---|
| Linux x64 servers | Built with GCC 14.3.0. No binaries tracked in Git. [Initial unstripped lab hashes](../../docs/native-intelligence/phase0/tests/linux-artifacts.json) identify the actual lab files, not reproducible binary guarantees. Only GS runtime code changed. |
| Windows x64 C++20, MSVC v145 | Build and native SMC runtime unverified. Do not substitute the historical x86 SDK, plugins or DLLs. |
| vSRO 1.188 wire and data | No new messages, persistent identifiers or wire layouts. Only 50/93 Linux layouts comparable. Windows packet, full login, busy shutdown and transfer cases remain required. No compatibility claim for 1.274. |
| SQL migration and rollback order | **Empty.** No schema version increase, patch, procedure, trigger, grant, seed or data change. Do not execute `sql/` as part of this increment. All three restored sets failed integrity; no Certification media. [Evidence and prerequisites](../../docs/native-intelligence/phase0/DATABASE.md). |
| Client patch manifest | **Empty.** No client source, UI, localization, DDJ, media destination or PK2 patch. No verified render. [Client staging requirements](../../docs/native-intelligence/phase0/RESOURCES.md). |
| Native SMC and configuration | No new panel, plugin, authorization, scheduler, feature toggle or live setting. Never bypass the admission invariant. Controlled **GS restart required** for replacement. The separate [dashboard shard-edit incompatibility](../../docs/native-intelligence/22-SMC-INTEGRATION-MATRIX.md) is not fixed here. |

## Build and verify

1. Check out the review head in a private, fresh tree. Confirm the parent/base, evidence revision and tested native commit in `manifest.json`. Inspect `git diff --stat 24ab7b42 HEAD`. `SHA256SUMS` covers the Git bytes of every added or modified path relative to the base **except the checksum file itself**. Use an LF checkout on Linux for `sha256sum -c releases/1.188-phase0.1/SHA256SUMS`. If local line-ending conversion is active, use the Git-content check below. Stop for any mismatch.
2. Follow [Linux prerequisites](../../docs/LINUX.md) or [Windows installation](../../docs/INSTALL.md). Run `python3 -IB tests/phase0.py` and `python3 -IB tools/phase0/matrix.py` with Python 3.11. For Linux, generate with `python3 Platform/Linux/build.py` then `ninja -j2 -f build/linux/build.ninja servers tests gamemath characterload itemwire`. For Windows run the [full verification sequence](../../docs/native-intelligence/TEST-REPORT.md#blocked-acceptance-and-exact-next-runs). Never use a `WIRE_CHECK` binary as a runtime build. Standard tests need no database.
3. Compare the native tests, math, layouts, normal clean build, no-window imports and expected manifest. Check the actual ordinary and interrupted login, shutdown, pool return and save/transfer paths in an authorized, isolated clean farm. Use a separate real 1.188 client and a known-good baseline. Keep original data and matching symbols private. No integration sign-off based on a dry start.

```sh
# From the repository root (Git bytes, independent of working-copy line endings):
python3 -IB - <<'PY'
from hashlib import sha256
from pathlib import Path
from subprocess import check_output
for line in Path('releases/1.188-phase0.1/SHA256SUMS').read_text().splitlines():
    expected, path = line.split('  ', 1)
    if sha256(check_output(['git', 'show', 'HEAD:' + path])).hexdigest() != expected:
        raise SystemExit('mismatch: ' + path)
print('Review manifest matched')
PY
```

## Rebuild the Linux package without publishing

From a private Linux checkout of the review branch with Bash, Python 3.11, GCC 14, Ninja, unixODBC headers, GDB, GNU binutils, tar and gzip. The **native** input is `54496e6580871f9bfd633fcce53a9bcb607ac59f`; later commits only add evidence, offline tools and packaging. Use a new, private build path outside the repository, and keep the full build separate from the stripped copies. The following builds the same native targets and packages only the named runtime files. Do not skip the test gates in [the report](../../docs/native-intelligence/TEST-REPORT.md).

```bash
set -euo pipefail
umask 077
src=$(mktemp -d)
out=$(mktemp -d)
git archive 54496e6580871f9bfd633fcce53a9bcb607ac59f -- \
  Platform ThirdParty JMX_Library JMX_ServerFramework JMX_CommonServers Common \
  SilkroadOnline tests tools targets.py | tar -x -C "$src"
(
  cd "$src"
  python3 -B Platform/Linux/build.py
  ninja -j2 -f build/linux/build.ninja servers tests gamemath characterload itemwire
  build/linux/tests/CharacterLoad
  build/linux/tests/ItemWire
  build/linux/tests/GameMath "$out/math.txt"
  echo "f2b0d0859544e01c614d1a0b65d1d36f66a57ae52acfbf5d7235a467fcfb568a  $out/math.txt" | sha256sum -c -
  DEBUGINFOD_URLS='' python3 -B Platform/Linux/check_layouts.py
)
bash releases/1.188-phase0.1/package-linux.sh "$src" "$out"
ls -l "$out"/*.tar.gz
```

[Packaging script](package-linux.sh) checks the source export against Git, checks build stamps, copies only the expected binaries, removes debug information with `strip --strip-debug` as in the repository Build workflow, checks ELF64 x86-64 and symbol tables, adds [instructions](Linux-Review.txt) and the Asio/Boost and Lua notices, then verifies checksums after extraction. The archive timestamp is the native revision timestamp. `manifest.json` identifies this particular build. Differences in compiler, linker, paths, build IDs or libraries can change hashes on another build. Reproduce with a fresh trusted build; a hash match does not certify a farm.

### Verify the downloaded archive

Check the external digest in [manifest.json](manifest.json) or the supplied checksum file **before** extracting into a new directory. Then enter the extracted `OpenVSRO-Linux-x64-1.188-phase0.1/` and run `sha256sum --check --strict SHA256SUMS`. The expected result is 14 OK lines (ten binaries, three notices and one readme). The [Linux guide](../../docs/LINUX.md) covers runtime packages and platform limits. The build tests do not start a server.

### Windows and GitHub Actions

No Windows outputs are bundled. At this revision `Build` (`.github/workflows/build.yml`) **publishes a release**; do not run it to test a branch. The separate `Modernize` workflow is non-publishing, but its ordinary `tests` alias omits both new regressions and its top-level DLL artifact does not include the nested SMC plugins. For the complete check and deliverables, run the [explicit Windows commands](../../docs/native-intelligence/TEST-REPORT.md#blocked-acceptance-and-exact-next-runs) and retain `build\bin\SMPlugins\` with the matching normal x64 build. The differently targeted legacy release script is not part of this procedure.

## Installation, upgrade and rollback boundary

**For a later approved test only**, after clean integrity and platform checks, take verified database backups and a snapshot of the matching private test binaries, data, configuration and symbols. Stage the new GS from the normal build with compatible same-platform dependencies in a new directory. Use the existing approved lab configuration, no production endpoints. Example lab-only privacy override, inside the existing `Common` block of `Server.cfg`:

```text
CrashReportURL "off"
```

Close admission, drain sessions and pending jobs, independently confirm saves, then stop GS before replacing the staged binary. Never replace a running process or open the same shard to two writers. Start isolated, check service readiness, then run the [manual cases](../../docs/native-intelligence/TEST-REPORT.md). Keep lab copies isolated or discard them after verification. No service restart or deployment was performed in this review.

**Stop conditions:** unclear save result, stale or duplicate reply, lost item, duplicate character, retained records, unclean shutdown, permission discrepancy, packet drift, missing pack, UI crash or unexpected asset mutation. Keep admission closed and retain private logs, timestamps, build and approved diagnostic identifiers. Restore the previous compatible GS binary and symbols after stopping the candidate, or rebuild the parent `24ab7b42` in another worktree. Reconcile any pending work before resuming and repeat the baseline test. There is no SQL down migration, live config undo or client patch to revert. Returning to the old code also restores the original bug. A binary rollback does not undo gameplay writes.

## Developer checklist

* Record an ID, owner, [impact, dependency and acceptance record](../../docs/native-intelligence/phase0/features/README.md) before editing. Preserve ABI, pooled ownership and 1.188 serialization. Make owner-thread checks authoritative. Keep a failing regression before the fix. Register native sources in `targets.py` and regenerate IDE files on Windows.
* Use native SMC. Extend existing views when appropriate. For a necessary plugin use `Tools/ServiceManager/Framework/ISMPlugin.h` under `JMX_CommonServers`, preserve `sPluginCreateInfo`, `ISMPlugin`, `ISMNet`, `ISMServerArchitecture` and `sSMCSetting`. Register its matched x64 target in the SMC block of `targets.py` and IDE generator. Verify discovery, `SMC_Plugin_<name>`, approved authorization at the service, denial, audit, result correlation and owner read-back. Do not confuse local UI flags, “Sent” or a DB update with live application.
* Match client keys, encodings, widget lifecycle, dimensions and actual DDJ format against licensed samples. Back up packs, stage only approved changes, compare every sibling, reopen and render. No packs in Git. For a future DB change, prove call semantics, type compatibility, ownership, least privilege, transaction and recovery before adding an ordered idempotent migration; test fresh install, repeat and rollback on clean copies. No hot swap without staged validation, safe publication and recovery at all consumers.
* Report the first failure, not only the final exit. Redact captures and keep DB contents, crash dumps, executable originals, credentials and production paths out of reports. No tested client-side, AI, offline, SMC live-operation or population-performance claim in this increment.
