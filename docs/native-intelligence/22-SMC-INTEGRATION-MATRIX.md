# 22 — SMC Real Management Integration Matrix

## Phase 0 update · 2026-12-27 · static review, not live verification

**Do not use the built-in dashboard to rename a shard or change capacity on this revision.** `CFG-001` fails a source-level compatibility check. This is not a farm test. No control message was sent. The historical table below lists intended capabilities; “Implemented (Real)” does not prove they work.

### Shards & Config · CFG-001

Paths below are under [JMX_CommonServers](../../JMX_CommonServers/); SMC and the plugins share [Tools/ServiceManager](../../JMX_CommonServers/Tools/ServiceManager/). This is a **different** channel from the [player GM console](phase0/GM.md) despite similar message numbers.

| Stage | Observation at `54496e65` |
|---|---|
| Native dashboard | `SMC/SMDashboardView.cpp:1207–1268` checks selection and `Change Shard Data`. Rename checks 1–16 bytes, sets **kind 1**. MaxUser accepts 1–65,535 and sets **kind 2**. `SMC/SMNet.cpp:62–86` does not remap the kind. A local “Sent” audit is not confirmation. |
| Existing plugin | `Plugins/ServerControl/ChangeShardDataWindow.h:12–15` and `ArchitectureView.cpp:1216–1244` instead use **0 for name, 1 for capacity**. |
| GlobalManager | `ServiceManagerProcess.cpp:120–121`, `ServiceManagerControl.cpp:396–461,500–554` handle the `0x7010` request. Zero selects name; the other branch reads capacity. The relay uses `0x6310`. Rejection and successful broadcasts follow different paths on the `0xA310` answer. |
| Certification | `CertificationServer/CertificationMainProcess.cpp:230–262,287–340` accepts name kind 0 (nonblank, at most 32 bytes here) or capacity kind 1 (positive **signed short**). `CertDB.cpp:240–257` updates `Shard` via the Certification session. The supplied DBs do not include that database. The dashboard's unsigned upper limit also does not match this consumer. |
| Confirmation | The `0xB010` dashboard fallback at `SMDashboardView.cpp:1443–1461` consumes a result byte, skips the remainder and requests refresh. Do not assume every reply goes to the fallback or correlates to one pending edit. No verified read-back of the intended field, operator grant, affected row or current cache revision. |

**Required before enabling or testing writes:** reconcile the two producers with the existing receiver contract using offline serialization and parsing tests. Enforce byte/number limits and reject invalid input, wrong operation, trailing data and stale selections. Cover 0/1/16/17 name bytes, whitespace, and 0/1/32,767/32,768 capacity boundaries without writing a database. Verify authenticated authorization at the execution boundary, not just the UI. On a separate clean Certification farm only after correction and authorization, verify denial, offline service, concurrent operators, failed write, correct changed field, unchanged other field, independent read-back, operator-visible result, audited restoration and fresh logon. **No fix or approval to run these actions is included here.**

### Native management boundary

* `SMC-001` remains BLOCKED. `SMC/FrameWindow.cpp:349–425` discovers plugins by filename, checks `SMC_Plugin_<name>`, resolves the framework factory and adds a tab. `SMC/ServerArchitecture.cpp:291` resolves the security description and group. These are static observations, not authorization evidence for server execution. Build `smc_all` and validate matched x64 modules, permission changes, reply routing and failure display on Windows.
* `CHAR-005` and `QA-001`: NOT APPLICABLE to SMC. An admission invariant and an offline test have no new operator action or setting. Do not expose an override. `SMC-002…004` and `LIVE-001` are not implemented by this branch. No standalone CPM, no plugin ABI edit and no client patch. [Layer records](phase0/features/impact.csv) and [action requirements](phase0/features/actions.csv).

## Historical capability table

| System / Capability | Existing Native Backend | Runtime Control | DB Control | Protocol Opcode(s) | SMC Surface | Permission | Restart Required | Status |
|---|---|---|---|---|---|---|---|---|
| **Server Process Lifecycle (Start/Stop/Save)** | GlobalManager + MachineManager | Yes (Live) | No | `0x7006`, `0x7007`, `0x7308` | Dashboard + Server Control Hub + `ServerControl.dll` | `ServerProcess_Launch_Shutdown` / `ServerProcess_All` | No | Implemented (Real) |
| **Server Service Mode (In / Out)** | GlobalManager + Target Server | Yes (Live) | No | `0x7008` / `0xB008` | Dashboard + Server Control Hub + `ServerControl.dll` | `Service_Start_Stop` / `ServerProcess_All` | No | Implemented (Real) |
| **Faculty Latency Ping & Health** | GlobalManager + All Bodies | Yes (Live) | No | `0x7005` / `0xB005` | Dashboard + Server Control Hub + `ServerControl.dll` | Logged-in SMC | No | Implemented (Real) |
| **Machine Performance Telemetry** | GlobalManager + MachineManager PDH | Yes (Live) | No | `0x7009` / `0xB009` | Machines View + `ServerControl.dll` | Logged-in SMC | No | Implemented (Real) |
| **Shard Name & MaxUser Live Config** | GlobalManager → CertificationServer | Yes (Live) | `UPDATE Shard` | `0x7010` / `0xB010` → `0x6310` | Shards & Config View + `ServerControl.dll` | `Change Shard Data` | No | Implemented (Real) |
| **Shard Service Type (Operating/Examine/Hidden)** | GlobalManager + Farm/Gateway | Yes (Live) | Runtime | `0x7011`, `0x7012` | Shards & Config View + `ServerControl.dll` | `Change Shard ServiceType` | No | Implemented (Real) |
| **Live In-Game Shard Broadcast Notice** | GlobalManager → SR_ShardManager → GS | Yes (Live) | No | `0x7203` → `0x4004` | Quick Notice View + `SR_Notice.dll` | `SMC_Plugin_SR_Notice` / Operator | No | Implemented (Real) |
| **Launcher Notices CRUD & Refresh** | GlobalManager (`_Notice`) | Yes (Live) | `_Notice` | `0x7206`–`0x7209`, `0x7202` | `Notice.dll` + Shards View Refresh | `SMC_Plugin_Notice` | No | Implemented (Real) |
| **Event & Gameplay Schedules** | SR_ShardManager (`NewSchedule`) | Yes (Live) | `_Schedule`, `_LogSchedule` | `0x7203` → `0x4019`–`0x4020` | `SR_Scheduler.dll` | `SMC_Plugin_SR_Scheduler` | No | Implemented (Real) |
| **Character Inspection & Live Editing** | SR_ShardManager (`_SMC_EDIT_*`) | Yes (Live) | `_Char`, `_Items`, `_CharTrijob` | `0x7203` → `0x40xx` | `SR_UserData.dll`, `SR_UserEdit.dll` | `SMC_Plugin_SR_UserData/Edit` | No | Implemented (Real) |
| **Account Ban / Kick / Punishment** | GlobalManager (`_Punishment`, `_BlockedUser`) | Yes (Live) | `_Punishment`, `_BlockedUser` | `UserControl` / `SR_UserPunishment` | `UserControl.dll`, `SR_UserPunishment.dll` | `ConcurrentUser_BAN`, `Punishment` | No | Implemented (Real) |
| **Security Groups, Roles & Permissions** | GlobalManager (`_SecurityDescription*`) | Yes (Live `0x3306`) | `_SecurityDescription*` | `Security.dll` + `0x3306` | Security Inspector + `Security.dll` | `SMC_Plugin_Security` | No | Implemented (Real) |
| **IP Block & Franchise IP Refresh** | GlobalManager (`_PrivilegedIP`) | Yes (Live) | Account DB | `0x7205`, `IPBlock.dll` | Shards View + `IPBlock.dll` | `Refresh Franchise IP`, `SMC_Plugin_IPBlock` | No | Implemented (Real) |
| **CAS Customer Assistance Tickets** | GlobalManager (CAS DB) | Yes (Live) | CAS tables | `CAS.dll` | `CAS.dll` | `CAS_SetItemUnable`, `CAS_Statistics` | No | Implemented (Real) |
| **Module / Client Patch Distribution** | GlobalManager + DownloadServer | Yes (Live) | `VerData.dll` | `ModulePatch.dll` | `ModulePatch.dll` | `SMC_Plugin_ModulePatch` | Client Patch | Implemented (Real) |
| **Suspected User Monitoring** | SR_ShardManager (`CSuspectedUserManager`) | Yes (Live) | Runtime | `0x7203` → `0x4014`/`0x8014` | Suspected Users View + `ServerControl.dll` | `SMC_Plugin_ServerControl` | No | Implemented (Real) |
| **Static Reference Data (`_Ref*` Tables)** | SR_ShardManager / SR_GameServer | **No** (Boot-only) | `_Ref*` | None (Not supported live) | Documented as Restart Required | DBA | **Yes** | Not Supported Live |
