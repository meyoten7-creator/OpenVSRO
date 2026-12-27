// The GameServer's item factory and writer, linked like GameMath. No peers or placed actors.
// Default: the four reviewed non-player fixtures from phase0/database/checks/item-fixtures.csv.
// Linux --lab: use the native ODBC boot loader instead of seeding the two lookup indexes.
// This is the inner object in 0x3015, NOT the outer message, GM ACK or a visibility test.
#include <winsock2.h>
#include <windows.h>
#include <stdio.h>
#include <string.h>
#ifdef __linux__
#include <unistd.h>
#endif

#include "BSLib/BSDebug.h"
#include "ServerCommon/ByteStream.h"
#include "ServerCommon/RefDataObj.h"
#include "ServerCommon/ShardDB.h"
#include "SR_GameServer/GItemExpendable.h"
#include "SR_GameServer/GameWorldExtern.h"
#include "SR_GameServer/MainProcess.h"

namespace
{
struct ItemCase
{
    int id;
    const char* code;
    BYTE tid3;
    BYTE tid4;
    WORD stack;
};

// CashItem=0, Bionic=0, TID1=3, TID2=3, Rarity=0. Each Link equals ID for these rows only.
const ItemCase s_items[] = {
    {  4, "ITEM_ETC_HP_POTION_01",     1, 1,  50 },
    { 11, "ITEM_ETC_MP_POTION_01",     1, 2,  50 },
    { 61, "ITEM_ETC_SCROLL_RETURN_01", 3, 1,  50 },
    { 62, "ITEM_ETC_AMMO_ARROW_01",    4, 1, 250 },
};

// The same factory and add-to-game path as ForceDropItem, stopped before
// placement. Use a native disconnected record pool: no item row is inserted.
bool CheckAllocation(CDBTable* table, const ItemCase& test, const RefObjCommon* common, WORD count)
{
    CGame* game = GetSingleton_CGame();
    CGObjFactory& factory = game->m_GObjFactory;
    CInstanceItem* record = static_cast<CInstanceItem*>(table->CreateRecord());
    record->RefItemID = test.id;
    record->Data = count;
    CGItem* item = factory.CreateItem(record, 1, 0, 0, 1);
    if (!item)
    {
        table->FreeRecord(record);
        return false;
    }
    DWORD id = item->m_dwGameID;
    bool ok = id && game->FindObject(id) == item && item->IsItem() && item->IsExpendables() &&
              item->m_pRecord == record && record->m_pRefObj == common && item->GetStockCount() == count;
    game->RemoveObject(item);
    DWORD used, total;
    table->GetRecordUsage(&used, &total);
    return ok && !game->FindObject(id) && factory.m_IDAllocator.m_setID.empty() && !used && total;
}

// Independent expected layouts for these ordinary expendables (no rent, binding, gold,
// creator or equipment fields). The test values below never enter a running world.
bool CheckItem(CDBTable* table, const ItemCase& test, WORD count)
{
    CReferenceData* refs = CReferenceData::GetInstance();
    const RefObjCommon* common = refs->FindRefObj(test.id);
    if (!common || common->ID != test.id || common->CodeName128 != test.code ||
        common->Link != test.id || common->Rarity != 0 || !RefObj_TypeIdIsClass0C(common->TypeID) ||
        common->TypeID != RefTypeID_Pack(0, 0, 3, 3, test.tid3, test.tid4) ||
        refs->FindObjByCodeName(test.code) != (const BYTE*)common)
        return false;
    const RefObjItem* ref = static_cast<const RefObjItem*>(common);
    if (ref->MaxStack != test.stack || !ref->IsWithinMaxStack(count) ||
        ref->IsWithinMaxStack((WORD)(test.stack + 1)))
        return false;

    if (!CheckAllocation(table, test, common, count))
        return false;

    CInstanceItem record;
    record.InitData();
    record.RefItemID = test.id;
    record.ResolveRefObj();
    if (record.m_pRefObj != common)
        return false;
    record.Data = count;
    alignas(8) BYTE buffer[64] = {};
    CByteStream bytes = {};
    bytes.m_pBuffer = buffer;
    bytes.m_nCapacity = sizeof(buffer);
    record.Write(&bytes, 1);
    const BYTE inventory[] = { 0, 0, 0, 0, (BYTE)test.id, 0, 0, 0, (BYTE)count, 0 };
    if (bytes.m_nWritePos != (int)sizeof(inventory) || memcmp(buffer, inventory, sizeof(inventory)))
        return false;

    CGItemExpendable item;
    item.Reset();
    if (!item.Initialize(1, 0x12345, &record, 0, 0) || item.GetStockCount() != count)
        return false;
    item.GetPlace().wRegionID = 0x1234;
    item.GetPlace().x = 1.0f;
    item.GetPlace().y = 2.0f;
    item.GetPlace().z = 3.0f;
    item.SetDirection(0.0f);
    for (int owned = 0; owned <= 1; ++owned)
    {
        item.SetPickOwner(owned ? 0x12345678 : 0);
        bytes.m_nWritePos = 0;
        memset(buffer, 0xCC, sizeof(buffer));
        item.WriteToStream(&bytes, 2);
        const BYTE ground[] = {
            (BYTE)test.id, 0, 0, 0, 0x45, 0x23, 1, 0, 0x34, 0x12,
            0, 0, 0x80, 0x3F, 0, 0, 0, 0x40, 0, 0, 0x40, 0x40, 0, 0,
            (BYTE)owned, (BYTE)(owned ? 0x78 : 0), 0x56, 0x34, 0x12, 0
        };
        const int n = owned ? 30 : 26;
        if (bytes.m_nWritePos != n || memcmp(buffer, ground, n) || buffer[n] != 0xCC)
            return false;
    }
    return true;
}

bool Run(bool lab)
{
    CMainProcess* process = new CMainProcess;
    CDBSessionMgr disconnected;
    CTableKeeper pool;
    if (!process->m_Game.m_GObjFactory.Create() || !pool.Init(&disconnected, 0x39) ||
        !pool.RegisterTable(4, &CInstanceItem::s_TableInfo, TRUE, FALSE))
        return false;
    CDBTable* table = pool.GetTable(4);
    CReferenceData* refs = CReferenceData::GetInstance();
    if (refs->FindRefObj(0) || RefObj_TypeIdIsClass0C(RefTypeID_Pack(0, 1, 1, 1, 0, 0)))
        return false;
    for (const ItemCase& test : s_items)
    {
        RefObjItem fixture;
        if (!lab)
        {
            if (refs->FindRefObj(test.id) || refs->FindObjByCodeName(test.code))
                return false;
            fixture.ID = fixture.Link = test.id;
            fixture.CodeName128 = test.code;
            fixture.TypeID = RefTypeID_Pack(0, 0, 3, 3, test.tid3, test.tid4);
            fixture.MaxStack = test.stack;
            fixture.Rarity = 0;
            refs->m_hashRefObj.insert(std::make_pair(test.id, &fixture));
            refs->m_hashRefObjByCodeName.insert(std::make_pair(fixture.CodeName128, &fixture));
        }
        bool ok = CheckItem(table, test, 1) && CheckItem(table, test, test.stack);
        if (!lab)
        {
            refs->m_hashRefObjByCodeName.erase(fixture.CodeName128);
            refs->m_hashRefObj.erase(test.id);
        }
        printf("ItemWire: ref=%d %s\n", test.id, ok ? "PASS" : "FAIL");
        if (!ok)
            return false;
    }
    return true;
}

#ifdef __linux__
// Only an explicit invocation from the isolated test harness. No caller-supplied server,
// database, driver, query, connection options or credentials on the command line.
bool ReadLabField(char* field, int capacity)
{
    if (!fgets(field, capacity, stdin))
        return false;
    size_t n = strspn(field, "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789");
    if (n < 16 || field[n] != '\n' || field[n + 1] != 0)
        return false;
    field[n] = 0;
    return true;
}

bool RunLab()
{
    char user[65], secret[65];
    if (isatty(STDIN_FILENO) || !ReadLabField(user, sizeof(user)) || !ReadLabField(secret, sizeof(secret)))
        return false;
    char shard[384], log[384];
    const char* format = "DRIVER={SQL Server};SERVER=127.0.0.1;PORT=15433;TDS_Version=7.4;"
                         "DATABASE=%s;UID=%s;PWD=%s";
    snprintf(shard, sizeof(shard), format, "Test188_Shard_b4d85a043ebc", user, secret);
    snprintf(log, sizeof(log), format, "Test188_Log_3f991e86b1dc", user, secret);
    CShardDB* db = GetSingleton_CShardDB();
    if (!db->Connect(shard, log))
        return false;
    puts("ItemWire: connected to private test copies");
    fflush(stdout);
    bool loaded = db->m_nMode == 2 && db->RegisterRefTables();
    printf("ItemWire: native RegisterRefTables %s\n", loaded ? "PASS" : "FAIL");
    fflush(stdout);
    bool ok = loaded && Run(true);
    db->Disconnect();
    return ok;
}
#endif
} // namespace

int main(int argc, char** argv)
{
    g_dwBSDebugFlags[0] = g_dwBSDebugFlags[1] = 0;
    bool ok = false;
    if (argc == 1)
        ok = Run(false);
#ifdef __linux__
    else if (argc == 2 && strcmp(argv[1], "--lab") == 0)
        ok = RunLab();
#endif
    printf("ItemWire: %s %s\n", argc == 1 ? "fixtures" : "lab", ok ? "PASS" : "FAIL");
    fflush(stdout);
    // Like GameMath: no full server startup, so do not run its static shutdown handlers.
    TerminateProcess(GetCurrentProcess(), ok ? 0 : 1);
    return ok ? 0 : 1;
}
