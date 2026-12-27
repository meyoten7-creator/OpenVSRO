# Flow 01 — Client Login, Authentication & World Entry

> **Phase 0 update · 2026-12-27** — [CHAR-005](../phase0/OWNERSHIP.md) binds a pending load to one main-task lobby entry before character creation. Canceled completions cannot take over the replacement entry. The later save and transfer flow still needs separate verification. This diagram is historical, not a live trace.

```mermaid
sequenceDiagram
    participant C as sro_client.exe (CClientNet)
    participant GW as GatewayServer (CGatewayMainProcess)
    participant AccDB as SRO_VT_ACCOUNT
    participant Ag as AgentServer (CAgentMainProcess)
    participant Sh as SR_ShardManager (CMainProcess)
    participant GS as SR_GameServer (CLobby / CGObjPC)

    C->>GW: 0x5000 Handshake + 0x2001 "SR_Client" + 0x6100 PatchCheck
    GW-->>C: 0xA100 Patch OK + 0xA101 ShardList
    C->>GW: 0x6102 Login (ID, PW, ShardID)
    GW->>AccDB: EXEC _CertifyUser (CertifyUserKey)
    AccDB-->>GW: JID, SecPrimary, SecContent, BlockStatus
    opt IBUVEnabled != 0
        GW-->>C: 0x2322 Captcha (ImageTrans.dll)
        C->>GW: 0x6323 Captcha Answer
    end
    GW-->>C: 0xA102 Login Token + AgentServer IP:Port
    C->>Ag: Connect + 0x6103 Auth Token
    Ag->>Sh: Verify Session & Fetch Char List (0x7007)
    Sh-->>C: 0xB007 Character List (_Char)
    C->>Ag: 0x7001 Select Character
    Ag->>Sh: Load Char, Items, Skills, COS, Quests (CShardDB)
    Sh->>GS: Prepare World Entry (GAME_USER_INFO: dwAgentServerSession + dwClientID)
    GS-->>C: 0x3013 CharData + 0x30C8 Restored COS (CGItemCOSSummoner::RefreshEngagedCOS)
    C->>GS: 0x70EA Event Guide -> 0xB0EA Ack
```
