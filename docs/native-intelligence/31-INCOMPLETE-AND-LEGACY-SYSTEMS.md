# 31 — Incomplete, Disabled, Legacy & Open Systems Audit

> **Phase 0 update · 2026-12-27** — Item 3 below is obsolete for the nine Linux servers: [native build and regressions passed](TEST-REPORT.md). That does not include Wine, a Windows UI, SMC or the game client. Item 7 is not a verified Windows result in this review.

**Evidence Basis:** Direct inspection of `docs/MODERNIZE.md`, `docs/LINUX.md`, `docs/VSRO-Code-Fixes.md`, `sql/README.md`, and source files.

1. **XTrap Anti-Cheat (`AgentServer/XTrap*`):** Legacy 32-bit `XTrap4Server.dll` cannot load in 64-bit `AgentServer.exe`; server logs a refusal and runs without XTrap (`AGENT_XTRAP_DETECTION_OFF=1` also available).
2. **External Billing DLLs (`GlobalManager/Billing/BaseBillingMgr.*`):** Legacy 32-bit publisher billing DLLs cannot load in 64-bit `GlobalManager.exe`; falls back to built-in dummy billing.
3. **Linux Native Port (`docs/LINUX.md`):** Not yet compilable on Linux (`BSNet` uses Asio, but completion-port message loops, MSVC SEH `/EHa`, `<windows.h>` types, Win32 threading, and ODBC `SQLWCHAR` require porting).
4. **Tomb of Qin-Shi Dungeon Monster Return-Home Assert:** `CRefBlock::GetPortalPoints` asserts on cell `541` of `485` (`docs/MODERNIZE.md`).
5. **Client Zero-SP Skill Crash:** Skills with `m_nReq_Sp == 0` trigger crash in native skill window (`docs/MODERNIZE.md`).
6. **Untested Complex Gameplay Suites:** Fortress War, Job Caravans, Guild Functions, and Quests are source-compiled but lack automated scripts in `tests/` (`docs/MODERNIZE.md`).
7. **Original SMC `SMC.rc` Dead Menus & Manual Plugin Load:** `&View (-1)` and `&Help (-1)` were non-functional stubs, and plugins required manually clicking `LoadPlugins` — **both fixed in our native SMC transformation**.
