# 18 — GM Console & Native Administrative Commands Audit

> **Phase 0 update · 2026-12-27** — [Trace of command 7](phase0/GM.md) supersedes the generic claims below. `OnGMCommandReq` checks command-source permission via `CGMLevelManager` (level 5 for this operation). A local success string or server ACK does not prove a ground drop or direct inventory grant. No live command or fix here.

**Evidence Basis:** Direct inspection of `SilkroadOnline/Server/SR_GameServer/Object/GObjPC_MsgHandler_SpecialCommand.cpp` (opcode `0x7010` / reply `0xB010`) and `SilkroadOnline/Client/client/CIFConsole.cpp` (`Shift+~` GM console, waypoint completion `Setting\gmwpfort.dat`, F1 command list).

## 1. Execution Flow & Permission Gate

1. **Client:** GM opens `CIFConsole` (`SilkroadOnline/Client/client/CIFConsole.cpp`), enters command text, client parses arguments and serializes `0x7010 {WORD wCommand, ...}` to AgentServer → `SR_GameServer`.
2. **Server Authorization:** `CGObjPC::OnSpecialCommand` checks account `sec_content` / GM privilege flags (`_SecurityDescriptionGroupAssign` + `_PrivilegedIP`; see `docs/MODERNIZE.md`). Unauthorized players are rejected/logged.
3. **Dispatch:** Switches on `wCommand` (`case 1`..`case 55`), executes in-memory or ShardManager-relayed (`0x74B0`/`0x74D0`) operation, writes GM audit log (`szLog`), replies `0xB010`.

## 2. Complete Server-Side GM Command Catalog (35 Verified Command Cases)

| Command ID (`wCommand`) | Server Handler Location | Verified Implementation Context | Status |
|---|---|---|---|
| `1` | `GObjPC_MsgHandler_SpecialCommand.cpp:590` | `{ ;  // FindPlayer: the name; the region name and the position of the player. ;  std::string strName; ;  *pMsg >> strName; ;  CGOb` | Source-Verified (Operational) |
| `2` | `GObjPC_MsgHandler_SpecialCommand.cpp:625` | `ReturnToTown(0); ;  WriteResult(pAck, 1, wCommand); ;  if (GMFormat(szLog, GM_LOG_SIZE, "MoveToTown: %s", GetCharName())) ;  BSAss` | Source-Verified (Operational) |
| `3` | `GObjPC_MsgHandler_SpecialCommand.cpp:631` | `{ ;  std::string strName; ;  *pMsg >> strName; ;  CGObjPC* pTarget = GetSingleton_CGame()->FindPCByName(strName.c_str()); ;  if (p` | Source-Verified (Operational) |
| `4` | `GObjPC_MsgHandler_SpecialCommand.cpp:651` | `{ ;  // ShowMeStatistics: the players of the game, the other characters, 0 items. ;  DWORD dwPCs = (DWORD)GetSingleton_CGame()->m_` | Source-Verified (Operational) |
| `5` | `GObjPC_MsgHandler_SpecialCommand.cpp:666` | `{ ;  // ShowMeCharData: nothing is written when the player is not here. ;  std::string strName; ;  *pMsg >> strName; ;  CGObjPC* p` | Source-Verified (Operational) |
| `6` | `GObjPC_MsgHandler_SpecialCommand.cpp:694` | `GMSummonMonster(pMsg, this, pAck, wCommand, szLog, &cchLog, 0); ;  break; ;  case 7: ;  { ;  // DropItem: {RefItemID, count}. ;  D` | Source-Verified (Operational) |
| `7` | `GObjPC_MsgHandler_SpecialCommand.cpp:697` | `{ ;  // DropItem: {RefItemID, count}. ;  DWORD dwRefItemID = pMsg->ReadForwardOnly<DWORD>(); ;  BYTE byCount = pMsg->ReadForwardOn` | Source-Verified (Operational) |
| `8` | `GObjPC_MsgHandler_SpecialCommand.cpp:719` | `{ ;  // MoveToPlayer: the GM moves to the player of the name. ;  std::string strName; ;  *pMsg >> strName; ;  CGObjPC* pTarget = G` | Source-Verified (Operational) |
| `10` | `GObjPC_MsgHandler_SpecialCommand.cpp:751` | `{ ;  // SetGameTime: the hour goes to the shard manager. ;  BYTE byHour = pMsg->ReadForwardOnly<BYTE>(); ;  CMsg* pRelay = NewGMRe` | Source-Verified (Operational) |
| `12` | `GObjPC_MsgHandler_SpecialCommand.cpp:763` | `GMSummonMonster(pMsg, this, pAck, wCommand, szLog, &cchLog, 1); ;  break; ;  case 13: ;  { ;  // BanPlayer: the player of the name` | Source-Verified (Operational) |
| `13` | `GObjPC_MsgHandler_SpecialCommand.cpp:766` | `{ ;  // BanPlayer: the player of the name is disconnected (reason 4). ;  std::string strName; ;  *pMsg >> strName; ;  CGObjPC* pTa` | Source-Verified (Operational) |
| `14` | `GObjPC_MsgHandler_SpecialCommand.cpp:785` | `case 15: ;  GMSetBodyMode(this, pAck, wCommand, szLog, &cchLog); ;  break; ;  case 16: ;  { ;  // MoveTo: {region, position, world` | Source-Verified (Operational) |
| `15` | `GObjPC_MsgHandler_SpecialCommand.cpp:786` | `GMSetBodyMode(this, pAck, wCommand, szLog, &cchLog); ;  break; ;  case 16: ;  { ;  // MoveTo: {region, position, world}. ;  WORD w` | Source-Verified (Operational) |
| `16` | `GObjPC_MsgHandler_SpecialCommand.cpp:789` | `{ ;  // MoveTo: {region, position, world}. ;  WORD wRegion; ;  GM_POS pos; ;  WORD wWorld; ;  *pMsg >> wRegion;` | Source-Verified (Operational) |
| `17` | `GObjPC_MsgHandler_SpecialCommand.cpp:820` | `{ ;  // Recall User: {name (1 .. 19 characters), [region, position, world]}: the GM's place ;  // (or the one of the request) goes` | Source-Verified (Operational) |
| `18` | `GObjPC_MsgHandler_SpecialCommand.cpp:853` | `{ ;  // Recall Guild: the guild of the name is recalled to the GM's place by the shard ;  // manager. ;  std::string strName; ;  *` | Source-Verified (Operational) |
| `19` | `GObjPC_MsgHandler_SpecialCommand.cpp:885` | `{ ;  // {world, instance}: instance 0 creates an instance world of the GM, another one is ;  // entered. ;  WORD wWorld = pMsg->Re` | Source-Verified (Operational) |
| `20` | `GObjPC_MsgHandler_SpecialCommand.cpp:907` | `{ ;  // KillMob: {game ID, BYTE}: a monster dies at once (BYTE set) or takes its HP from the ;  // GM. ;  DWORD dwGameID = pMsg->R` | Source-Verified (Operational) |
| `21` | `GObjPC_MsgHandler_SpecialCommand.cpp:931` | `{ ;  // A job of the event daemon from the request. ;  ED_Job* pJob = new ED_Job; ;  BOOL bRegistered = FALSE; ;  if (pJob->Read(p` | Source-Verified (Operational) |
| `22` | `GObjPC_MsgHandler_SpecialCommand.cpp:955` | `{ ;  std::string strName; ;  *pMsg >> strName; ;  GetSingleton_CEventDaemonMgr()->UnregisterJob(strName); ;  GMFormat(szLog, GM_LO` | Source-Verified (Operational) |
| `25` | `GObjPC_MsgHandler_SpecialCommand.cpp:964` | `case 26: ;  GMWho(pMsg, pAck, wCommand, szLog, &cchLog); ;  break; ;  case 27: ;  case 28: ;  case 29:` | Source-Verified (Operational) |
| `26` | `GObjPC_MsgHandler_SpecialCommand.cpp:965` | `GMWho(pMsg, pAck, wCommand, szLog, &cchLog); ;  break; ;  case 27: ;  case 28: ;  case 29: ;  case 30:` | Source-Verified (Operational) |
| `27` | `GObjPC_MsgHandler_SpecialCommand.cpp:968` | `case 28: ;  case 29: ;  case 30: ;  GMQuestCommand(this, pMsg, pAck, s_aQuestCommand[wCommand - 27]); ;  break; ;  case 31:` | Source-Verified (Operational) |
| `28` | `GObjPC_MsgHandler_SpecialCommand.cpp:969` | `case 29: ;  case 30: ;  GMQuestCommand(this, pMsg, pAck, s_aQuestCommand[wCommand - 27]); ;  break; ;  case 31: ;  if (!GMMoveToNP` | Source-Verified (Operational) |
| `29` | `GObjPC_MsgHandler_SpecialCommand.cpp:970` | `case 30: ;  GMQuestCommand(this, pMsg, pAck, s_aQuestCommand[wCommand - 27]); ;  break; ;  case 31: ;  if (!GMMoveToNPC(pMsg, pAck` | Source-Verified (Operational) |
| `30` | `GObjPC_MsgHandler_SpecialCommand.cpp:971` | `GMQuestCommand(this, pMsg, pAck, s_aQuestCommand[wCommand - 27]); ;  break; ;  case 31: ;  if (!GMMoveToNPC(pMsg, pAck, this, wCom` | Source-Verified (Operational) |
| `31` | `GObjPC_MsgHandler_SpecialCommand.cpp:974` | `if (!GMMoveToNPC(pMsg, pAck, this, wCommand, &bAnswer)) ;  return; ;  nEnd = GM_END_CHECK; ;  break; ;  case 32: ;  {` | Source-Verified (Operational) |
| `32` | `GObjPC_MsgHandler_SpecialCommand.cpp:979` | `{ ;  // The jobs 10, 11, 12 and 21 of the siege fortress manager. ;  BYTE byKind = pMsg->ReadForwardOnly<BYTE>(); ;  WriteResult(p` | Source-Verified (Operational) |
| `33` | `GObjPC_MsgHandler_SpecialCommand.cpp:986` | `{ ;  BYTE byValue = pMsg->ReadForwardOnly<BYTE>(); ;  CMsg* pRelay = NewGMRelay(this, wCommand); ;  pRelay->WriteBytes(&byValue, 1` | Source-Verified (Operational) |
| `38` | `GObjPC_MsgHandler_SpecialCommand.cpp:995` | `{ ;  // DropRentItem: {rent code, count}: the item of the rent code (the hash map +0xB0C of ;  // the reference data) is dropped w` | Source-Verified (Operational) |
| `42` | `GObjPC_MsgHandler_SpecialCommand.cpp:1027` | `GMSend34BB(pAck, wCommand, 0); ;  break; ;  case 43: ;  GMSend34BB(pAck, wCommand, 1); ;  break; ;  case 48:` | Source-Verified (Operational) |
| `43` | `GObjPC_MsgHandler_SpecialCommand.cpp:1030` | `GMSend34BB(pAck, wCommand, 1); ;  break; ;  case 48: ;  { ;  // 0x74B0 {3, DWORD of the BYTE} to the shard manager. ;  BYTE byValu` | Source-Verified (Operational) |
| `48` | `GObjPC_MsgHandler_SpecialCommand.cpp:1033` | `{ ;  // 0x74B0 {3, DWORD of the BYTE} to the shard manager. ;  BYTE byValue = 0; ;  *pMsg >> byValue; ;  DWORD dwValue = byValue; ` | Source-Verified (Operational) |
| `50` | `GObjPC_MsgHandler_SpecialCommand.cpp:1048` | `{ ;  // {kind, mode below 4, [BYTE for the kinds 6 / 7]}: 0x74D0 {3, kind, ...} to the shard ;  // manager; kind 6 adds the party ` | Source-Verified (Operational) |
| `55` | `GObjPC_MsgHandler_SpecialCommand.cpp:1103` | `{ ;  // {name}: sub_5F9A20 of the game world manager with the GM's world and JID. ;  std::string strName; ;  *pMsg >> strName; ;  ` | Source-Verified (Operational) |
