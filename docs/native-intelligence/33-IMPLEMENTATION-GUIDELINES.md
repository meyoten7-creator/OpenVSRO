# 33 — Mandatory Future Development Contract & Implementation Guidelines

> **Phase 0 update · 2026-12-27** — Use the [review and operator guide](../../releases/1.188-phase0.1/README.md), [impact record requirements](phase0/features/README.md) and [exact test commands](TEST-REPORT.md). Supply explicit changed C++ files to the reinvention checker. A static match or a management acknowledgement alone is not an acceptance test.

Every future OpenVSRO developer or coding agent MUST execute this checklist before writing code:

1. Read `00-AUDIT-STATUS.md`, `04-NATIVE-CODING-STYLE.md`, `10-DATABASE-CODING-STYLE.md`, and the domain document (`05`, `06`, `12`, `14`, `15`, `17`, `19`, `27`, `29`).
2. Identify the closest existing native feature in `25-FEATURE-CATALOG.md` and trace its real source files.
3. Preserve vSRO 1.188 compatibility: zero unverified packet changes, keep `BS_WIRE_ASSERT` on wire/DB structs, never break `ISMPlugin`/`ISMNet`/`ISMServerArchitecture`/`sSMCSetting` ABI.
4. Keep 64-bit pointer discipline (`DWORD_PTR`/`INT_PTR`, zero `C4302`/`C4311`/`C4312`), use `PoolStl.h` in client code, and run `python -I tools/check_reinvention.py`.
5. Register new `.cpp` files in `targets.py` and run `python tools/gen_ide_projects.py` to keep `OpenVSRO.sln` and `ide/*.vcxproj` synchronized.
6. For any new manageable system, expose real server-validated control in `smc.exe` or a native `SMPlugins/*.dll` with backend authorization and `CAuditLog` recording.
7. Validate on Windows with `build.cmd WIRE_CHECK=1`, `tools/check_packets.py`, `tools/check_layouts.py`, `build.cmd NO_UI=1` + `tools/check_imports.py`, and `tests/run_servers.py`.
