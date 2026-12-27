# 17 — Dedicated AI, NPC, Monster & Spawn Systems Audit

> **Phase 0 update · 2026-12-27** — The following monster systems are not a server-owned player. [Reference checks](phase0/DATABASE.md#graph-and-exceptions) found 2,407 unmatched nest rows; region-specific impact is unverified. See [the controller boundary](phase0/OWNERSHIP.md) before attempting `AI-003`.

```mermaid
flowchart TB
    DB["Tab_RefHive / Tab_RefNest / Tab_RefTactics"] --> Hive["CAIHive"]
    Hive --> Nest["CAINest"]
    Nest --> Squad["CAISquad / CAISquadManager"]
    Squad --> Mob["CGObjMob"]
    Mob --> Tactics["CAITactics + AITactics_ExtRoutine"]
    Tactics --> FSM["CAIStateManager -> CAIState (BATTLE / PICKITEM / CUSTOM)"]
    FSM --> Nav["CAINavDataManager + NavMesh_new (CNavMesh / CRefBlock)"]
    FSM --> Skill["CAISkill"]
    FSM --> Time["CAITimeManager + CAIMsg"]
```

## Complete Verified AI Files (32)
- `SilkroadOnline/Server/SR_GameServer/AIFactoryObj.cpp`
- `SilkroadOnline/Server/SR_GameServer/AIFactoryObj.h`
- `SilkroadOnline/Server/SR_GameServer/AIHive.cpp`
- `SilkroadOnline/Server/SR_GameServer/AIHive.h`
- `SilkroadOnline/Server/SR_GameServer/AIMsg.cpp`
- `SilkroadOnline/Server/SR_GameServer/AIMsg.h`
- `SilkroadOnline/Server/SR_GameServer/AINavDataManager.cpp`
- `SilkroadOnline/Server/SR_GameServer/AINavDataManager.h`
- `SilkroadOnline/Server/SR_GameServer/AINest.cpp`
- `SilkroadOnline/Server/SR_GameServer/AINest.h`
- `SilkroadOnline/Server/SR_GameServer/AISTATE_CUSTOM_SPAWN_SUMMON_SHYTAN.cpp`
- `SilkroadOnline/Server/SR_GameServer/AISTATE_CUSTOM_SPAWN_SUMMON_SHYTAN.h`
- `SilkroadOnline/Server/SR_GameServer/AISkill.cpp`
- `SilkroadOnline/Server/SR_GameServer/AISkill.h`
- `SilkroadOnline/Server/SR_GameServer/AISquad.cpp`
- `SilkroadOnline/Server/SR_GameServer/AISquad.h`
- `SilkroadOnline/Server/SR_GameServer/AISquadManager.cpp`
- `SilkroadOnline/Server/SR_GameServer/AISquadManager.h`
- `SilkroadOnline/Server/SR_GameServer/AIState.cpp`
- `SilkroadOnline/Server/SR_GameServer/AIState.h`
- `SilkroadOnline/Server/SR_GameServer/AIStateManager.cpp`
- `SilkroadOnline/Server/SR_GameServer/AIStateManager.h`
- `SilkroadOnline/Server/SR_GameServer/AIState_BATTLE.cpp`
- `SilkroadOnline/Server/SR_GameServer/AIState_BATTLE.h`
- `SilkroadOnline/Server/SR_GameServer/AIState_PICKITEM.cpp`
- `SilkroadOnline/Server/SR_GameServer/AIState_PICKITEM.h`
- `SilkroadOnline/Server/SR_GameServer/AITactics.cpp`
- `SilkroadOnline/Server/SR_GameServer/AITactics.h`
- `SilkroadOnline/Server/SR_GameServer/AITactics_ExtRoutine.cpp`
- `SilkroadOnline/Server/SR_GameServer/AITactics_ExtRoutine.h`
- `SilkroadOnline/Server/SR_GameServer/AITimeManager.cpp`
- `SilkroadOnline/Server/SR_GameServer/AITimeManager.h`

- **NPC Interaction:** `CGObjNPC` tracks interacting players via `CGObjRelationMgr::m_Publisher` (`CPublisher::m_setObservers`) checked by `CGObjPC::FindInteractionNPC` (`docs/VSRO-Code-Fixes.md`).
- **Tactics Pool:** Hotfix documented in `docs/hotfixes/ai-tactics-pool-full.md`.
- **Extension Pattern:** Derive `CAIState` (see `AISTATE_CUSTOM_SPAWN_SUMMON_SHYTAN`), register via `CAIFactoryObj` / `CAIStateManager`, bind in `Tab_RefTactics`.
