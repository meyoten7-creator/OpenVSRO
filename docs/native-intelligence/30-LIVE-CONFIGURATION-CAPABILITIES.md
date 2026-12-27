# 30 — Live Configuration vs Restart-Required Capabilities

> **Phase 0 update · 2026-12-27** — The “Yes” labels below are historical claims only. The [dashboard shard-edit contract](22-SMC-INTEGRATION-MATRIX.md) **fails** static comparison. Treat `CFG-001` as `REQUIRES_IMPLEMENTATION`; no change is authorized. Existing boot-cached reference consumers and the `CHAR-005` binary require a controlled restart. `QA-001` has no live state. See [current classifications](phase0/features/impact.csv). No SQL mutation, restart, live reload or rollback was tested.

| Setting / System | Source | Live Editable via SMC? | Reload Mechanism | Restart Required? |
|---|---|---|---|---|
| Server Process Running State | MachineManager (`CreateProcessA`) | **Yes** (`0x7006`/`0x7007`/`0x7308`) | Immediate process start/stop | Process-level |
| Server Service Mode (In / Out) | GlobalManager (`SERVER_BODY`) | **Yes** (`0x7008`) | Live state transition | No |
| Shard Name & MaxUser Cap | Certification DB `Shard` | **Yes** (`0x7010` → Cert `0x6310`) | Live sync + SQL commit | No |
| Shard Service Type (Operating/Examine/Hidden) | GlobalManager / Farm / Gateway | **Yes** (`0x7011`) | Live broadcast | No |
| Launcher Notices (`_Notice`) | Account DB `_Notice` | **Yes** (`0x7206`–`0x7209`, `0x7202`) | Live refresh | No |
| In-Game World Notices | SR_ShardManager → GameServer | **Yes** (`0x7203` → `0x4004`) | Immediate broadcast | No |
| Event Schedules (`_Schedule`) | Shard DB `_Schedule` | **Yes** (`SR_Scheduler` `0x4019`–`0x401B`) | Live `CShard_ScheduleManager` reload | No |
| Security Groups, Roles & Permissions | Account DB `_SecurityDescription*` | **Yes** (`Security.dll` + `0x3306`) | Live push to SMC & GlobalManager | No |
| Franchise IPs & IP Blocks | Account DB `_PrivilegedIP` | **Yes** (`0x7205`, `IPBlock.dll`) | Live refresh | No |
| Account Bans / Punishments | Account DB `_Punishment`/`_BlockedUser` | **Yes** (`UserControl`, `SR_UserPunishment`) | Live kick + DB record | No |
| Suspected User Watchlist | SR_ShardManager (`CSuspectedUserManager`) | **Yes** (`0x7203` → `0x4014`) | Live runtime list | No |
| Quest Scripts (`SR_GameServer/Quest`) | Disk scripts | Console (`reload` command) | Live reload | No |
| `Server.cfg` directives (`IBUVEnabled`, `PublicIP`, DB strings) | `Server.cfg` | Read-only from disk | Process restart | **Yes** |
| `_Ref*` & `Tab_Ref*` Reference Tables (114 tables) | Shard DB | **No** (Boot-cached in `CReferenceData`) | Shard + GameServer restart | **Yes** |
