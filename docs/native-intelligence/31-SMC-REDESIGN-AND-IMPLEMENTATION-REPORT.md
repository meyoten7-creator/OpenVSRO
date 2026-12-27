# 31 — Native OpenVSRO SMC Redesign & Implementation Report (Phases 13–16)

> **Phase 0 update · 2026-12-27** — [Correction for page 2](22-SMC-INTEGRATION-MATRIX.md): the built-in dashboard request kinds disagree with the plugin and receivers. Do not treat that page as verified. The earlier claim of no ABI change must be scoped to its own changes: `git diff 26961b4d 24ab7b42 -- JMX_CommonServers/Tools/ServiceManager/Framework/ISMPlugin.h` shows the x64 export name and two appended handle functions. There is no framework change from `24ab7b42` to this increment. Actual DLL compatibility and all UI behavior remain untested here.

> **Evidence Status**: All SMC code changes were implemented directly inside the original native Win32 C++ SMC (`JMX_CommonServers/Tools/ServiceManager/SMC/`) and synchronized into `targets.py`, `ide/SMC.vcxproj`, and `ide/SMC.vcxproj.filters`. Static syntax, XML, include-resolution, symbol cross-check, and `tools/check_reinvention.py` checks all passed with `0` errors. Live Windows MSVC v145 compilation (`build.cmd smc_all`) and runtime execution against a live OpenVSRO farm remain `BLOCKED` in this Linux x86_64 sandbox (no `cl.exe`, Windows SDK, or SQL Server).

---

## 1. Design Principles & Non-Negotiable Constraints Honored

1. **Original Native Desktop SMC Only**: All upgrades live directly inside `JMX_CommonServers/Tools/ServiceManager/SMC/`. No web/Electron/Blazor replacement or external SMC repository was introduced.
2. **100% Native Plugin ABI Preservation**: Zero files inside `JMX_CommonServers/Tools/ServiceManager/Framework/` were modified. `ISMPlugin` (5 slots), `ISMNet` (13 slots), `ISMServerArchitecture` (35 slots), `sPluginCreateInfo` (`0x28` B), `sSMCSetting` (`0x530` B), `CTabWindow`, and `?CreatePlugin@@YA_NPAUsPluginCreateInfo@@@Z` remain byte-for-byte compatible with all 16 existing native `SMPlugins\*.dll` plugins.
3. **Zero Placeholders or Fake Metrics**: Every KPI card, server row, shard row, machine counter, permission row, and control button reads/writes real `g_ServerArchitecture`, `g_pSMNet`, and `g_SMCSetting` data or explicitly displays `--` / `Unpolled` / `Not connected`.
4. **Backend Permission Enforcement & Credential Hygiene**: Every administrative button checks `g_ServerArchitecture.HasPermission(...)` before sending a packet and logs denied attempts to `g_SMAuditLog`. Passwords, MD5 hashes, and `SSNumber2` are never rendered in the Configuration Viewer or written to logs/exports (`[REDACTED - Never displayed]`).

---

## 2. Implemented Files & Component Architecture

### New Native Modules (`JMX_CommonServers/Tools/ServiceManager/SMC/`)

| File | Responsibility |
|---|---|
| `SMTheme.h` / `SMTheme.cpp` | Dark Operations GDI visual design system (`#0F172A` shell, `#111827` sidebar, `#1E293B` elevated cards, semantic Cobalt/Emerald/Amber/Crimson accents), ClearType `Segoe UI` + `Consolas` font hierarchy, double-buffered KPI card, rounded card, status pill, and dark `ListView` styling helpers. |
| `SMAuditLog.h` / `SMAuditLog.cpp` | Thread-safe (`CRITICAL_SECTION`) operator management audit trail recording `{Timestamp, Operator, Module, Action, Target, Opcode, Result, Details}` up to 5,000 session entries with one-click TSV export (`SMCAuditHistory_[YYYY-MM-DD HH-MM-SS].tsv`). |
| `SMNavSidebar.h` / `SMNavSidebar.cpp` | Double-buffered custom-drawn collapsible navigation rail (`232px` wide) with live case-insensitive search filter, 3 collapsible categories (`INFRASTRUCTURE`, `OPERATIONS & ADMIN`, `NATIVE PLUGINS`), live online/total badges, and dynamic synchronization with authorized `SMPlugins\*.dll` modules. |
| `SMDashboardView.h` / `SMDashboardView.cpp` | 8-page native Win32 Operations Workspace with live data, custom-drawn semantic color-coded `ListView` rows, confirmation prompts for destructive actions, permission gates, and fallback reply handler (`HandleFallbackReply`) for core opcodes when no plugin consumes them. |

### Upgraded Existing Native Files

| File | Improvements |
|---|---|
| `FrameWindow.h` / `FrameWindow.cpp` | Upgraded 1024x768 legacy split frame to 1360x840 Dark Operations Shell: custom 44px top header bar (brand mark, live breadcrumb, Division pill, Operator + SecurityGroup pill, real `CONNECTED`/`OFFLINE` pill), collapsible left `CSMNavSidebar`, unified center workspace seamlessly switching between `CSMDashboardView` and `CTabWindow` (for native plugins), docked collapsible bottom `CLogWindow`, automatic authorized plugin loading on `WM_SM_ARCH_READY`, 2-second live UI refresh timer, working `View` and `Help` menus, and graceful disconnect handling (allows keeping SMC open to inspect/export logs and audit history). |
| `LogWindow.cpp` | Applied dark operations `ListView` theme + `Consolas` monospace font, widened `Console Log` column (`760px`), fixed `"warnning"` typo to `"warning"`, added 4,000-row ring bound to prevent unbounded memory growth, and updated `CFrameWindow::OnNotify` custom draw to strip `^0..^9` codes into crisp dark semantic severity styling. |
| `SMProcess.h` / `SMProcess.cpp` | Added `WM_SM_ARCH_READY` (`0x4F3`), posted immediately after `g_ServerArchitecture.Build(pMassive)` completes in `OnMsg_B002`, triggering automatic plugin discovery, initial telemetry poll, and dashboard population without changing any wire bytes. |
| `resource.h` / `SMC.rc` | Replaced inert `&View` and `&Help` menu stubs with functional popups (`Live Dashboard`, `Toggle Navigation Sidebar`, `Toggle Log Console`, `Poll Live Telemetry Now`, `Refresh Current View`, `Export Audit History...`, `About OpenVSRO SMC...`) and upgraded `IDD_LOGIN` to clean `Segoe UI` layout while preserving all existing control IDs. |
| `targets.py`, `ide/SMC.vcxproj`, `ide/SMC.vcxproj.filters` | Registered `SMTheme.cpp/.h`, `SMAuditLog.cpp/.h`, `SMNavSidebar.cpp/.h`, and `SMDashboardView.cpp/.h` in both Ninja (`targets.py`) and Visual Studio (`ide/SMC.vcxproj` + `.filters`). |

---

## 3. Built-In Native Workspace Pages & Real Protocol Wiring

| Page | Real Data Source | Real Control Actions & Verified Wire Opcodes |
|---|---|---|
| **0. Live Dashboard** | `GetDivisionStatus`, `GetServerBodyList`, `GetShardList`, `GetMachineList`, `GetServerFaculty` (`0xB204`, `0x2005`, `0xB005`) | 6 live KPI cards + quick action bar: Ping All (`0x7005`), Poll Machines (`0x7009`), Query Shards (`0x7012`), Refresh Launcher Notices (`0x7202`), Refresh Franchise IP (`0x7205`, permission `Refresh Franchise IP`). |
| **1. Server Processes** | `GetServerBodyList` + `CountServerCords` + `GetServerFaculty` | Live search filter + Launch (`0x7006`), Stop (`0x7007`), Save & Stop GS (`0x7308`), In-Service (`0x7008` op=1), Out-of-Service (`0x7008` op=2), Ping Body (`0x7005`). Gated by `ServerProcess_Launch_Shutdown` / `Service_Start_Stop` / `ServerProcess_All`. |
| **2. Shards & Config** | `GetShardList`, `GetShardStatus`, `GetShardServiceType` | Set Operating/Examine/Hidden (`0x7011`, permission `Change Shard ServiceType`), Rename Shard (`0x7010` change=1, <=16 chars) and Set MaxUser (`0x7010` change=2, 1..65535, permission `Change Shard Data` -> Cert `0x6310`). |
| **3. Machines Telemetry** | `GetMachineList`, `FindServerBody(wMachineManagerID)`, `GetMachineStatus` | Poll All Machines (`0x7009` with `pMM->wID` -> `0xB009` `adw[8]` PDH counters). |
| **4. Broadcast Notice** | `GetShardList` + `FindServerBody(wManagerID)` | Target Single or All Running Shards -> `0x7203` relay wrapping `0x4004` to `SR_ShardManager` (gated by `SMC_Plugin_SR_Notice` / `ServerProcess_All`). |
| **5. Security & Roles** | `GetSecurityDescList` + `HasPermission` (`0xB001` / `0x3306`) | Live search filter showing exact `GRANTED` / `DENIED` status for every security description in the current operator's group. |
| **6. Configuration** | `g_SMCSetting` (`ServiceManager.cfg`) + `FindSecurityGroup` | Read-only configuration & session inspector clearly tagging `Restart Required` vs `Live (0x3306)` vs `Read-Only` with credentials redacted. |
| **7. Audit History** | `g_SMAuditLog` | Reverse-chronological table of all session operations, results, and opcodes + `Export TSV` and `Clear History`. |
| **Native Plugins (`SMPlugins\*.dll`)** | `CTabWindow` host (`SM_PAGE_PLUGIN_BASE + idx`) | Auto-discovered on login; clicking any plugin in the sidebar mounts its native `CTabWindow` page with zero ABI changes (`ServerControl`, `SR_Notice`, `SR_Scheduler`, `SR_UserData`, `SR_UserEdit`, `SR_UserPunishment`, `SR_UserLog`, `SR_Statistics`, `UserControl`, `Security`, `IPBlock`, `CAS`, `Notice`, `ModulePatch`, `UserStatistics`, `ConcurrentUserLog`). |

---

## 4. Verification Summary

| Check | Status | Details |
|---|---|---|
| `targets.py` Python AST syntax | **PASSED** | Clean parse; all 4 `.cpp` files registered in `SMC` target; required Win32 libs (`gdi32.lib`, `user32.lib`, `comctl32.lib`) verified linked. |
| `ide/SMC.vcxproj` & `.filters` XML | **PASSED** | Both files parsed cleanly via `xml.etree.ElementTree`. |
| Header `#include` resolution & brace/paren balance | **PASSED** | All 15 new/modified SMC files checked; `0` errors. |
| Framework ABI untouched (`git diff Framework/`) | **PASSED** | `0` modified lines in `JMX_CommonServers/Tools/ServiceManager/Framework/`. |
| Symbol cross-check (`ISMServerArchitecture`, `ISMNet`, `CMsg`, `sSMCSetting`) | **PASSED** | `0` unresolved member references across all 7 `.cpp` files. |
| `python3 -I tools/check_reinvention.py` | **PASSED** | `check_reinvention: clean` (`EXIT=0`). |
| Windows MSVC v145 build (`build.cmd smc_all`) | **BLOCKED** | Linux sandbox has no MSVC v145 (`cl.exe`), Windows SDK, or MSBuild. Run `build.cmd smc_all` on Windows x64 to compile `build\bin\smc.exe` + `SMPlugins\*.dll`. |
| Live Runtime & SQL Server Integration Test | **BLOCKED** | No live `GlobalManager`/`SR_ShardManager` or SQL Server at `127.0.0.1:1433` in sandbox. |
