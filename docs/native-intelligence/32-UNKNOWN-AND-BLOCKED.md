# 32 — Unknown, Unverified, and Environment-Blocked Items

> **Phase 0 update · 2026-12-27** — Read the table below as a historical snapshot, not connection or test instructions. Historical example credentials have been removed. BLK-01: [isolated restores and metadata review](phase0/DATABASE.md) performed; nine consistency errors, missing Certification and jobs, real farm still blocked. BLK-02/03: [Windows build and acceptance](TEST-REPORT.md) not run; [shard editing](22-SMC-INTEGRATION-MATRIX.md) fails static comparison, do not try live writes. Linux server build passed. BLK-04: [resource inventory](phase0/RESOURCES.md) found no PK2. Additional blockers: unverified save completion, controller exclusivity, real-client side-icon reproduction and [GM result handling](phase0/GM.md).

> **Policy**: Zero fabricated runtime facts. Every item that could not be observed directly in this Linux x86_64 sandbox is explicitly documented here with exact root cause and reproducible Windows verification steps.

---

## 1. Environment Blockers (`BLOCKED`)

| ID | Blocked Capability | Exact Root Cause in Sandbox | How to Complete on Target Windows Host |
|---|---|---|---|
| **BLK-01** | **Live SQL Server Schema & Stored Procedure Inspection** (`127.0.0.1:1433`, [historical example credentials removed]) | Sandbox runs Linux x86_64 with no SQL Server listening on TCP `1433` (`ss -tlnp` empty), no `sqlcmd`/ODBC SQL Server driver installed, and no `.bak`/`.mdf` files inside the repository. | Run the SQL inspection queries in `10-DATABASE-INVENTORY.md` against `SRO_VT_ACCOUNT`, `SRO_VT_SHARD`, `SRO_VT_SHARDLOG`, and `Certification` on the Windows SQL Server host to reconcile live `sys.tables`, `sys.columns`, `sys.procedures`, `sys.triggers`, and `sys.indexes` against our source-extracted schema in `11-DATABASE-SCHEMA-AND-PROCS.md`. |
| **BLK-02** | **Native Windows Compilation of `smc.exe` & `SMPlugins\*.dll`** | OpenVSRO targets Visual Studio 2026 MSVC v145 x64 C++20 (`/MT`) + Windows SDK (`cl.exe`, `rc.exe`, `link.exe`). No MSVC toolchain, Windows SDK, or Wine is present in this Linux container (`docs/LINUX.md` confirms servers & SMC do not build on Linux). | Open a Windows x64 developer prompt in repo root and run `build.cmd smc_all` (or open `OpenVSRO.sln` -> build `SMC` and plugin projects). |
| **BLK-03** | **Live SMC-to-GlobalManager / ShardManager Runtime Verification** | Requires compiled `smc.exe` + live `Certification`, `GlobalManager`, `MachineManager`, `SR_ShardManager`, `SR_GameServer`, and SQL Server. | Launch the OpenVSRO server farm, configure `ServiceManager.cfg`, run `build\bin\smc.exe 1`, log in with an admin account, and verify: (a) auto-plugin load into sidebar, (b) live KPI updates on `0xB204`, (c) `Ping All (0x7005)`, `Poll Machines (0x7009)`, `Query Shards (0x7012)`, (d) Launch/Stop/Service controls, (e) Shard mode/rename/MaxUser (`0x7010`/`0x7011`), (f) Broadcast notice (`0x7203->0x4004`), and (g) Audit TSV export. |
| **BLK-04** | **Binary Media/PK2 & Prebuilt Binary Internals (`33` files)** | Repository contains 33 binary assets (icons, `.lib`/`.bin`/images/test fixtures recorded in `inventory/binaries.json` with SHA-256 and magic headers) and does not bundle the full commercial Silkroad `.pk2` (`Media.pk2`, `Data.pk2`, `Map.pk2`, `Music.pk2`, `Particles.pk2`). | Inspect `.pk2` contents directly from your runtime client installation alongside `09-CLIENT-UI-AND-RESOURCES.md` and `23-CLIENT-UI-AND-RESOURCE-STYLE.md`. |

---

## 2. Source-Verified vs. Runtime-Unverified Distinction

- **Source-Verified**: All `5,217` repository files, all C++ server/client/SMC classes, all `461` named opcodes, all `16` SMC plugins, all `114` `RefRecords` + `59` `InstanceRecords` + `123+` stored procedure names referenced in C++ ODBC calls, and all `6` SQL scripts in `repo/sql/`.
- **Runtime-Unverified (`UNVERIFIED` until BLK-01..03 execute on Windows)**:
  - Exact SQL Server column data types, nullability, default constraints, foreign keys, non-clustered indexes, and internal T-SQL bodies of stored procedures/triggers not present in `repo/sql/`.
  - Live PDH counter mapping of `SM_MACHINE_STATUS::adw[0..7]` on a specific Windows Server locale (currently rendered in `Machines Telemetry` using the first four `adw[0..3]` figures returned by `MachineManager` `0xB009`).
  - Live DPI scaling visual polish on >100% Windows High-DPI displays (all fonts use ClearType `Segoe UI` / `Consolas` and resizable `WM_SIZE` layout, ready for runtime visual verification).
