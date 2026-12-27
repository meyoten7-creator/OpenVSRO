# 16 — Native Client Resource & PK2 Data Table System

> **Phase 0 update · 2026-12-27** — [Loader, resource and staging report](phase0/RESOURCES.md): Win32 resources and path literals are not archive contents. No 1.188 packs available here. No rendering, extraction or repack pass.

**PK2 VFS:** `GFXFileManager.dll` (`IFileManager`, `CJArchiveFm`, Blowfish key `169841`) mounts `Media.pk2`, `Data.pk2`, `Map.pk2`, `Music.pk2`, `Particles.pk2`.

## Complete Client Data Readers (53 Files in `SilkroadOnline/Client/client/Data/`)

| Header | Classes / Structs | Referenced Resource Files |
|---|---|---|
| `Data/ActionWndData.h` | `SActionWndRecord, CStringProcessW, STRING_SEPARATORS_W` | `` |
| `Data/CCharacterData.h` | `CStringProcessW, STRING_SEPARATORS_W, SCharacterRecord` | `` |
| `Data/CItemData.h` | `CStringProcessW, STRING_SEPARATORS_W, SItemReferenceEntry` | `` |
| `Data/CRefAccessPermissionOfShop.h` | `SRefAccessPermissionOfShop, CStringProcessW, STRING_SEPARATORS_W` | `` |
| `Data/CRefConditionToBuyScrapItem.h` | `SRefConditionToBuyScrapItem, CStringProcessW, STRING_SEPARATORS_W` | `` |
| `Data/CRefConditionToSellPackageItem.h` | `SRefConditionToSellPackageItem, CStringProcessW, STRING_SEPARATORS_W` | `` |
| `Data/CRefConditionToSellScrapItem.h` | `SRefConditionToSellScrapItem, CStringProcessW, STRING_SEPARATORS_W` | `` |
| `Data/CRefMappingShopGroup.h` | `CStringProcessW, STRING_SEPARATORS_W, CRefMappingShopGroup` | `` |
| `Data/CRefMappingShopWithTabData.h` | `SRefMappingShopWithTabData, CStringProcessW, STRING_SEPARATORS_W` | `` |
| `Data/CRefPackageItemData.h` | `CRefScrapOfPackageItemData, CRefPricePolicyOfItem, CStringProcessW` | `` |
| `Data/CRefPricePolicyOfItem.h` | `SRefPricePolicyOfItem, CStringProcessW, STRING_SEPARATORS_W` | `` |
| `Data/CRefRewardPolicyToBuyScrapItem.h` | `SRefRewardPolicyToBuyScrapItem, CStringProcessW, STRING_SEPARATORS_W` | `` |
| `Data/CRefRewardPolicyToSellPackageItem.h` | `SRefRewardPolicyToSellPackageItem, CStringProcessW, STRING_SEPARATORS_W` | `` |
| `Data/CRefRewardPolicyToSellScrapItem.h` | `SRefRewardPolicyToSellScrapItem, CStringProcessW, STRING_SEPARATORS_W` | `` |
| `Data/CRefScrapOfPackageItemData.h` | `SRefScrapOfPackageItemData, CStringProcessW, STRING_SEPARATORS_W` | `` |
| `Data/CRefShopGoodsData.h` | `CSOPackageItem, CStringProcessW, STRING_SEPARATORS_W` | `` |
| `Data/CRefShopGroupData.h` | `CRefShopdata, CStringProcessW, STRING_SEPARATORS_W` | `` |
| `Data/CRefShopTabData.h` | `CSOPackageItem, SRefShopTabData, CStringProcessW` | `` |
| `Data/CRefShopTabGroupData.h` | `CRefShopTabData, SRefShopTabGroupData, CStringProcessW` | `` |
| `Data/CRefShopdata.h` | `CRefShopTabGroupData, CStringProcessW, STRING_SEPARATORS_W` | `` |
| `Data/CRefTreatItemOfShop.h` | `SRefTreatItemOfShop, CStringProcessW, STRING_SEPARATORS_W` | `` |
| `Data/CShopItemData.h` | `CSOItem, CStringProcessW, STRING_SEPARATORS_W` | `` |
| `Data/CShopItemStockPeriod.h` | `SShopItemStockPeriod, tm, tm` | `` |
| `Data/CShopItemStockQuantity.h` | `SShopItemStockQuantity, CStringProcessW, STRING_SEPARATORS_W` | `` |
| `Data/CSkillData.h` | `CStringProcessW, STRING_SEPARATORS_W, SSkillTooltipInfo` | `` |
| `Data/CTeleportBuilding.h` | `CStringProcessW, STRING_SEPARATORS_W, STeleportBuildingRecord` | `` |
| `Data/DropGoldData.h` | `SDropGoldRecord, CStringProcessW, STRING_SEPARATORS_W` | `` |
| `Data/EventData.h` | `CStringProcessW, STRING_SEPARATORS_W, SEventData` | `` |
| `Data/GameGuideData.h` | `SGameGuideRecord, CStringProcessW, STRING_SEPARATORS_W` | `` |
| `Data/GameWorldConfigData.h` | `CStringProcessW, STRING_SEPARATORS_W, SGameWorldConfigData` | `` |
| `Data/GameWorldData.h` | `CStringProcessW, STRING_SEPARATORS_W, SGameWorldData` | `` |
| `Data/GhachaNpcData.h` | `CStringProcessW, STRING_SEPARATORS_W, CGhachaNpcData` | `` |
| `Data/LevelData.h` | `SLevelRecord, CStringProcessW, STRING_SEPARATORS_W` | `` |
| `Data/LevelGoldData.h` | `SLevelGoldRecord, CStringProcessW, STRING_SEPARATORS_W` | `` |
| `Data/MagicOptionData.h` | `SMagicOptionRecord, CStringProcessW, STRING_SEPARATORS_W` | `` |
| `Data/MallItemMenuListData.h` | `SMallItemMenuListRecord, CStringProcessW, STRING_SEPARATORS_W` | `` |
| `Data/MasteryData.h` | `SMasteryRecord, CStringProcessW, STRING_SEPARATORS_W` | `` |
| `Data/MessageTipData.h` | `SMessageTipRecord, CStringProcess, STRING_SEPARATORS` | `` |
| `Data/NPCChatData.h` | `SNPCChatRecord, CStringProcessW, STRING_SEPARATORS_W` | `` |
| `Data/NPCPosData.h` | `CStringProcessW, STRING_SEPARATORS_W, CNPCPosData` | `` |
| `Data/RefShopLookups.h` | `CQuestData, CWorldMapGuideDataManager, STeleportBuildingRecord` | `` |
| `Data/SItemExtraData.h` | `SItemExtraData` | `` |
| `Data/SNpcCustomizationRecord.h` | `CStringProcessW, STRING_SEPARATORS_W, SNpcCustomizationRecord` | `` |
| `Data/SObjectDefinition.h` | `CStringProcessW, STRING_SEPARATORS_W, SObjectDefinition` | `` |
| `Data/SPackagePaymentData.h` | `SPackagePaymentData` | `` |
| `Data/SSkillTooltipInfo.h` | `SSkillTooltipInfo` | `` |
| `Data/SSkillTooltipRow.h` | `SSkillTooltipRow` | `` |
| `Data/ShopGroupData.h` | `SShopGroupRecord, CStringProcessW, STRING_SEPARATORS_W` | `` |
| `Data/ShopTabData.h` | `SShopTabRecord, CStringProcessW, STRING_SEPARATORS_W` | `` |
| `Data/SkillGroupData.h` | `SSkillGroupRecord, CStringProcessW, STRING_SEPARATORS_W` | `` |
| `Data/SpecialItemSet.h` | `` | `` |
| `Data/StallNetworkData.h` | `CStringProcessW, STRING_SEPARATORS_W, CStallNetworkData` | `` |
| `Data/TeleportData.h` | `STeleportRecord, CStringProcessW, STRING_SEPARATORS_W` | `` |
