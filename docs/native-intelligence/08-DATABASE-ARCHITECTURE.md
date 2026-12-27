# 08 — Complete Database Architecture Audit

> **Phase 0 update · 2026-12-27** — The original environment below is not a connection instruction. Historical example credentials have been removed. [Three restored sets](phase0/DATABASE.md) supersede the earlier no-backup assumption. All failed CHECKDB. The LOG database supplied is `SRO_VT_LOG`; do not infer aliases for missing targets. [Eleven script comparisons](phase0/database/script-review.csv); none applied.

**Verification Status:**
- **Source-Verified:** Every ODBC connection, table registration, direct query, and stored procedure call across all C++ sources + all 6 SQL scripts in `sql/`.
- **Live SQL Server (`127.0.0.1`, [historical example credentials removed]):** **BLOCKED** — No SQL Server is running on `127.0.0.1:1433` in this Linux sandbox, and no `.bak`/`.mdf`/`.ldf` files exist in the repository (`README.md`). Live schema metadata (indexes, non-code-referenced triggers, SQL Agent jobs) is documented as **BLOCKED** in `32-UNKNOWN-AND-BLOCKED.md`.

## 1. Logical Databases (vSRO 1.188)

| Logical DB | Consumers | ODBC Pooling | Source-Verified Scope |
|---|---|---|---|
| **Certification DB** | `CertificationServer` (`CertDB.cpp`) | 30 conns | 9 tables (`Module`, `Content`, `Division`, `Farm`, `FarmContent`, `Shard`, `ServerMachine`, `ServerBody`, `ServerCord`) |
| **Account DB (`SRO_VT_ACCOUNT`)** | `CertificationServer`, `GlobalManager`, `GatewayServer` | Global: 4, Gateway: 30 | Accounts (`TB_User`), `_CertifyUser`, `_GetSilkDataForGameServer`, `_SecurityDescription*`, `_Notice`, `_Punishment`, `_BlockedUser`, `sr_member1`, `_WriteOutResetPlayTime`, IPBlock, CAS |
| **Shard DB (`SRO_VT_SHARD`)** | `SR_ShardManager`, `SR_GameServer` | `CShardDB` (`CTableKeeper` + `CDBQuery`) | 114 ref tables + 59 instance tables + 78 ShardManager & 69 GameServer SQL bindings |
| **ShardLog DB (`SRO_VT_SHARDLOG`)** | `SR_ShardManager`, `SR_GameServer` | `CShardDB::m_pLogSession` | `_LogSchedule`, item/char/event/audit logs |

## 2. Repository SQL Hotfix Scripts (`sql/`)

| Script | Target DB | Object Fixed | Root Cause |
|---|---|---|---|
| `SQL-001_shard_ExistsServiceOffRentItem.sql` | Shard | `_ExistsServiceOffRentItem` | Shipped in Account DB instead of Shard DB |
| `SQL-002_account_WriteOutResetPlayTime.sql` | Account | `_WriteOutResetPlayTime` | Missing initial row (`LatestResetTime = 1`) |
| `SQL-003_account_sr_member1.sql` | Account | `sr_member1` (View) | Required by `_RegisterPunishment` / `_UpdatePunishment` |
| `SQL-005_shard_SMC_EDIT_TRIJOB.sql` | Shard | `_SMC_EDIT_TRIJOB` | Fixes `SELECT @CharID = CharID` so SMC Trijob edits succeed |
| `SQL-007_shard_ClearCOSInvItems.sql` | Shard | `_ClearCOSInvItems` | Adds `SET NOCOUNT ON` to stop ODBC `SQL_NO_DATA` logout |
| `SQL-008_shard_DeleteGPHistory.sql` | Shard | `_DeleteGPHistory` | Widens `@CurCount` from `TINYINT` to `INT` (>255 GP rows) |

## 3. Data Mutability vs Runtime Semantics

- **Restart-Required (Cached at Boot):** All `_Ref*` / `Tab_Ref*` tables loaded into `CReferenceData`.
- **Live Server-Synchronized:** Shard Name/MaxUser (`0x7010` → Cert `0x6310`), Security Groups/Permissions (`Security` → `0x3306`), Schedules (`SR_Scheduler` → `0x7203`), Launcher Notices (`0x7206`–`0x7209` + `0x7202`), Punishments, IP Blocks, Online Character/Item/Trijob edits via `SR_UserEdit` (`0x7203`). Never directly UPDATE `_Char`/`_Items` for online players.
