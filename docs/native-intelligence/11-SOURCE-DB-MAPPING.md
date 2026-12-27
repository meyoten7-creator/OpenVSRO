# 11 — Complete Source-to-Database Integration Matrix

> **Phase 0 update · 2026-12-27** — Use the [indexed registrations, slot references and SQL dependency graph](phase0/DATABASE.md#graph-and-exceptions) alongside this historical table. Name matches are not confirmed calls. `SQL-001` has no matching target in the supplied SHARD set.

**Total Extracted Bindings:** 204

| Calling Process / Module | Source Evidence | Target Database | SQL Object | Kind | Verification |
|---|---|---|---|---|---|
| `GatewayServer` | `JMX_CommonServers/GatewayServer/CertifyDB.cpp:141` | `SRO_VT_ACCOUNT` | `_CertifyTB_User` | SP | Source-verified ODBC call |
| `GatewayServer` | `JMX_CommonServers/GatewayServer/CertifyDB.cpp:510` | `SRO_VT_ACCOUNT` | `_CertifyTB_User_Portal` | SP | Source-verified ODBC call |
| `GatewayServer` | `JMX_CommonServers/GatewayServer/CertifyDB.cpp:18` | `SRO_VT_ACCOUNT` | `_CertifyUser` | SP | Source-verified ODBC call |
| `GatewayServer` | `JMX_CommonServers/GatewayServer/CertifyDB.cpp:391` | `SRO_VT_ACCOUNT` | `_CertifyUser_SU` | SP | Source-verified ODBC call |
| `GatewayServer` | `JMX_CommonServers/GatewayServer/ArticleManager.cpp:85` | `SRO_VT_ACCOUNT` | `_GetArticleData` | SP | Source-verified ODBC call |
| `GatewayServer` | `JMX_CommonServers/GatewayServer/CertifyDB.cpp:457` | `SRO_VT_ACCOUNT` | `_GetUserSecurityGroup` | SP | Source-verified ODBC call |
| `GatewayServer` | `JMX_CommonServers/GatewayServer/CertifyDB.cpp:104` | `SRO_VT_ACCOUNT` | `_QueryBlockGuide` | SP | Source-verified ODBC call |
| `GatewayServer` | `JMX_CommonServers/GatewayServer/GatewayServer.cpp:332` | `SRO_VT_ACCOUNT` | `_ModuleVersion` | TBL | Source-verified ODBC call |
| `GatewayServer` | `JMX_CommonServers/GatewayServer/GatewayServer.cpp:345` | `SRO_VT_ACCOUNT` | `_ModuleVersionFile` | TBL | Source-verified ODBC call |
| `GatewayServer` | `JMX_CommonServers/GatewayServer/GatewayServer.cpp:372` | `SRO_VT_ACCOUNT` | `_PrivilegedIP` | TBL | Source-verified ODBC call |
| `GatewayServer` | `JMX_CommonServers/GatewayServer/ShardConditionManager.cpp:220` | `SRO_VT_ACCOUNT` | `_ShardService` | TBL | Source-verified ODBC call |
| `GlobalManager` | `JMX_CommonServers/GlobalManager/ServiceManagerJobs.cpp:1623` | `SRO_VT_ACCOUNT` | `_AddArticleData` | SP | Source-verified ODBC call |
| `GlobalManager` | `JMX_CommonServers/GlobalManager/GlobalManagerJobs.cpp:535` | `SRO_VT_ACCOUNT` | `_AddCurrentUserCount` | SP | Source-verified ODBC call |
| `GlobalManager` | `JMX_CommonServers/GlobalManager/GlobalManagerJobs.cpp:695` | `SRO_VT_ACCOUNT` | `_AddLoginHistory` | SP | Source-verified ODBC call |
| `GlobalManager` | `JMX_CommonServers/GlobalManager/ServiceManagerAccount.cpp:594` | `SRO_VT_ACCOUNT` | `_AddUser` | SP | Source-verified ODBC call |
| `GlobalManager` | `JMX_CommonServers/GlobalManager/ServiceManagerAccount.cpp:150` | `SRO_VT_ACCOUNT` | `_CertifyUser` | SP | Source-verified ODBC call |
| `GlobalManager` | `JMX_CommonServers/GlobalManager/ServiceManagerAccount.cpp:143` | `SRO_VT_ACCOUNT` | `_CertifyUser_For_SMC` | SP | Source-verified ODBC call |
| `GlobalManager` | `JMX_CommonServers/GlobalManager/GlobalManagerJobs.cpp:156` | `SRO_VT_ACCOUNT` | `_CheckCharName` | SP | Source-verified ODBC call |
| `GlobalManager` | `JMX_CommonServers/GlobalManager/ServiceManagerJobs.cpp:1628` | `SRO_VT_ACCOUNT` | `_DeleteArticleData` | SP | Source-verified ODBC call |
| `GlobalManager` | `JMX_CommonServers/GlobalManager/ServiceManagerAccount.cpp:610` | `SRO_VT_ACCOUNT` | `_DeleteUser` | SP | Source-verified ODBC call |
| `GlobalManager` | `JMX_CommonServers/GlobalManager/ServiceManagerAccount.cpp:626` | `SRO_VT_ACCOUNT` | `_EditUser` | SP | Source-verified ODBC call |
| `GlobalManager` | `JMX_CommonServers/GlobalManager/ServiceManagerJobs.cpp:1724` | `SRO_VT_ACCOUNT` | `_GetConcurrentUserLog` | SP | Source-verified ODBC call |
| `GlobalManager` | `JMX_CommonServers/GlobalManager/ServiceManagerJobs.cpp:1080` | `SRO_VT_ACCOUNT` | `_GetSMLog` | SP | Source-verified ODBC call |
| `GlobalManager` | `JMX_CommonServers/GlobalManager/GlobalManagerSlave.cpp:454` | `SRO_VT_ACCOUNT` | `_GetSilkHistory` | SP | Source-verified ODBC call |
| `GlobalManager` | `JMX_CommonServers/GlobalManager/ServiceManagerJobs.cpp:1185` | `SRO_VT_ACCOUNT` | `_GetUserInfo` | SP | Source-verified ODBC call |
| `GlobalManager` | `JMX_CommonServers/GlobalManager/ServiceManagerJobs.cpp:1174` | `SRO_VT_ACCOUNT` | `_GetUserJID` | SP | Source-verified ODBC call |
| `GlobalManager` | `JMX_CommonServers/GlobalManager/GlobalManagerSlave.cpp:368` | `SRO_VT_ACCOUNT` | `_IPStatistics` | SP | Source-verified ODBC call |
| `GlobalManager` | `JMX_CommonServers/GlobalManager/GlobalManagerJobs.cpp:443` | `SRO_VT_ACCOUNT` | `_ManageShardCharName` | SP | Source-verified ODBC call |
| `GlobalManager` | `JMX_CommonServers/GlobalManager/PunishmentMgr.cpp:146` | `SRO_VT_ACCOUNT` | `_QueryActivePunishmet` | SP | Source-verified ODBC call |
| `GlobalManager` | `JMX_CommonServers/GlobalManager/ServiceManagerJobs.cpp:1410` | `SRO_VT_ACCOUNT` | `_QueryCharOwnedUser` | SP | Source-verified ODBC call |
| `GlobalManager` | `JMX_CommonServers/GlobalManager/ServiceManagerJobs.cpp:1005` | `SRO_VT_ACCOUNT` | `_QueryUser` | SP | Source-verified ODBC call |
| `GlobalManager` | `JMX_CommonServers/GlobalManager/ServiceManagerJobs.cpp:1452` | `SRO_VT_ACCOUNT` | `_QueryUserByUserID` | SP | Source-verified ODBC call |
| `GlobalManager` | `JMX_CommonServers/GlobalManager/ServiceManagerJobs.cpp:1353` | `SRO_VT_ACCOUNT` | `_RegisterAutomatedPunishment` | SP | Source-verified ODBC call |
| `GlobalManager` | `JMX_CommonServers/GlobalManager/ServiceManagerJobs.cpp:1260` | `SRO_VT_ACCOUNT` | `_RegisterPunishment` | SP | Source-verified ODBC call |
| `GlobalManager` | `JMX_CommonServers/GlobalManager/ServiceManagerJobs.cpp:1631` | `SRO_VT_ACCOUNT` | `_UpdateArticleData` | SP | Source-verified ODBC call |
| `GlobalManager` | `JMX_CommonServers/GlobalManager/ServiceManagerJobs.cpp:1285` | `SRO_VT_ACCOUNT` | `_UpdatePunishment` | SP | Source-verified ODBC call |
| `GlobalManager` | `JMX_CommonServers/GlobalManager/ServiceManagerJobs.cpp:1128` | `SRO_VT_ACCOUNT` | `_ViewContentUser` | SP | Source-verified ODBC call |
| `GlobalManager` | `JMX_CommonServers/GlobalManager/GlobalManagerJobs.cpp:250` | `SRO_VT_ACCOUNT` | `SK_SilkChange_BY_Web` | TBL | Source-verified ODBC call |
| `GlobalManager` | `JMX_CommonServers/GlobalManager/ContentUser.cpp:618` | `SRO_VT_ACCOUNT` | `SK_gamebang_ip` | TBL | Source-verified ODBC call |
| `GlobalManager` | `JMX_CommonServers/GlobalManager/GlobalManagerJobs.cpp:587` | `SRO_VT_ACCOUNT` | `TB_USER` | TBL | Source-verified ODBC call |
| `GlobalManager` | `JMX_CommonServers/GlobalManager/ServiceManagerAccount.cpp:800` | `SRO_VT_ACCOUNT` | `TB_User` | TBL | Source-verified ODBC call |
| `GlobalManager` | `JMX_CommonServers/GlobalManager/ServiceManagerJobs.cpp:544` | `SRO_VT_ACCOUNT` | `_ModuleVersion` | TBL | Source-verified ODBC call |
| `GlobalManager` | `JMX_CommonServers/GlobalManager/ServiceManagerJobs.cpp:557` | `SRO_VT_ACCOUNT` | `_ModuleVersionFile` | TBL | Source-verified ODBC call |
| `GlobalManager` | `JMX_CommonServers/GlobalManager/ServiceManagerJobs.cpp:1619` | `SRO_VT_ACCOUNT` | `_Notice` | TBL | Source-verified ODBC call |
| `GlobalManager` | `JMX_CommonServers/GlobalManager/ServiceManagerJobs.cpp:1210` | `SRO_VT_ACCOUNT` | `_Punishment` | TBL | Source-verified ODBC call |
| `GlobalManager` | `JMX_CommonServers/GlobalManager/GlobalManager.cpp:261` | `SRO_VT_ACCOUNT` | `_SecurityDescription` | TBL | Source-verified ODBC call |
| `GlobalManager` | `JMX_CommonServers/GlobalManager/GlobalManager.cpp:271` | `SRO_VT_ACCOUNT` | `_SecurityDescriptionGroup` | TBL | Source-verified ODBC call |
| `GlobalManager` | `JMX_CommonServers/GlobalManager/GlobalManager.cpp:281` | `SRO_VT_ACCOUNT` | `_SecurityDescriptionGroupAssign` | TBL | Source-verified ODBC call |
| `GlobalManager` | `JMX_CommonServers/GlobalManager/GlobalManagerJobs.cpp:373` | `SRO_VT_ACCOUNT` | `_Shard` | TBL | Source-verified ODBC call |
| `GlobalManager` | `JMX_CommonServers/GlobalManager/ServiceManagerControl.cpp:575` | `SRO_VT_ACCOUNT` | `_ShardService` | TBL | Source-verified ODBC call |
| `GlobalManager` | `JMX_CommonServers/GlobalManager/ServiceManagerAccount.cpp:795` | `SRO_VT_ACCOUNT` | `_User` | TBL | Source-verified ODBC call |
| `GlobalManager` | `JMX_CommonServers/GlobalManager/GlobalManagerJobs.cpp:629` | `SRO_VT_ACCOUNT` | `_WriteOutResetPlayTime` | TBL | Source-verified ODBC call |
| `GlobalManager` | `JMX_CommonServers/GlobalManager/ServiceManagerAccount.cpp:785` | `SRO_VT_ACCOUNT` | `sr_member1` | TBL | Source-verified ODBC call |
| `JMX_Library/BSLib` | `JMX_Library/BSLib/DB/DBQuery.h:17` | `Certification / Shared` | `_SomeProc` | SP | Source-verified ODBC call |
| `SMC/SR_UserEdit` | `JMX_CommonServers/Tools/ServiceManager/Plugins/SR_UserEdit/CharAttrWindow.cpp:165` | `SRO_VT_SHARD / SHARDLOG` | `_Char` | TBL | Source-verified ODBC call |
| `SMC/SR_UserEdit` | `JMX_CommonServers/Tools/ServiceManager/Plugins/SR_UserEdit/CharAttrWindow.cpp:163` | `SRO_VT_SHARD / SHARDLOG` | `_DeletedChar` | TBL | Source-verified ODBC call |
| `SMC/SR_UserEdit` | `JMX_CommonServers/Tools/ServiceManager/Plugins/SR_UserEdit/CharAttrWindow.cpp:164` | `SRO_VT_SHARD / SHARDLOG` | `_User` | TBL | Source-verified ODBC call |
| `Server/SR_GameServer` | `SilkroadOnline/Server/SR_GameServer/AsyncQuery_LogWriter.cpp:135` | `SRO_VT_SHARD / SHARDLOG` | `_ADDLOGCHAR` | SP | Source-verified ODBC call |
| `Server/SR_GameServer` | `SilkroadOnline/Server/SR_GameServer/AsyncQuery_LogWriter.cpp:173` | `SRO_VT_SHARD / SHARDLOG` | `_ADDLOGITEM` | SP | Source-verified ODBC call |
| `Server/SR_GameServer` | `SilkroadOnline/Server/SR_GameServer/AsyncQuery_LogWriter.cpp:229` | `SRO_VT_SHARD / SHARDLOG` | `_ADDLOGSIEGEFORTRESS` | SP | Source-verified ODBC call |
| `Server/SR_GameServer` | `SilkroadOnline/Server/SR_GameServer/AsyncQuery_CollectionBook.cpp:54` | `SRO_VT_SHARD / SHARDLOG` | `_AddCollectionBook_Item` | SP | Source-verified ODBC call |
| `Server/SR_GameServer` | `SilkroadOnline/Server/SR_GameServer/TriggeredActor.cpp:2547` | `SRO_VT_SHARD / SHARDLOG` | `_AddFlagEventParticipant` | SP | Source-verified ODBC call |
| `Server/SR_GameServer` | `SilkroadOnline/Server/SR_GameServer/AsyncQuery_LogWriter.cpp:272` | `SRO_VT_SHARD / SHARDLOG` | `_AddLogSchedule` | SP | Source-verified ODBC call |
| `Server/SR_GameServer` | `SilkroadOnline/Server/SR_GameServer/AsyncQuery_LogWriter.cpp:251` | `SRO_VT_SHARD / SHARDLOG` | `_AddLogServerEvent` | SP | Source-verified ODBC call |
| `Server/SR_GameServer` | `SilkroadOnline/Server/SR_GameServer/CoolTime.cpp:196` | `SRO_VT_SHARD / SHARDLOG` | `_AddTimedJob` | SP | Source-verified ODBC call |
| `Server/SR_GameServer` | `SilkroadOnline/Server/SR_GameServer/AsyncQuery_Trijob.cpp:198` | `SRO_VT_SHARD / SHARDLOG` | `_AddTrijobReward` | SP | Source-verified ODBC call |
| `Server/SR_GameServer` | `SilkroadOnline/Server/SR_GameServer/AsyncQuery_Trijob.cpp:211` | `SRO_VT_SHARD / SHARDLOG` | `_DeleteOldTrijobData` | SP | Source-verified ODBC call |
| `Server/SR_GameServer` | `SilkroadOnline/Server/SR_GameServer/AsyncQuery_CharDataLoader.cpp:1043` | `SRO_VT_SHARD / SHARDLOG` | `_GET_GUILD_GOLD` | SP | Source-verified ODBC call |
| `Server/SR_GameServer` | `SilkroadOnline/Server/SR_GameServer/AsyncQuery_CharDataLoader.cpp:1000` | `SRO_VT_SHARD / SHARDLOG` | `_GET_USER_GOLD` | SP | Source-verified ODBC call |
| `Server/SR_GameServer` | `SilkroadOnline/Server/SR_GameServer/Object/GObjPC_MsgHandler_SpecialCommand.cpp:449` | `SRO_VT_SHARD / SHARDLOG` | `_GetNPCPosByCodename` | SP | Source-verified ODBC call |
| `Server/SR_GameServer` | `SilkroadOnline/Server/SR_GameServer/AsyncQuery_Trijob.cpp:225` | `SRO_VT_SHARD / SHARDLOG` | `_GetOldTrijobData` | SP | Source-verified ODBC call |
| `Server/SR_GameServer` | `SilkroadOnline/Server/SR_GameServer/Object/GObjPC_MsgHandler_SpecialCommand.cpp:503` | `SRO_VT_SHARD / SHARDLOG` | `_InsertEndQuestinCharByName` | SP | Source-verified ODBC call |
| `Server/SR_GameServer` | `SilkroadOnline/Server/SR_GameServer/Object/GObjPC_MsgHandler_SpecialCommand.cpp:501` | `SRO_VT_SHARD / SHARDLOG` | `_InsertQuestinCharByName` | SP | Source-verified ODBC call |
| `Server/SR_GameServer` | `SilkroadOnline/Server/SR_GameServer/MessengerMgr.cpp:385` | `SRO_VT_SHARD / SHARDLOG` | `_Memo_Delete` | SP | Source-verified ODBC call |
| `Server/SR_GameServer` | `SilkroadOnline/Server/SR_GameServer/AsyncQuery_Trijob.cpp:143` | `SRO_VT_SHARD / SHARDLOG` | `_QueryOldTrijobInfo` | SP | Source-verified ODBC call |
| `Server/SR_GameServer` | `SilkroadOnline/Server/SR_GameServer/Object/GObjPC_MsgHandler_SpecialCommand.cpp:504` | `SRO_VT_SHARD / SHARDLOG` | `_RemoveQuestByCharName` | SP | Source-verified ODBC call |
| `Server/SR_GameServer` | `SilkroadOnline/Server/SR_GameServer/Object/GObjPC_MsgHandler_SpecialCommand.cpp:502` | `SRO_VT_SHARD / SHARDLOG` | `_ResetQuestByCharName` | SP | Source-verified ODBC call |
| `Server/SR_GameServer` | `SilkroadOnline/Server/SR_GameServer/AsyncQuery_Storage.cpp:906` | `SRO_VT_SHARD / SHARDLOG` | `_STRG_ADD_ALCHEMYSTONE` | SP | Source-verified ODBC call |
| `Server/SR_GameServer` | `SilkroadOnline/Server/SR_GameServer/AsyncQuery_Storage.cpp:937` | `SRO_VT_SHARD / SHARDLOG` | `_STRG_ADD_EQUIP_NORMAL` | SP | Source-verified ODBC call |
| `Server/SR_GameServer` | `SilkroadOnline/Server/SR_GameServer/AsyncQuery_Storage.cpp:920` | `SRO_VT_SHARD / SHARDLOG` | `_STRG_ADD_EXPENDABLE` | SP | Source-verified ODBC call |
| `Server/SR_GameServer` | `SilkroadOnline/Server/SR_GameServer/AsyncQuery_Storage.cpp:980` | `SRO_VT_SHARD / SHARDLOG` | `_STRG_ADD_ITEM_MAGIC` | SP | Source-verified ODBC call |
| `Server/SR_GameServer` | `SilkroadOnline/Server/SR_GameServer/AsyncQuery_Storage.cpp:632` | `SRO_VT_SHARD / SHARDLOG` | `_STRG_ADD_LINKED_STORAGE` | SP | Source-verified ODBC call |
| `Server/SR_GameServer` | `SilkroadOnline/Server/SR_GameServer/AsyncQuery_Storage.cpp:2127` | `SRO_VT_SHARD / SHARDLOG` | `_STRG_ADD_PACKAGEITEM` | SP | Source-verified ODBC call |
| `Server/SR_GameServer` | `SilkroadOnline/Server/SR_GameServer/AsyncQuery_Storage.cpp:2117` | `SRO_VT_SHARD / SHARDLOG` | `_STRG_ADD_PACKAGEITEM_WITH_STOCKQUANTITY` | SP | Source-verified ODBC call |
| `Server/SR_GameServer` | `SilkroadOnline/Server/SR_GameServer/AsyncQuery_Storage.cpp:898` | `SRO_VT_SHARD / SHARDLOG` | `_STRG_ADD_SPECIALTY` | SP | Source-verified ODBC call |
| `Server/SR_GameServer` | `SilkroadOnline/Server/SR_GameServer/AsyncQuery_Storage.cpp:1382` | `SRO_VT_SHARD / SHARDLOG` | `_STRG_BUY_CASHITEM_EQUIP_NORMAL` | SP | Source-verified ODBC call |
| `Server/SR_GameServer` | `SilkroadOnline/Server/SR_GameServer/AsyncQuery_Storage.cpp:1362` | `SRO_VT_SHARD / SHARDLOG` | `_STRG_BUY_CASHITEM_EXP` | SP | Source-verified ODBC call |
| `Server/SR_GameServer` | `SilkroadOnline/Server/SR_GameServer/AsyncQuery_Storage.cpp:1230` | `SRO_VT_SHARD / SHARDLOG` | `_STRG_RESTORE_SOLDITEM_ALCHEMYSTONE` | SP | Source-verified ODBC call |
| `Server/SR_GameServer` | `SilkroadOnline/Server/SR_GameServer/AsyncQuery_Storage.cpp:1265` | `SRO_VT_SHARD / SHARDLOG` | `_STRG_RESTORE_SOLDITEM_EQUIP_NORMAL` | SP | Source-verified ODBC call |
| `Server/SR_GameServer` | `SilkroadOnline/Server/SR_GameServer/AsyncQuery_Storage.cpp:1245` | `SRO_VT_SHARD / SHARDLOG` | `_STRG_RESTORE_SOLDITEM_EXPENDABLE` | SP | Source-verified ODBC call |
| `Server/SR_GameServer` | `SilkroadOnline/Server/SR_GameServer/AsyncQuery_Storage.cpp:1319` | `SRO_VT_SHARD / SHARDLOG` | `_STRG_RESTORE_SOLDITEM_ITEM_MAGIC` | SP | Source-verified ODBC call |
| `Server/SR_GameServer` | `SilkroadOnline/Server/SR_GameServer/AsyncQuery_Storage.cpp:1221` | `SRO_VT_SHARD / SHARDLOG` | `_STRG_RESTORE_SOLDITEM_SPECIALTY` | SP | Source-verified ODBC call |
| `Server/SR_GameServer` | `SilkroadOnline/Server/SR_GameServer/AsyncQuery_Storage.cpp:736` | `SRO_VT_SHARD / SHARDLOG` | `_STRG_SPLIT_ITEM` | SP | Source-verified ODBC call |
| `Server/SR_GameServer` | `SilkroadOnline/Server/SR_GameServer/SiegeFortressCommon.cpp:1452` | `SRO_VT_SHARD / SHARDLOG` | `_SiegeFortressCollectForgedItem` | SP | Source-verified ODBC call |
| `Server/SR_GameServer` | `SilkroadOnline/Server/SR_GameServer/AsyncQuery_QuestDataManager.cpp:29` | `SRO_VT_SHARD / SHARDLOG` | `_quest_manage` | SP | Source-verified ODBC call |
| `Server/SR_GameServer` | `SilkroadOnline/Server/SR_GameServer/AsyncQuery_SkillManager.cpp:27` | `SRO_VT_SHARD / SHARDLOG` | `_skill_manage` | SP | Source-verified ODBC call |
| `Server/SR_GameServer` | `SilkroadOnline/Server/SR_GameServer/AsyncQuery_CharDataLoader.cpp:62` | `SRO_VT_SHARD / SHARDLOG` | `_Binding` | TBL | Source-verified ODBC call |
| `Server/SR_GameServer` | `SilkroadOnline/Server/SR_GameServer/AsyncQuery_CharDataLoader.cpp:92` | `SRO_VT_SHARD / SHARDLOG` | `_BindingOpt` | TBL | Source-verified ODBC call |
| `Server/SR_GameServer` | `SilkroadOnline/Server/SR_GameServer/AsyncQuery_CharDataLoader.cpp:77` | `SRO_VT_SHARD / SHARDLOG` | `_BindingOptionWi` | TBL | Source-verified ODBC call |
| `Server/SR_GameServer` | `SilkroadOnline/Server/SR_GameServer/GObjPC.cpp:10110` | `SRO_VT_SHARD / SHARDLOG` | `_CHAR` | TBL | Source-verified ODBC call |
| `Server/SR_GameServer` | `SilkroadOnline/Server/SR_GameServer/AsyncQuery_CharDataLoader.cpp:832` | `SRO_VT_SHARD / SHARDLOG` | `_CHARCOS` | TBL | Source-verified ODBC call |
| `Server/SR_GameServer` | `SilkroadOnline/Server/SR_GameServer/AsyncQuery_CharDataLoader.cpp:72` | `SRO_VT_SHARD / SHARDLOG` | `_CHEST` | TBL | Source-verified ODBC call |
| `Server/SR_GameServer` | `SilkroadOnline/Server/SR_GameServer/AsyncQuery_ItemXChanger.cpp:295` | `SRO_VT_SHARD / SHARDLOG` | `_Char` | TBL | Source-verified ODBC call |
| `Server/SR_GameServer` | `SilkroadOnline/Server/SR_GameServer/AsyncQuery_OpenMarket.cpp:143` | `SRO_VT_SHARD / SHARDLOG` | `_CharCOS` | TBL | Source-verified ODBC call |
| `Server/SR_GameServer` | `SilkroadOnline/Server/SR_GameServer/AsyncQuery_CharDataLoader.cpp:655` | `SRO_VT_SHARD / SHARDLOG` | `_CharCollectionBook` | TBL | Source-verified ODBC call |
| `Server/SR_GameServer` | `SilkroadOnline/Server/SR_GameServer/AsyncQuery_CharDataLoader.cpp:74` | `SRO_VT_SHARD / SHARDLOG` | `_Chest` | TBL | Source-verified ODBC call |
| `Server/SR_GameServer` | `SilkroadOnline/Server/SR_GameServer/Guild.cpp:4169` | `SRO_VT_SHARD / SHARDLOG` | `_GPHistory` | TBL | Source-verified ODBC call |
| `Server/SR_GameServer` | `SilkroadOnline/Server/SR_GameServer/AsyncQuery_CharDataLoader.cpp:104` | `SRO_VT_SHARD / SHARDLOG` | `_GUILDCHEST` | TBL | Source-verified ODBC call |
| `Server/SR_GameServer` | `SilkroadOnline/Server/SR_GameServer/AsyncQuery_CharDataLoader.cpp:106` | `SRO_VT_SHARD / SHARDLOG` | `_GuildChest` | TBL | Source-verified ODBC call |
| `Server/SR_GameServer` | `SilkroadOnline/Server/SR_GameServer/AsyncQuery.cpp:904` | `SRO_VT_SHARD / SHARDLOG` | `_INVCOS` | TBL | Source-verified ODBC call |
| `Server/SR_GameServer` | `SilkroadOnline/Server/SR_GameServer/AsyncQuery_CharDataLoader.cpp:59` | `SRO_VT_SHARD / SHARDLOG` | `_INVENTORY` | TBL | Source-verified ODBC call |
| `Server/SR_GameServer` | `SilkroadOnline/Server/SR_GameServer/AsyncQuery_CharDataLoader.cpp:119` | `SRO_VT_SHARD / SHARDLOG` | `_INVENTORYFORAVATAR` | TBL | Source-verified ODBC call |
| `Server/SR_GameServer` | `SilkroadOnline/Server/SR_GameServer/AsyncQuery_CharDataLoader.cpp:619` | `SRO_VT_SHARD / SHARDLOG` | `_INVENTORYFORLINKEDSTORAGE` | TBL | Source-verified ODBC call |
| `Server/SR_GameServer` | `SilkroadOnline/Server/SR_GameServer/AsyncQuery.cpp:926` | `SRO_VT_SHARD / SHARDLOG` | `_ITEMS` | TBL | Source-verified ODBC call |
| `Server/SR_GameServer` | `SilkroadOnline/Server/SR_GameServer/AsyncQuery.cpp:926` | `SRO_VT_SHARD / SHARDLOG` | `_InvCOS` | TBL | Source-verified ODBC call |
| `Server/SR_GameServer` | `SilkroadOnline/Server/SR_GameServer/AsyncQuery_CharDataLoader.cpp:60` | `SRO_VT_SHARD / SHARDLOG` | `_Inventory` | TBL | Source-verified ODBC call |
| `Server/SR_GameServer` | `SilkroadOnline/Server/SR_GameServer/AsyncQuery_CharDataLoader.cpp:120` | `SRO_VT_SHARD / SHARDLOG` | `_InventoryForAvatar` | TBL | Source-verified ODBC call |
| `Server/SR_GameServer` | `SilkroadOnline/Server/SR_GameServer/AsyncQuery_OpenMarket.cpp:700` | `SRO_VT_SHARD / SHARDLOG` | `_OpenMarket` | TBL | Source-verified ODBC call |
| `Server/SR_GameServer` | `SilkroadOnline/Server/SR_GameServer/AsyncQuery_CharDataLoader.cpp:65` | `SRO_VT_SHARD / SHARDLOG` | `_RentItemIn` | TBL | Source-verified ODBC call |
| `Server/SR_GameServer` | `SilkroadOnline/Server/SR_GameServer/AsyncQuery_CharDataLoader.cpp:80` | `SRO_VT_SHARD / SHARDLOG` | `_RentItemInfo` | TBL | Source-verified ODBC call |
| `Server/SR_GameServer` | `SilkroadOnline/Server/SR_GameServer/SiegeFortressCommon.cpp:1140` | `SRO_VT_SHARD / SHARDLOG` | `_SiegeFortress` | TBL | Source-verified ODBC call |
| `Server/SR_GameServer` | `SilkroadOnline/Server/SR_GameServer/SiegeFortressCommon.cpp:1484` | `SRO_VT_SHARD / SHARDLOG` | `_SiegeFortressBattleRecord` | TBL | Source-verified ODBC call |
| `Server/SR_GameServer` | `SilkroadOnline/Server/SR_GameServer/SiegeFortressCommon.cpp:1425` | `SRO_VT_SHARD / SHARDLOG` | `_SiegeFortressItemForge` | TBL | Source-verified ODBC call |
| `Server/SR_GameServer` | `SilkroadOnline/Server/SR_GameServer/GObjSiegeObject.cpp:239` | `SRO_VT_SHARD / SHARDLOG` | `_SiegeFortressObject` | TBL | Source-verified ODBC call |
| `Server/SR_GameServer` | `SilkroadOnline/Server/SR_GameServer/SiegeFortressCommon.cpp:1522` | `SRO_VT_SHARD / SHARDLOG` | `_SiegeFortressStoneState` | TBL | Source-verified ODBC call |
| `Server/SR_GameServer` | `SilkroadOnline/Server/SR_GameServer/AsyncQuery_Siege.cpp:223` | `SRO_VT_SHARD / SHARDLOG` | `_SiegeFortressStruct` | TBL | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/CharDataEditor.cpp:1073` | `SRO_VT_SHARD / SHARDLOG` | `_ADDLOGCHAR` | SP | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/CharDataEditor.cpp:1078` | `SRO_VT_SHARD / SHARDLOG` | `_ADDLOGITEM` | SP | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/Guild.cpp:2136` | `SRO_VT_SHARD / SHARDLOG` | `_AddGPHistory` | SP | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/ShardDBQueries.cpp:140` | `SRO_VT_SHARD / SHARDLOG` | `_AddLogChar` | SP | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/AQStatementJobs.cpp:98` | `SRO_VT_SHARD / SHARDLOG` | `_CASHITEM_STATISTIC` | SP | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/CharDataEditor.cpp:611` | `SRO_VT_SHARD / SHARDLOG` | `_EditCharPK` | SP | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/CharDataEditor.cpp:561` | `SRO_VT_SHARD / SHARDLOG` | `_EditCharStat` | SP | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/CharDataEditor.cpp:585` | `SRO_VT_SHARD / SHARDLOG` | `_EditGuildStat` | SP | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/CharDataEditor.cpp:541` | `SRO_VT_SHARD / SHARDLOG` | `_ForceDeleteCharacter` | SP | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/AQDBLoaders.cpp:88` | `SRO_VT_SHARD / SHARDLOG` | `_GET_GUILD_GOLD` | SP | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/AQDBLoaders.cpp:83` | `SRO_VT_SHARD / SHARDLOG` | `_GET_USER_GOLD` | SP | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/Guild.cpp:260` | `SRO_VT_SHARD / SHARDLOG` | `_GUILD_REFRESHMEMBERSTATUS` | SP | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/GameWorld.cpp:433` | `SRO_VT_SHARD / SHARDLOG` | `_GameWorldInitialize` | SP | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/CharDataEditor.cpp:130` | `SRO_VT_SHARD / SHARDLOG` | `_GetAvatarInventoryItem` | SP | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/CharDataEditor.cpp:132` | `SRO_VT_SHARD / SHARDLOG` | `_GetAvatarInventoryItemBySerial` | SP | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/CharDataEditor.cpp:98` | `SRO_VT_SHARD / SHARDLOG` | `_GetChestItem` | SP | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/CharDataEditor.cpp:100` | `SRO_VT_SHARD / SHARDLOG` | `_GetChestItemBySerial` | SP | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/CharDataEditor.cpp:103` | `SRO_VT_SHARD / SHARDLOG` | `_GetGuildChestItem` | SP | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/CharDataEditor.cpp:105` | `SRO_VT_SHARD / SHARDLOG` | `_GetGuildChestItemBySerial` | SP | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/CharDataEditor.cpp:93` | `SRO_VT_SHARD / SHARDLOG` | `_GetInventoryItem` | SP | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/CharDataEditor.cpp:95` | `SRO_VT_SHARD / SHARDLOG` | `_GetInventoryItemBySerial` | SP | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/AQScheduleJobs.cpp:185` | `SRO_VT_SHARD / SHARDLOG` | `_InsertSchedule` | SP | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/AQScheduleJobs.cpp:498` | `SRO_VT_SHARD / SHARDLOG` | `_InsertSchedule_AllShard` | SP | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/CharDataEditor.cpp:501` | `SRO_VT_SHARD / SHARDLOG` | `_ModifyCharPos` | SP | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/AQStatementJobs.cpp:142` | `SRO_VT_SHARD / SHARDLOG` | `_OPEN_MARKET_STATISTIC` | SP | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/CharDataEditor.cpp:70` | `SRO_VT_SHARD / SHARDLOG` | `_QueryCharName` | SP | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/AQStatementJobs.cpp:71` | `SRO_VT_SHARD / SHARDLOG` | `_QueryStatics_CharLastLogout` | SP | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/AQStatementJobs.cpp:62` | `SRO_VT_SHARD / SHARDLOG` | `_QueryStatics_GoldAmount` | SP | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/AQStatementJobs.cpp:83` | `SRO_VT_SHARD / SHARDLOG` | `_QueryStatics_GoldAmount_Level` | SP | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/AQStatementJobs.cpp:86` | `SRO_VT_SHARD / SHARDLOG` | `_QueryStatics_Guild` | SP | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/AQStatementJobs.cpp:66` | `SRO_VT_SHARD / SHARDLOG` | `_QueryStatics_LevelDistribution` | SP | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/AQStatementJobs.cpp:110` | `SRO_VT_SHARD / SHARDLOG` | `_QueryStatics_UserGoldRanking` | SP | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/AQStatementJobs.cpp:136` | `SRO_VT_SHARD / SHARDLOG` | `_Query_Statistics_RentItem` | SP | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/CharDataEditor.cpp:523` | `SRO_VT_SHARD / SHARDLOG` | `_RenameCharNameByID` | SP | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/CharDataEditor.cpp:593` | `SRO_VT_SHARD / SHARDLOG` | `_RenameGuildName` | SP | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/CharDataEditor.cpp:666` | `SRO_VT_SHARD / SHARDLOG` | `_SMC_ADD_ITEM` | SP | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/CharDataEditor.cpp:662` | `SRO_VT_SHARD / SHARDLOG` | `_SMC_DEL_ITEM` | SP | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/CharDataEditor.cpp:863` | `SRO_VT_SHARD / SHARDLOG` | `_SMC_DEL_TRAINING_CAMP` | SP | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/CharDataEditor.cpp:896` | `SRO_VT_SHARD / SHARDLOG` | `_SMC_DEL_TRAINING_CAMP_MEMBER` | SP | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/CharDataEditor.cpp:796` | `SRO_VT_SHARD / SHARDLOG` | `_SMC_DEL_TimedJob` | SP | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/CharDataEditor.cpp:686` | `SRO_VT_SHARD / SHARDLOG` | `_SMC_EDIT_GUILDGOLD` | SP | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/CharDataEditor.cpp:818` | `SRO_VT_SHARD / SHARDLOG` | `_SMC_EDIT_GUILDNICK` | SP | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/CharDataEditor.cpp:664` | `SRO_VT_SHARD / SHARDLOG` | `_SMC_EDIT_ITEM` | SP | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/CharDataEditor.cpp:849` | `SRO_VT_SHARD / SHARDLOG` | `_SMC_EDIT_TRAINING_CAMP` | SP | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/CharDataEditor.cpp:879` | `SRO_VT_SHARD / SHARDLOG` | `_SMC_EDIT_TRAINING_CAMP_MEMBER` | SP | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/CharDataEditor.cpp:628` | `SRO_VT_SHARD / SHARDLOG` | `_SMC_EDIT_TRIJOB` | SP | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/CharDataEditor.cpp:835` | `SRO_VT_SHARD / SHARDLOG` | `_SMC_EDIT_TRIJOBNICK` | SP | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/CharDataEditor.cpp:676` | `SRO_VT_SHARD / SHARDLOG` | `_SMC_EDIT_USERGOLD` | SP | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/AQStatementJobs.cpp:121` | `SRO_VT_SHARD / SHARDLOG` | `_SMC_GOLD_INCREMENT_BY_TRADE` | SP | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/CharDataEditor.cpp:914` | `SRO_VT_SHARD / SHARDLOG` | `_SMC_UPDATE_COLLECTION_BOOK` | SP | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/ShardDBQueries.cpp:59` | `SRO_VT_SHARD / SHARDLOG` | `_SiegeFortressStatusUpdateForWeb` | SP | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/TrainingCamp.cpp:290` | `SRO_VT_SHARD / SHARDLOG` | `_TRAINING_CAMP_REFRESHMEMBERSTATUS` | SP | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/AQStatementJobs.cpp:126` | `SRO_VT_SHARD / SHARDLOG` | `_TrainingCampRanking` | SP | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/AdminQueryJobs.cpp:149` | `SRO_VT_SHARD / SHARDLOG` | `_UpdateAssociationReputation` | SP | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/AQCharDataQueries.cpp:1197` | `SRO_VT_SHARD / SHARDLOG` | `_CHARCOS` | TBL | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/AQStatementJobs.cpp:77` | `SRO_VT_SHARD / SHARDLOG` | `_Char` | TBL | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/CharDataEditor.cpp:135` | `SRO_VT_SHARD / SHARDLOG` | `_CharCollectionBook` | TBL | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/CharDataEditor.cpp:89` | `SRO_VT_SHARD / SHARDLOG` | `_CharTrijob` | TBL | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/AQCharDataQueries.cpp:1232` | `SRO_VT_SHARD / SHARDLOG` | `_Chest` | TBL | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/GuildCommonShard.cpp:111` | `SRO_VT_SHARD / SHARDLOG` | `_GPHistory` | TBL | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/CharDataEditor.cpp:81` | `SRO_VT_SHARD / SHARDLOG` | `_Guild` | TBL | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/AQDBLoaders.cpp:201` | `SRO_VT_SHARD / SHARDLOG` | `_GuildChest` | TBL | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/AQCharDataQueries.cpp:1139` | `SRO_VT_SHARD / SHARDLOG` | `_INVCOS` | TBL | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/AQDBLoaders.cpp:214` | `SRO_VT_SHARD / SHARDLOG` | `_INVENTORYFORLINKEDSTORAGE` | TBL | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/AQCharDataQueries.cpp:1157` | `SRO_VT_SHARD / SHARDLOG` | `_ITEMS` | TBL | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/AQCharDataQueries.cpp:1157` | `SRO_VT_SHARD / SHARDLOG` | `_InvCOS` | TBL | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/AQCharDataQueries.cpp:1214` | `SRO_VT_SHARD / SHARDLOG` | `_Inventory` | TBL | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/AQDBLoaders.cpp:207` | `SRO_VT_SHARD / SHARDLOG` | `_InventoryForAvatar` | TBL | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/AQScheduleJobs.cpp:291` | `SRO_VT_SHARD / SHARDLOG` | `_LogSchedule` | TBL | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/AQServerEvent.cpp:205` | `SRO_VT_SHARD / SHARDLOG` | `_LogServerEvent` | TBL | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/AQDBLoaders.cpp:283` | `SRO_VT_SHARD / SHARDLOG` | `_OpenMarket` | TBL | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/AQScheduleJobs.cpp:84` | `SRO_VT_SHARD / SHARDLOG` | `_RefScheduleDefine` | TBL | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/AQScheduleJobs.cpp:128` | `SRO_VT_SHARD / SHARDLOG` | `_Schedule` | TBL | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/AQStatementJobs.cpp:115` | `SRO_VT_SHARD / SHARDLOG` | `_TrijobRewards` | TBL | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/AQStatementJobs.cpp:104` | `SRO_VT_SHARD / SHARDLOG` | `_char` | TBL | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/CharDataEditor.cpp:78` | `SRO_VT_SHARD / SHARDLOG` | `_guild` | TBL | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/CharDataEditor.cpp:113` | `SRO_VT_SHARD / SHARDLOG` | `_guildmember` | TBL | Source-verified ODBC call |
| `Server/SR_ShardManager` | `SilkroadOnline/Server/SR_ShardManager/CharDataEditor.cpp:109` | `SRO_VT_SHARD / SHARDLOG` | `_timedjob` | TBL | Source-verified ODBC call |
