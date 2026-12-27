# 00 — OpenVSRO Native Intelligence Audit & SMC Transformation Status

## Phase 0 update · 2026-12-27 UTC

**Not signed off.** This section takes precedence over the frozen phase tracker below. The older “complete” labels are historical, not release gates. [Handover](phase0/HANDOVER.md) · [Delivery matrix](FEATURE-DELIVERY-MATRIX.md) · [Tests](TEST-REPORT.md) · [Source-only review](../../releases/1.188-phase0.1/README.md)

| Scope | Reconciliation |
|---|---|
| Snapshot | `git ls-tree -r --name-only` at `26961b4db2bb0a8138cecf08b323c6314a7ff912`: 5,217 paths and six `sql/*.sql`. At the linked `master` base `24ab7b42`: 5,335 and eleven. `git diff --name-status 26961b4d 24ab7b42`: 118 added, 138 modified. Both snapshots date to Dec 27; **use commits, not report dates**. No claim of a fresh whole-tree manual review. |
| Working baseline | `47fe999f` had 5,334 tracked paths and no root instruction file. The linked base added only `AGENT.md`. Native increment `54496e65` has 5,337 tracked paths, before adding reports. [Rescan](phase0/source/comparison.json): no input or resource changes; 4,161 → 4,163 indexed non-vendor C/C++ files and 888 → 904 DB API token matches, all 16 additions in tests. Historical exports use baseline line numbers. |
| Inventory | [Prior opcode extraction](inventory/opcodes_gm_smc.json) has 461 grouped keys with 614 entries, 35 GM cases, 151 console entries and 17 plugin directories including Common, not 17 plugin targets. This is **not** a count of validated messages or authorized actions. [Current GM trace](phase0/GM.md) and [SMC correction](22-SMC-INTEGRATION-MATRIX.md) supersede two positive claims. |
| DB | Historic 114/59 counts are lexical lists, not restored tables. The [source index](phase0/source/db/record-slots.csv) finds 183 record macros, 212 registrations across modes (149 reference / 58 instance / 5 log; 123 / 54 / 5 distinct registered record classes). Do not equate registrations to rows in SQL metadata. [Restored audit](phase0/DATABASE.md): 264 tables, 433 procedures, 20 other modules. **All three CHECKDB runs failed**. No repair or script applied; no Certification or instance-wide jobs supplied. |
| Runtime | Nine Linux server executables built; two GS-linked regressions passed. No Windows build, real SMC, client render, farm or autonomous gameplay result. `CHAR-005` is a tested local load guard; `QA-001` is only a diagnostic. All in-world acceptance is outstanding. |
| Open work | [Database](phase0/DATABASE.md), [resources](phase0/RESOURCES.md), [ownership](phase0/OWNERSHIP.md), [research](phase0/references/README.md) and [blockers](32-UNKNOWN-AND-BLOCKED.md). No individual ID is promoted by domain coverage. |

**Path corrections.** There are 56 pre-increment files under this documentation tree. For the actual numbering see [architecture](02-PROJECT-ARCHITECTURE.md), [build](03-BUILD-AND-TOOLCHAIN.md), [servers](05-SERVER-ARCHITECTURE.md), [client](06-CLIENT-ARCHITECTURE.md), database reports 08–11, network/packet reports 12–13 and [flows](28-GAMEPLAY-FLOW-INDEX.md). SMC integration is [22](22-SMC-INTEGRATION-MATRIX.md), not 27. [27](27-NATIVE-EXTENSION-POINTS.md) is extension points, [30](30-LIVE-CONFIGURATION-CAPABILITIES.md) is live configuration. Both [31 legacy](31-INCOMPLETE-AND-LEGACY-SYSTEMS.md) and [31 redesign](31-SMC-REDESIGN-AND-IMPLEMENTATION-REPORT.md) exist. The feature and matrices subfolders were pointers, not standalone inventories. No parallel renumbering.

## Original tracker · `26961b4d` reference

> **Last Updated**: 2026-12-27 (All 16 Phases Complete within Sandbox Capabilities; Windows MSVC Build & Live SQL Server Verification Explicitly Tagged `BLOCKED`)  
> **Repository**: OpenVSRO (vSRO 1.188) — Git Commit `26961b4d`  
> **Total Inventory**: `5,217` non-`.git` files (`4,338` first-party, `879` third-party, `33` binaries), `132` subdirectories (`133` directory entries including root).

---

## Master Phase Tracker (Phases 1–16)

| Phase | Scope | Status | Primary Persisted Artifacts |
|---|---|---|---|
| **Phase 1** | Environment Check, Full Recursive Discovery & Classification | **COMPLETE** | `01-EXECUTIVE-SUMMARY.md`, `02-REPOSITORY-INVENTORY.md`, `inventory/{files.json,files.csv,directories.json,binaries.json,summary.json}` |
| **Phase 2** | Build System, Toolchain, Targets & Shared Frameworks | **COMPLETE** | `03-BUILD-AND-TOOLCHAIN.md`, `04-SOLUTION-AND-PROJECTS.md`, `05-SYSTEM-ARCHITECTURE.md` |
| **Phase 3** | Server-Side Complete Audit (Common Servers, GS, ShardManager, ServerCommon) | **COMPLETE** | `06-SERVER-SUBSYSTEMS.md`, `07-NETWORK-AND-PACKETS.md`, `server/README.md`, `inventory/server_handlers.json` |
| **Phase 4** | Client-Side Complete Audit (Engine, UI, Media/Data Readers, Shaders, Resources) | **COMPLETE** | `08-CLIENT-SUBSYSTEMS.md`, `09-CLIENT-UI-AND-RESOURCES.md`, `client/README.md` |
| **Phase 5** | Database Audit (Source ODBC/SP Extraction + SQL Scripts; Live SQL Server `BLOCKED`) | **COMPLETE (Live DB `BLOCKED`)** | `10-DATABASE-INVENTORY.md`, `11-DATABASE-SCHEMA-AND-PROCS.md`, `12-CODE-TO-DATABASE-MAP.md`, `database/SQL-SCRIPTS-AUDIT.md` |
| **Phase 6** | Gameplay Systems, Mechanics & End-to-End Execution Flows | **COMPLETE** | `13-GAMEPLAY-SYSTEMS-CATALOG.md`, `14-END-TO-END-FLOWS.md`, `15-CHARACTER-AND-COMBAT.md`, `16-ITEMS-ECONOMY-AND-CRAFTING.md`, `flows/{01,02,05}-*.md`, `systems/README.md` |
| **Phase 7** | AI, Monsters, NPCs, Spawns, Quests & World Events | **COMPLETE** | `17-AI-NPC-AND-WORLD-SYSTEMS.md` |
| **Phase 8** | GM Console, Commands, Permissions & Admin Infrastructure | **COMPLETE** | `18-GM-CONSOLE-AND-COMMANDS.md`, `inventory/opcodes_gm_smc.json` |
| **Phase 9** | Original Native SMC Complete Audit (Core, Framework, 16 Plugins, Protocols) | **COMPLETE** | `19-ORIGINAL-SMC-AUDIT.md`, `20-SMC-PROTOCOL-AND-INTEGRATION.md`, `smc/README.md`, `inventory/smc_gm_audit.json` |
| **Phase 10** | Native Coding Standards & Resource Style Guides (C++, DB, Client UI) | **COMPLETE** | `21-NATIVE-CPP-CODING-STYLE.md`, `22-NATIVE-DB-CODING-STYLE.md`, `23-CLIENT-UI-AND-RESOURCE-STYLE.md`, `24-CONFIG-AND-ASSET-STANDARDS.md` |
| **Phase 11** | Complete Feature Catalog, Dependency Matrix & SMC Integration Matrix | **COMPLETE** | `25-FEATURE-CATALOG.md`, `26-DEPENDENCY-MATRIX.md`, `27-SMC-INTEGRATION-MATRIX.md`, `features/README.md`, `matrices/README.md` |
| **Phase 12** | Native Extension Points, Feature Blueprints & Implementation Guidelines | **COMPLETE** | `28-NATIVE-EXTENSION-POINTS.md`, `29-FUTURE-FEATURE-BLUEPRINTS.md`, `33-IMPLEMENTATION-GUIDELINES.md` |
| **Phase 13** | Native SMC Redesign Architecture Plan | **COMPLETE** | `30-SMC-REDESIGN-ARCHITECTURE.md` |
| **Phase 14** | Native SMC Implementation (Dark Operations Shell, Sidebar, 8 Live Pages, Audit Log) | **COMPLETE** | `JMX_CommonServers/Tools/ServiceManager/SMC/{SMTheme,SMAuditLog,SMNavSidebar,SMDashboardView}.{h,cpp}`, upgraded `FrameWindow`, `LogWindow`, `SMProcess`, `resource.h`, `SMC.rc`, `targets.py`, `ide/SMC.vcxproj*` |
| **Phase 15** | Build, Static Verification & Integration Validation | **PARTIAL (`BLOCKED` on MSVC/Live Farm)** | Static checks (`targets.py` AST, `SMC.vcxproj*` XML, include/brace check, symbol cross-check, `tools/check_reinvention.py`, Framework ABI diff) **PASSED (0 errors)**. Windows `build.cmd smc_all` and live runtime tests **BLOCKED** in Linux sandbox. |
| **Phase 16** | Final Documentation Reconciliation & Audit Sign-off | **COMPLETE** | `00-AUDIT-STATUS.md`, `31-SMC-REDESIGN-AND-IMPLEMENTATION-REPORT.md`, `32-UNKNOWN-AND-BLOCKED.md` |

---

## Key Verified Metrics

- **Repository Files**: `5,217` total (`4,338` first-party, `879` third-party, `33` binary artifacts with SHA-256 & file magic recorded in `inventory/binaries.json`).
- **Source-Extracted Game & Server Artifacts**:
  - `461` named opcodes audited (`inventory/opcodes_gm_smc.json`).
  - `114` `RefRecords` tables + `59` `InstanceRecords` tables + `123+` stored procedures extracted from C++ ODBC calls + `6` SQL fix scripts in `repo/sql/`.
  - `53` client `Data/` binary/text readers, `423` client UI classes (`CIF*`), `433` `SR_GameServer` classes, `349` quest Lua/C++ files, `35` GM server command handlers, and `16` native SMC plugin DLLs audited.
- **Native SMC Upgrade**:
  - `4` new native C++ modules (`SMTheme`, `SMAuditLog`, `SMNavSidebar`, `SMDashboardView`) + `7` upgraded existing files (`FrameWindow.h/.cpp`, `LogWindow.cpp`, `SMProcess.h/.cpp`, `resource.h`, `SMC.rc`) + `3` build files synchronized (`targets.py`, `ide/SMC.vcxproj`, `ide/SMC.vcxproj.filters`).
  - `0` breaking changes to `Tools/ServiceManager/Framework/` plugin ABI.
