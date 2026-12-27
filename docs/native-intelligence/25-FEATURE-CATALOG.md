# 25 — Project-Wide Verified Feature Catalog

> **Phase 0 update · 2026-12-27** — The 40 original IDs below are preserved. For current status and new review units use the [delivery matrix](FEATURE-DELIVERY-MATRIX.md), derived from the [impact records](phase0/features/impact.csv). `CHAR-005` is implemented but awaits full login acceptance. `QA-001` passes only as a diagnostic. `GM-001`, `CFG-001` and `DATA-001` have specific failures. Historical “implemented” labels are not integration results.

Every feature below is grounded in verified source files, classes, packets, and database objects.

| Feature ID | Domain | Feature Name | Status | Primary Source Evidence | DB Objects | Packets | SMC Support |
|---|---|---|---|---|---|---|---|
| `CORE-001` | Core | Unified ServerFramework (`CServerApp`) | Implemented | `JMX_ServerFramework/ServerFramework/ServerApp.cpp` | — | `0x2001`..`0x200C` | Full (`ServerControl`) |
| `CORE-002` | Core | Console / `NO_UI=1` Server Mode | Implemented | `ServerFramework/ServerConsole.cpp` | — | Local stdin/stdout | N/A |
| `CORE-003` | Core | Asio-Backed `BSNet` Engine + Blowfish/DH | Implemented | `JMX_Library/BSNet/NetEngine.cpp`, `NetSocket.cpp` | — | `0x5000`/`0x9000` | N/A |
| `CORE-004` | Core | ODBC Connection Pooling & `CDBTable` | Implemented | `JMX_Library/BSLib/DB/Database.cpp` | All 4 DBs | — | Indirect |
| `CORE-005` | Core | Crash Minidump & Kestrel Intake | Implemented | `JMX_Library/BSLib/BSDebug.cpp`, `CrashDump.cpp` | — | HTTP POST | N/A |
| `CORE-006` | Core | `NewSchedule` 10-Rule Event Scheduler | Implemented | `JMX_Library/BSLib/NewSchedule/Schedule.cpp` | `_Schedule`, `_RefScheduleDefine`, `_LogSchedule` | `0x4019`–`0x4020` | Full (`SR_Scheduler`) |
| `SERVER-001` | Server | Certification Topology & Billing HTTP | Implemented | `JMX_CommonServers/CertificationServer/CertDB.cpp` | 9 Cert tables, `_GetSilkDataForGameServer` | `0x6003`, `0x6310` | Live Shard Update |
| `SERVER-002` | Server | GlobalManager Division Coordination | Implemented | `JMX_CommonServers/GlobalManager/` | 42 Account DB objs | `0x7001`–`0x7308` | Full Core SMC |
| `SERVER-003` | Server | MachineManager Process & PDH Telemetry | Implemented | `JMX_CommonServers/MachineManager/PerfCounter.cpp` | — | `0x7006`, `0x7007`, `0x7009` | Full (`ServerControl` + Dashboard) |
| `SERVER-004` | Server | GatewayServer Login & IBUV Captcha | Implemented | `JMX_CommonServers/GatewayServer/CertifyDB.cpp`, `IBUVProcess.cpp` | `_CertifyUser`, `TB_User` | `0x6100`–`0x6103` | Service Mode |
| `SERVER-005` | Server | DownloadServer Patch Streaming | Implemented | `JMX_CommonServers/DownloadServer/` | — | Patch chunk stream | `ModulePatch.dll` |
| `SERVER-006` | Server | AgentServer Client Proxy & Region Handoff | Implemented | `JMX_CommonServers/AgentServer/` | — | All C2S/S2C world | Service Mode |
| `SERVER-007` | Server | AgentServer XTrap Anti-Cheat | Disabled/Legacy (32-bit DLL) | `AgentServer/XTrap*` | — | XTrap challenge | Compile flag |
| `SERVER-008` | Server | GlobalManager External Billing DLLs | Disabled/Legacy (32-bit DLL) | `GlobalManager/Billing/BaseBillingMgr.*` | — | Built-in dummy | — |
| `CHAR-001` | Gameplay | Character Creation, Selection & Deletion | Implemented | `SR_ShardManager/MainProcess.cpp`, `SR_GameServer/Lobby.cpp` | `_Char`, `_DeletedChar`, `_CharNameList` | `0x7007`/`0xB007` | `SR_UserData`, `SR_UserEdit` |
| `CHAR-002` | Gameplay | Movement, Navigation & Teleportation | Implemented | `SR_GameServer/Object/GObjPC.cpp`, `NavMesh_new/` | `_RefTeleport`, `_RefTeleLink` | `0x7021`, `0x705A` | `SR_UserEdit` Position |
| `CHAR-003` | Gameplay | Stats, Experience, Leveling & Titles | Implemented | `SR_GameServer/GObjChar.cpp`, `GObjPC.cpp` | `_Char`, `_RefLevel` | `0x3056`, `0x3013` | `SR_UserEdit` |
| `CHAR-004` | Gameplay | Event Guide Mask Tracking | Implemented | `SR_GameServer/Object/GObjPC_MsgHandler.cpp` | `_CharQuest` (`QEVENT_GUIDE`) | `0x70EA`/`0xB0EA` | — |
| `ITEM-001` | Gameplay | Inventory, Equipment, Chest & Item Pool | Implemented | `SR_GameServer/GItem*.cpp`, `CStorage` | `_Items`, `_Inventory`, `_Chest`, `_ItemPool` | `0x7034`/`0xB034` | `SR_UserData`, `SR_UserEdit` |
| `ITEM-002` | Gameplay | Alchemy, OptLevel & Magic Parameters | Implemented | `SR_GameServer/GAlchemy*.cpp` | `_Items`, `_RefMagicOpt*`, `_BindingOptionWithItem` | `0x7150`/`0xB150` | `SR_UserEdit` |
| `ITEM-003` | Gameplay | Rental Items & Expiration Check | Implemented | `ServerCommon/ShardDB.cpp`, `sql/SQL-001` | `_RentItemInfo`, `_RefRentItem` | `0x30C8` | GM `DropRentItem` |
| `ITEM-004` | Gameplay | Magic Cube Storage | Implemented | `SR_GameServer/GMagicCubeStorageOP.cpp` | `_InventoryForMagicCube` | Cube opcodes | — |
| `ITEM-005` | Gameplay | COS Pets & Transport Summoning | Implemented | `SR_GameServer/GItemCOSSummoner.cpp`, `GObjCOS.cpp` | `_CharCOS`, `_InvCOS`, `_EquipInvCOS` | `0x30C8` | `SR_UserData` |
| `COMBAT-001` | Gameplay | Physical/Magical Combat & Damage Calc | Implemented | `SR_GameServer/GObjChar.cpp`, `tests/GameMath.cpp` | `_RefObjChar`, `_RefSkill` | `0x7074`/`0xB074` | — |
| `COMBAT-002` | Gameplay | Skills, Masteries, Buffs & Parasites | Implemented | `SR_GameServer/skill/`, `CSkillManager` | `_CharSkill`, `_CharSkillMastery`, `_TimedJob` | `0x70A1`, `0xB0BD` | `SR_UserData`, `SR_UserEdit` |
| `AI-001` | AI/World | Hive / Nest / Squad Monster Spawning | Implemented | `SR_GameServer/AIHive.cpp`, `AINest.cpp`, `AISquad.cpp` | `Tab_RefHive`, `Tab_RefNest`, `Tab_RefTactics` | `0x3015` Spawn | — |
| `AI-002` | AI/World | Monster FSM (`BATTLE`, `PICKITEM`, Custom Bosses) | Implemented | `SR_GameServer/AIState*.cpp`, `AITactics.cpp` | `Tab_RefTactics` | World sync | — |
| `NPC-001` | NPC/Shop | NPC Observer Interaction & Shops | Implemented | `SR_GameServer/GObjNPC.cpp`, `StorageOp_BuyItem` | `_RefShop*`, `_RefPackageItem`, `_ShopItemStockQuantity` | `0x7045`, `0x7034` | — |
| `QUEST-001` | Quest | Native C++ Quest Engine (349 Files) | Implemented | `SR_GameServer/Quest/*` | `_CharQuest`, `_RefQuest*` | `0x70D8`–`0x70DF` | GM Quest Cmds 27–30 |
| `EVENT-001` | Event | Lua 5.1 Event Scripts (`CNormalEvent`) | Implemented | `SR_GameServer/Quest/NormalEvent.*`, `ScriptState.cpp` | `_Schedule` | Event Daemon | `SR_Scheduler.dll`, GM 21/22 |
| `EVENT-002` | Event | Battle Arena (Point / Flag / Occupy) | Implemented | `SR_GameServer/BattleArenaInfo*.cpp` | `_RefEventZone`, `_Schedule` | Arena opcodes | `SR_Scheduler.dll` |
| `EVENT-003` | Event | Siege Fortress War | Implemented (No scripted test) | `SR_GameServer/SiegeFortress*.cpp` | `_SiegeFortress*`, `_RefSiegeFortress*` | Fortress opcodes | `SR_Scheduler.dll`, GM 32 |
| `SOCIAL-001` | Social | Party, Guild, Union, Academy, Friends, Memo | Implemented | `SR_ShardManager/GuildManager.*`, `SR_GameServer/` | `_Guild*`, `_AlliedClans`, `_TrainingCamp`, `_Friend`, `_Memo` | `0x7060`–`0x70F9` | `SR_UserData`, `SR_UserEdit` |
| `ECON-001` | Economy | Open Market (Consignment) | Implemented | `SR_GameServer/OpenMarketMgr.cpp` | `_OpenMarket` | `0x750E`/`0xB50E` | — |
| `ECON-002` | Economy | Trijob Trade (Trader/Hunter/Thief) | Implemented | `SR_GameServer/`, `sql/SQL-005` | `_CharTrijob`, `_TrijobRewards`, `_TradeBagInventory` | Job opcodes | `SR_UserEdit` (`_SMC_EDIT_TRIJOB`) |
| `ECON-003` | Economy | Player Exchange & Stalls | Implemented | `SR_GameServer/GExchange*`, `GStall*` | `_Items` | `0x7081`, `0x70B1` | — |
| `GM-001` | Admin | 35 Native In-Game GM Commands | Implemented | `GObjPC_MsgHandler_SpecialCommand.cpp`, `CIFConsole.cpp` | `_SecurityDescriptionGroupAssign`, `_PrivilegedIP` | `0x7010`/`0xB010` | Security Plugin |
| `CLIENT-001` | Client | DirectX 9 Renderer, Landscape & PK2 VFS | Implemented | `SilkroadOnline/Client/`, `GFXFileManager/` | PK2 archives (53 readers) | All C2S/S2C | `ModulePatch.dll` |
| `CLIENT-002` | Client | Native UI Framework (`CGWndBase`, 423 Classes) | Implemented | `SilkroadOnline/Client/client/IF*.cpp`, `NIF*.cpp` | `resinfo/if*.txt` | All UI flows | — |
| `SMC-001` | SMC | Native Win32 Console Shell + 16 Plugins | Implemented & Upgraded | `JMX_CommonServers/Tools/ServiceManager/` | Account + Shard + Cert DBs (via servers) | `0x7001`..`0x7308`, `0x7203` | Core Deliverable |
