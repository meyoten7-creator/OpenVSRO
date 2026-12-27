// A native, single-owner regression. Uses the real GS lobby and overlap jobs, but no
// database, clients, actors, network sessions, account data or gameplay rewards.
#include <winsock2.h>
#include <windows.h>
#include <stdio.h>
#include <string.h>

#include "BSLib/BSDebug.h"
#include "BSLib/thread/Task.h"
#include "BSNet/Msg.h"
#include "BSNet/NetEngine.h"
#include "ServerCommon/InstanceRecords.h"
#include "ServerCommon/ShardDB.h"
#include "SR_GameServer/AsyncQuery_CharDataLoader.h"
#include "SR_GameServer/Lobby.h"
#include "SR_GameServer/MainProcess.h"

extern IBSNet* g_pBSNet;

namespace
{
const DWORD TEST_JID = 71;
const DWORD TEST_CHAR = 93;

LobbyEntry* AddEntry(CLobby& lobby, DWORD id)
{
    LobbyEntry* entry = new LobbyEntry;
    entry->m_Info.dwJID = TEST_JID;
    entry->m_Info.dw04 = id;
    entry->m_nState = 0;
    if (!lobby.Enter(entry))
    {
        delete entry;
        return NULL;
    }
    return entry;
}

bool RejectedPrepare(CLobby& lobby)
{
    // No registered Agent body. A failed request for the same JID never owned the
    // entry and must not evict it, particularly not while it represents a save.
    for (int state = 0; state <= 3; ++state)
    {
        LobbyEntry* first = AddEntry(lobby, TEST_CHAR);
        if (!first)
            return false;
        first->m_nState = state;
        if (lobby.CanEnter(TEST_JID) != 0x411 || AddEntry(lobby, TEST_CHAR + 1))
            return false;
        CMsg msg;
        msg.Reset();
        // GAME_USER_INFO::Read after mode: JID, CharID, body, client, three bytes,
        // extra fields and trailing DWORD. No message leaves the process.
        DWORD other = TEST_CHAR + 1;
        WORD body = 0;
        DWORD zero = 0;
        BYTE flags[3] = {};
        BYTE extra[sizeof(GAME_USER_INFO) - 0x1C] = {};
        msg.WriteBytes(&TEST_JID, 4);
        msg.WriteBytes(&other, 4);
        msg.WriteBytes(&body, 2);
        msg.WriteBytes(&zero, 4);
        msg.WriteBytes(flags, sizeof(flags));
        msg.WriteBytes(extra, sizeof(extra));
        msg.WriteBytes(&zero, 4);
        DWORD jid = 0;
        if (lobby.OnPrepareUser(&msg, 1, 0, &jid) != 0x418 || jid != TEST_JID ||
            msg.GetUnreadSize() || lobby.Find(TEST_JID) != first || first->m_nState != state ||
            !lobby.Remove(TEST_JID))
            return false;
    }
    return true;
}

// Drive the owner's completion route, not a socket. The worker execution is
// intentionally omitted; neither success nor failure may reach character creation.
void Complete(CMainProcess& process, AQ_CharDataLoader* job, bool success)
{
    job->m_nState = success ? ServerFramework::OVERLAP_JOB_STATE_DONE :
                              ServerFramework::OVERLAP_JOB_STATE_EXECUTE;
    CMsg ack;
    ack.Reset();
    ack.WriteBytes(&job->m_dwID, 4);
    process.OnMsg_A009(&ack, 0, 0, NULL);
}

void DeliverLate(CMainProcess& process, AQ_CharDataLoader* job, bool success)
{
    process.m_OverlapJobManager.Insert(job);
    Complete(process, job, success);
}

bool Reselect(CMainProcess& process, DWORD next, bool success)
{
    CLobby& lobby = process.m_Lobby;
    LobbyEntry* previous = AddEntry(lobby, TEST_CHAR);
    if (!previous)
        return false;
    AQ_CharDataLoader* old = AQ_CharDataLoader::Alloc();
    old->Init(TEST_JID, TEST_CHAR, CHAR_DATA_LOAD_CHAR, 0);
    previous->m_dwLoadJobID = old->m_dwID;
    previous->m_Info.w08 = 1;
    lobby.OnAgentServerClosed(1);
    if (lobby.Find(TEST_JID))
        return false;
    LobbyEntry* current = AddEntry(lobby, next);
    if (!current)
        return false;
    AQ_CharDataLoader* job = AQ_CharDataLoader::Alloc();
    job->Init(TEST_JID, next, CHAR_DATA_LOAD_CHAR, 0);
    if (!job->m_dwID || job->m_dwID == old->m_dwID)
        return false;
    current->m_dwLoadJobID = job->m_dwID;
    current->m_dwRelayID = 7;
    if (CLobby::LoadCharData(current)) // do not post twice
        return false;
    DeliverLate(process, old, success);
    if (lobby.Find(TEST_JID) != current || current->m_pPC || current->m_nState != 0 ||
        current->m_dwRelayID != 7 || current->m_dwLoadJobID != job->m_dwID ||
        !process.m_OverlapJobManager.m_mapJob.empty())
        return false;
    if (!current->ConsumeCharLoad(job) || current->m_dwLoadJobID || current->ConsumeCharLoad(job))
        return false;
    job->ReturnToPool();
    return lobby.Remove(TEST_JID) != FALSE;
}

bool RejectMismatch(CMainProcess& process)
{
    LobbyEntry entry;
    entry.m_Info.dwJID = TEST_JID;
    entry.m_Info.dw04 = TEST_CHAR;
    entry.m_nState = 0;
    AQ_CharDataLoader* job = AQ_CharDataLoader::Alloc();
    job->Init(TEST_JID, TEST_CHAR, CHAR_DATA_LOAD_CHAR, 0);
    if (entry.ConsumeCharLoad(job)) // no pending work
        return false;
    entry.m_dwLoadJobID = job->m_dwID;
    if (entry.ConsumeCharLoad(NULL))
        return false;
    for (int state = -1; state <= 3; ++state)
    {
        entry.m_nState = state;
        if (state != 0 && entry.ConsumeCharLoad(job))
            return false;
    }
    entry.m_nState = 0;
    ++entry.m_Info.dwJID;
    if (entry.ConsumeCharLoad(job))
        return false;
    --entry.m_Info.dwJID;
    ++entry.m_Info.dw04;
    if (entry.ConsumeCharLoad(job))
        return false;
    --entry.m_Info.dw04;
    job->m_nTarget = CHAR_DATA_LOAD_CHEST;
    if (entry.ConsumeCharLoad(job))
        return false;
    job->m_nTarget = CHAR_DATA_LOAD_CHAR;
    if (!entry.ConsumeCharLoad(job) || entry.ConsumeCharLoad(job))
        return false;
    // A canceled job with no replacement also goes through normal owner disposal.
    DeliverLate(process, job, true);
    return process.m_OverlapJobManager.m_mapJob.empty() && process.m_Lobby.m_mapEntry.empty();
}

bool RecycleIDs()
{
    LobbyEntry entry;
    entry.m_nState = 0;
    entry.m_Info.dwJID = TEST_JID;
    entry.m_Info.dw04 = TEST_CHAR;
    // More than one free-ID block (OverlapJob.cpp). An old consumed claim
    // never becomes valid again when its job ID or pool object is recycled.
    DWORD first = 0;
    bool reused = false;
    for (int i = 0; i < 1024; ++i)
    {
        AQ_CharDataLoader* job = AQ_CharDataLoader::Alloc();
        job->Init(TEST_JID, TEST_CHAR, CHAR_DATA_LOAD_CHAR, 0);
        if (entry.ConsumeCharLoad(job))
            return false;
        if (first == job->m_dwID)
            reused = true;
        if (!i)
            first = job->m_dwID;
        entry.m_dwLoadJobID = job->m_dwID;
        if (!entry.ConsumeCharLoad(job))
            return false;
        job->ReturnToPool();
    }
    return first && reused;
}

bool RecordType()
{
    CInstancePC pc;
    pc.InitData();
    CInstanceItem other;
    other.InitData();
    return pc.IsKindOf(CInstancePC::ThisClass()) && !other.IsKindOf(CInstancePC::ThisClass());
}

// Observe only the local output of the native relay writer, then pass it on to
// the real engine with no sessions. No listener, network traffic or successful send.
class ReplyCheck : public CNetEngine
{
public:
    int attempts = 0;
    bool correct = true;

    int __stdcall SendMsg(DWORD_PTR session, CMsg* msg) override
    {
        // Transport OK, relay 7, 0xB002, JID, failure, WORD 0x417.
        const BYTE reply[] = {1, 7, 0, 0, 0, 2, 0xB0, TEST_JID, 0, 0, 0, 2, 0x17, 4};
        ++attempts;
        if (msg->GetOpcode() != ServerFramework::SERVER_MSG_RELAY_ACK ||
            msg->GetUnreadSize() != sizeof(reply) ||
            memcmp(msg->m_pData + msg->m_wReadPos, reply, sizeof(reply)))
            correct = false;
        return CNetEngine::SendMsg(session, msg);
    }
};

bool PostAndFail(CMainProcess& process, ReplyCheck& net, CTableKeeper& tables)
{
    CTask worker;
    worker.m_pQueue = new CQueMT<CMsg*>;
    process.m_apOverlapTask[0] = &worker;
    // Matched failure, missing PC, wrong CharID. Stop before the worker would
    // run SQL; consume the job that LoadCharData actually put on task 0.
    for (int i = 0; i < 3; ++i)
    {
        LobbyEntry* entry = AddEntry(process.m_Lobby, TEST_CHAR);
        if (!entry)
            return false;
        entry->m_dwRelayID = 7;
        if (!CLobby::LoadCharData(entry) || !entry->m_dwLoadJobID || CLobby::LoadCharData(entry))
            return false;
        CMsg* request = NULL;
        if (!worker.m_pQueue->Pop(&request, 0, FALSE) || !request || !worker.m_pQueue->IsEmpty() ||
            request->GetOpcode() != ServerFramework::SERVER_MSG_OVERLAP_JOB_REQ ||
            request->GetUnreadSize() != sizeof(void*))
            return false;
        ServerFramework::COverlapJob_Local* posted = NULL;
        request->ReadPointer(posted);
        net.ReleaseMsg(request);
        AQ_CharDataLoader* job = static_cast<AQ_CharDataLoader*>(posted);
        if (!job || job->m_dwID != entry->m_dwLoadJobID || job->m_dwJID != TEST_JID ||
            job->m_dwCharID != TEST_CHAR || job->m_nTarget != CHAR_DATA_LOAD_CHAR ||
            job->m_pOwner != process.m_pMainTask)
            return false;
        if (i == 2)
        {
            job->m_Data.m_pRecord = tables.GetTable(1)->CreateRecord();
            static_cast<CInstancePC*>(job->m_Data.m_pRecord)->CharID = TEST_CHAR + 1;
        }
        Complete(process, job, i != 0);
        if (process.m_Lobby.Find(TEST_JID) || !process.m_OverlapJobManager.m_mapJob.empty() ||
            net.attempts != i + 1 || !net.correct)
            return false;
    }
    worker.m_pQueue->Stop();
    LobbyEntry* last = AddEntry(process.m_Lobby, TEST_CHAR);
    bool refused = last && !CLobby::LoadCharData(last) && !last->m_dwLoadJobID &&
                   process.m_OverlapJobManager.m_mapJob.empty() && process.m_Lobby.Remove(TEST_JID);
    process.m_apOverlapTask[0] = NULL;
    DWORD total, used, freeCount;
    net.GetMsgPool()->GetCounters(&total, &used, &freeCount);
    return refused && total && !used && freeCount == total && net.attempts == 3;
}

// Use the shard's real MT record pools, but do not describe SQL columns or open a
// connection. In particular no character procedure or expiry processing runs.
bool PendingRows(CMainProcess& process, CTableKeeper& tables, bool success, bool shutdown)
{
    AQ_CharDataLoader* job = AQ_CharDataLoader::Alloc();
    job->Init(TEST_JID, TEST_CHAR, CHAR_DATA_LOAD_CHAR, 0);
    PCData& data = job->m_Data;
    data.m_pRecord = tables.GetTable(1)->CreateRecord();
    static_cast<CInstancePC*>(data.m_pRecord)->CharID = TEST_CHAR;
    data.m_listItem.push_back(tables.GetTable(4)->CreateRecord());
    data.m_listAvatarItem.push_back(tables.GetTable(4)->CreateRecord());
    data.m_mapItemEntry[1].listItem.push_back(tables.GetTable(4)->CreateRecord());
    data.m_listGameWorldData.push_back(tables.GetTable(0x1A)->CreateRecord());
    data.m_pTrijob = tables.GetTable(0x1F)->CreateRecord();
    if (success)
        data.m_pSafeTrade = tables.GetTable(0x31)->CreateRecord();
    job->m_listBlocked.push_back(tables.GetTable(0x24)->CreateRecord());
    data.m_listCollectionBook.push_back(tables.GetTable(0x37)->CreateRecord());
    if (shutdown) // ServerProcess.cpp: ReleaseAll returns jobs without a completion
    {
        process.m_OverlapJobManager.Insert(job);
        process.m_OverlapJobManager.ReleaseAll();
    }
    else
        DeliverLate(process, job, success);
    bool empty = true;
    for (unsigned i = 0; i < tables.GetTables().size(); ++i)
    {
        CDBTable* table = tables.GetTables()[i];
        if (!table)
            continue;
        DWORD used, total;
        table->GetRecordUsage(&used, &total);
        if (used)
        {
            printf("CharacterLoad: retained slot %u records %u\n", i, (unsigned)used);
            empty = false;
        }
    }
    return empty;
}

// A handoff is different from a discard. The two records still owned by the
// receiver must remain in use after the job is returned, until that owner frees them.
bool TakeOnce(CTableKeeper& tables)
{
    AQ_CharDataLoader* job = AQ_CharDataLoader::Alloc();
    job->Init(TEST_JID, TEST_CHAR, CHAR_DATA_LOAD_CHAR, 0);
    CInstanceItem other;
    other.InitData();
    job->m_Data.m_pRecord = &other;
    if (job->TakeLoginData())
        return false;
    CDBTable* pcs = tables.GetTable(1);
    CDBTable* trades = tables.GetTable(0x1F);
    CDBRecord* record = pcs->CreateRecord();
    CDBRecord* trade = trades->CreateRecord();
    static_cast<CInstancePC*>(record)->CharID = TEST_CHAR;
    job->m_Data.m_pRecord = record;
    job->m_Data.m_pTrijob = trade;
    PCData* data = job->TakeLoginData();
    if (data != &job->m_Data || job->TakeLoginData())
        return false;
    data->Clear();
    job->ReturnToPool();
    DWORD pcUsed, tradeUsed, total;
    pcs->GetRecordUsage(&pcUsed, &total);
    trades->GetRecordUsage(&tradeUsed, &total);
    if (pcUsed != 1 || tradeUsed != 1)
        return false;
    pcs->FreeRecord(record);
    trades->FreeRecord(trade);
    return true;
}

bool LoadRecords(CMainProcess& process, ReplyCheck& net)
{
    CDBSessionMgr disconnected;
    CTableKeeper& tables = GetSingleton_CShardDB()->m_InstanceTables;
    if (!tables.Init(&disconnected, 0x39) ||
        !tables.RegisterTable(1, &CInstancePC::s_TableInfo, TRUE, FALSE) ||
        !tables.RegisterTable(4, &CInstanceItem::s_TableInfo, TRUE, FALSE) ||
        !tables.RegisterTable(0x1A, &CCharInstanceGameWorldData::s_TableInfo, TRUE, FALSE) ||
        !tables.RegisterTable(0x1F, &CInstanceCharTrijob::s_TableInfo, TRUE, FALSE) ||
        !tables.RegisterTable(0x24, &CInstanceBlockedWhispererEntity::s_TableInfo, TRUE, FALSE) ||
        !tables.RegisterTable(0x31, &CInstanceCharTrijobSafeTrade::s_TableInfo, TRUE, FALSE) ||
        !tables.RegisterTable(0x37, &CInstanceCollectionBook::s_TableInfo, TRUE, FALSE))
        return false;
    bool ok = net.attempts == 0 && PostAndFail(process, net, tables) && TakeOnce(tables) &&
              PendingRows(process, tables, true, false) && PendingRows(process, tables, false, false) &&
              PendingRows(process, tables, true, true) &&
              net.attempts == 3;
    tables.DeleteAllTables();
    tables.m_pSession = NULL;
    return ok;
}

bool Check(const char* name, bool pass)
{
    printf("CharacterLoad: %s %s\n", name, pass ? "PASS" : "FAIL");
    fflush(stdout);
    return pass;
}
} // namespace

int main()
{
    g_dwBSDebugFlags[0] = g_dwBSDebugFlags[1] = 0;
    CMainProcess* process = new CMainProcess;
    ReplyCheck* net = new ReplyCheck;
    g_pBSNet = net;
    CLobby& lobby = process->m_Lobby;
    // Real task object, no threads started. Every job belongs to this main task.
    CTask owner;
    process->m_pMainTask = &owner;
    bool ok = Check("rejected prepare preserves owner", RejectedPrepare(lobby)) &&
              Check("record type", RecordType()) &&
              Check("same PC after stale success", Reselect(*process, TEST_CHAR, true)) &&
              Check("same PC after stale failure", Reselect(*process, TEST_CHAR, false)) &&
              Check("other PC after stale success", Reselect(*process, TEST_CHAR + 1, true)) &&
              Check("other PC after stale failure", Reselect(*process, TEST_CHAR + 1, false)) &&
              Check("state, job, identity and one-shot checks", RejectMismatch(*process)) &&
              Check("1024 pool cycles including reused IDs", RecycleIDs()) &&
              Check("queue, failure reply and canceled records", LoadRecords(*process, *net));
    process->m_pMainTask = NULL;
    lobby.Clear();
    fflush(stdout);
    // Like GameMath, this test never booted the world; don't run server shutdown.
    TerminateProcess(GetCurrentProcess(), ok ? 0 : 1);
    return ok ? 0 : 1;
}
