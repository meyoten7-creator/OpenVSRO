# 26 — Complete Feature Dependency Matrix & Client Capability Matrix

> **Phase 0 update · 2026-12-27** — [Dependencies per ID](phase0/features/impact.csv) are checked for cycles and missing IDs. The next chain is `CHAR-001` + `CORE-004` → `CHAR-005` → `CHAR-006` → `CHAR-007`; `AI-003` also needs `ITEM-001`. `OFF-001` needs `AI-003`, `AI-006` and `AI-007`. These edges do not waive clean data, assets and acceptance gates. See [load ownership](phase0/OWNERSHIP.md) and [ordered work](phase0/features/README.md). `GFXFileManager.dll` is built separately, not linked into the client as a pack reader implementation.

## 1. End-to-End Feature Dependency Matrix

| Feature | Client | Server | DB | SP | Trigger | Packet | UI | Resource | Config | AI | Scheduler | SMC | Runtime | Persistence |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Login & Captcha (`SERVER-004`) | Required | Required (GW/Global) | Required (`TB_User`) | Required (`_CertifyUser`) | Optional | Required (`0x6100`–`0x6103`) | Required (`CIFLogin`) | Required | Required (`IBUVEnabled`, `CertifyUserKey`) | N/A | N/A | Existing | Live | Account DB |
| Character Select/Enter (`CHAR-001`) | Required | Required (Agent/Shard/GS) | Required (`_Char`) | Required | Optional | Required (`0x7007`/`0x3013`) | Required | Required | Optional | N/A | N/A | Existing (`SR_UserData/Edit`) | Live | Shard DB |
| NPC Buy/Sell (`NPC-001`) | Required | Required (GS/Shard) | Required (`_RefShop*`) | Required | N/A | Required (`0x7045`/`0x7034`) | Required (`CIFShop`) | Required | N/A | N/A | N/A | N/A | Live | Shard DB |
| Combat & Skills (`COMBAT-001/002`) | Required | Required (GS) | Required (`_RefSkill`, `_CharSkill`) | Required | N/A | Required (`0x7074`/`0x70A1`) | Required (`CIFSkill`) | Required | N/A | Required | N/A | Existing (`SR_UserEdit`) | Live | Shard DB |
| Monster Spawns & AI (`AI-001/002`) | Required | Required (GS) | Required (`Tab_RefHive/Nest/Tactics`) | Optional | N/A | Required (`0x3015`) | Optional | Required (`.nvm`, `.bsr`) | N/A | Required | Optional | N/A | Live | Boot-cached |
| Quests & Lua Events (`QUEST-001`/`EVENT-001`) | Required | Required (GS/Shard) | Required (`_CharQuest`, `_RefQuest`) | Required | N/A | Required (`0x70D8`–`0x70DF`) | Required (`CIFQuest`) | Required | Optional | Optional | Required (`NewSchedule`) | Existing (`SR_Scheduler`) | Live (`reload` console) | Shard DB |
| Open Market (`ECON-001`) | Required | Required (GS/Shard) | Required (`_OpenMarket`) | Required | N/A | Required (`0x750E`/`0xB50E`) | Required (`CIFOpenMarket`) | Required | N/A | N/A | Optional | N/A | Live | Shard DB |
| Siege Fortress (`EVENT-003`) | Required | Required (GS/Shard) | Required (`_SiegeFortress*`) | Required | N/A | Required | Required | Required | Required (`_RefGame_World_Config`) | Required | Required | Existing (`SR_Scheduler`) | Live | Shard DB |
| Battle Arena (`EVENT-002`) | Required | Required (GS/Shard) | Required (`_RefEventZone`) | Optional | N/A | Required | Required | Required | N/A | Optional | Required | Existing (`SR_Scheduler`) | Live | Shard DB |
| COS Pets & Mounts (`ITEM-005`) | Required | Required (GS/Shard) | Required (`_CharCOS`, `_InvCOS`) | Required (`_ClearCOSInvItems`) | N/A | Required (`0x30C8`) | Required (`CIFCOSWindow`) | Required | N/A | Required | N/A | Existing (`SR_UserData`) | Live | Shard DB |
| GM Commands (`GM-001`) | Required | Required (GS/Shard) | Required (`_SecurityDescription*`) | Optional | N/A | Required (`0x7010`/`0xB010`) | Required (`CIFConsole`) | Optional (`gmwpfort.dat`) | Required (`_PrivilegedIP`) | Optional | Optional | Existing (`Security`) | Live | ShardLog |
| SMC Infrastructure Control (`SMC-001`) | N/A | Required (Global/Machine/Cert/Shard) | Required (`Certification`, Account, Shard) | Required | N/A | Required (`0x7001`–`0x7308`, `0x7203`) | Required (`smc.exe` + 16 DLLs) | Required (`SMC.rc`) | Required (`ServiceManager.cfg`) | N/A | Existing | Core | Live | Cert/Acc/Shard DB |

## 2. Native Client vs External DevKit Distinction

OpenVSRO contains the **full original native Silkroad vSRO 1.188 client source** (`SilkroadOnline/Client/client/`, 2,272 files) — NOT a proxy DLL or external DevKit hook. Every UI class (`CGWndBase`, `CIF*`, `CNIF*`), packet handler (`CClientNet`), and PK2 reader (`GFXFileManager.dll`) is compiled directly into `sro_client.exe`.
