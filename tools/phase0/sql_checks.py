"""Read-only checks for the three reviewed restores. No player samples or write tests."""
import argparse
from collections import defaultdict
import json
from pathlib import Path
import re

from catalog import QUERIES
from sql_audit import fetch, json_file, local_client, now, quoted, require
from sql_extract import csv_file, validate_restores

# These are explicitly scoped predicates, not assumptions about what is corrupt.
# A nonzero result may be a deliberate sentinel, inactive definition or policy.
# Target identifiers were verified in the catalog before writing these checks.
PROBES = {
    'active_object_zero_id': '_RefObjCommon WHERE Service<>0 AND ID=0',
    'active_duplicate_code_groups_db_collation': '''(SELECT CodeName128 FROM dbo._RefObjCommon
        WHERE Service<>0 GROUP BY CodeName128 HAVING COUNT_BIG(*)>1) q''',
    'active_duplicate_id_groups': '''(SELECT ID FROM dbo._RefObjCommon WHERE Service<>0
        GROUP BY ID HAVING COUNT_BIG(*)>1) q''',
    'item_missing_derived': '''_RefObjCommon c WHERE Service<>0 AND Bionic=0 AND TypeID1=3 AND
        NOT EXISTS(SELECT 1 FROM dbo._RefObjItem i WHERE i.ID=c.Link)''',
    'bionic_tid1_1_missing_derived': '''_RefObjCommon c WHERE Service<>0 AND Bionic=1 AND TypeID1=1 AND
        NOT EXISTS(SELECT 1 FROM dbo._RefObjChar i WHERE i.ID=c.Link)''',
    'struct_tid1_4_missing_derived': '''_RefObjCommon c WHERE Service<>0 AND Bionic=0 AND TypeID1=4 AND
        NOT EXISTS(SELECT 1 FROM dbo._RefObjStruct i WHERE i.ID=c.Link)''',
    'expendable_maxstack_over_byte': '''_RefObjCommon c JOIN dbo._RefObjItem i ON c.Link=i.ID
        WHERE c.Service<>0 AND c.Bionic=0 AND c.TypeID1=3 AND c.TypeID2=3 AND i.MaxStack>255''',
    'expendable_maxstack_below_one': '''_RefObjCommon c JOIN dbo._RefObjItem i ON c.Link=i.ID
        WHERE c.Service<>0 AND c.Bionic=0 AND c.TypeID1=3 AND c.TypeID2=3 AND i.MaxStack<1''',
    'active_item_drop_path_xxx_or_empty': '''_RefObjCommon WHERE Service<>0 AND Bionic=0 AND TypeID1=3
        AND (AssocFileDrop128 IS NULL OR AssocFileDrop128 IN ('','xxx'))''',
    'character_zero_id': '_Char WHERE CharID=0',
    'nonzero_character_missing_user_map': '''_Char c WHERE c.CharID<>0 AND NOT EXISTS
        (SELECT 1 FROM dbo._User u WHERE u.CharID=c.CharID)''',
    'nonzero_character_multiple_user_rows': '''(SELECT CharID FROM dbo._User WHERE CharID<>0
        GROUP BY CharID HAVING COUNT_BIG(*)>1) q''',
    'nonzero_char_ref_missing_or_disabled': '''_Char c WHERE c.CharID<>0 AND NOT EXISTS
        (SELECT 1 FROM dbo._RefObjCommon r WHERE r.ID=c.RefObjID AND r.Service<>0)''',
    'nonzero_char_no_level_definition': '''_Char c WHERE c.CharID<>0 AND NOT EXISTS
        (SELECT 1 FROM dbo._RefLevel r WHERE r.Lvl=c.CurLevel)''',
    'nonzero_char_no_region_exact_numeric_match': '''_Char c WHERE c.CharID<>0 AND NOT EXISTS
        (SELECT 1 FROM dbo._RefRegion r WHERE r.wRegionID=c.LatestRegion)''',
    'nonzero_char_missing_skill_or_disabled': '''_CharSkill c WHERE c.CharID<>0 AND NOT EXISTS
        (SELECT 1 FROM dbo._RefSkill r WHERE r.ID=c.SkillID AND r.Service<>0)''',
    'nonzero_char_missing_mastery': '''_CharSkillMastery c WHERE c.CharID<>0 AND NOT EXISTS
        (SELECT 1 FROM dbo._RefSkillMastery r WHERE r.ID=c.MasteryID)''',
    'nonzero_char_missing_quest_or_disabled': '''_CharQuest c WHERE c.CharID<>0 AND NOT EXISTS
        (SELECT 1 FROM dbo._RefQuest r WHERE r.ID=c.QuestID AND r.Service<>0)''',
    'inventory_slot_item_zero': '_Inventory WHERE ItemID=0',
    'item_id_zero': '_Items WHERE ID64=0',
    'nonzero_item_ref_missing_or_disabled': '''_Items i WHERE ID64<>0 AND NOT EXISTS
        (SELECT 1 FROM dbo._RefObjCommon r WHERE r.ID=i.RefItemID AND r.Service<>0 AND r.TypeID1=3)''',
    'nonzero_item_without_pool_row': '''_Items i WHERE ID64<>0 AND NOT EXISTS
        (SELECT 1 FROM dbo._ItemPool p WHERE p.ItemID=i.ID64)''',
    'nonzero_serial_duplicate_groups': '''(SELECT Serial64 FROM dbo._Items WHERE Serial64<>0
        GROUP BY Serial64 HAVING COUNT_BIG(*)>1) q''',
    'binding_without_nonzero_item': '''_BindingOptionWithItem b WHERE b.nItemDBID<>0 AND NOT EXISTS
        (SELECT 1 FROM dbo._Items i WHERE i.ID64=b.nItemDBID)''',
    'active_gacha_missing_or_inactive_item': '''_RefGachaItemSet x WHERE x.Service<>0 AND NOT EXISTS
        (SELECT 1 FROM dbo._RefObjCommon c WHERE c.Service<>0 AND c.TypeID1=3 AND c.ID=x.RefItemID)''',
    'nonzero_service_drop_assign_missing_or_inactive_item': '''_RefDropItemAssign x WHERE x.Service<>0 AND NOT EXISTS
        (SELECT 1 FROM dbo._RefObjCommon c WHERE c.Service<>0 AND c.TypeID1=3 AND c.ID=x.RefItemID)''',
    'enabled_link_no_enabled_target': '''_RefTeleLink x WHERE x.Service<>0 AND NOT EXISTS
        (SELECT 1 FROM dbo._RefTeleport t WHERE t.Service<>0 AND t.ID=x.TargetTeleport)''',
    'enabled_link_no_enabled_origin': '''_RefTeleLink x WHERE x.Service<>0 AND NOT EXISTS
        (SELECT 1 FROM dbo._RefTeleport t WHERE t.Service<>0 AND t.ID=x.OwnerTeleport)''',
    'nest_missing_hive': 'Tab_RefNest x WHERE NOT EXISTS(SELECT 1 FROM dbo.Tab_RefHive h WHERE h.dwHiveID=x.dwHiveID)',
    'nest_missing_tactics': '''Tab_RefNest x WHERE NOT EXISTS
        (SELECT 1 FROM dbo.Tab_RefTactics t WHERE t.dwTacticsID=x.dwTacticsID)''',
    'tactics_obj_missing_or_inactive': '''Tab_RefTactics x WHERE NOT EXISTS
        (SELECT 1 FROM dbo._RefObjCommon c WHERE c.Service<>0 AND c.ID=x.dwObjID)''',
}
STORES = ('_Inventory', '_InventoryForAvatar', '_InventoryForLinkedStorage', '_Chest', '_InvCOS', '_GuildChest')


def count(c, fragment):
    # Only constants from this file, not parameters or external strings.
    prefix = '' if fragment.startswith('(') else 'dbo.'
    return fetch(c, 'SELECT COUNT_BIG(*) AS n FROM ' + prefix + fragment)[0]['n']


def foreign_keys(c, db):
    names = {t['object_id']: quoted(t['schema']) + '.' + quoted(t['name']) for t in fetch(c, QUERIES['tables'])}
    groups = defaultdict(list)
    for r in fetch(c, QUERIES['foreign-keys']):
        groups[r['object_id']].append(r)
    for oid, keys in groups.items():
        h = keys[0]
        child, parent = names[h['parent_object_id']], names[h['referenced_object_id']]
        # MATCH SIMPLE: at least one NULL exempts the composite key.
        test = ' AND '.join('x.' + quoted(k['child_column']) + ' IS NOT NULL' for k in keys)
        match = ' AND '.join('p.' + quoted(k['parent_column']) + '=x.' + quoted(k['child_column']) for k in keys)
        sql = 'SELECT COUNT_BIG(*) AS n FROM ' + child + ' x WHERE ' + test
        n = fetch(c, sql)[0]['n']
        missing = fetch(c, sql + ' AND NOT EXISTS (SELECT 1 FROM ' + parent + ' p WHERE ' + match + ')')[0]['n']
        yield dict(database=db, object_id=oid, name=h['name'], child=child, parent=parent,
                   checked_rows=n, missing_parent_rows=missing, untrusted=h['is_not_trusted'], disabled=h['is_disabled'])


def shard(c):
    checks = {k: count(c, sql) for k, sql in PROBES.items()}
    for store in STORES:
        checks[store + '_missing_nonzero_item'] = count(c, store + ' x WHERE x.ItemID<>0 AND NOT EXISTS '
                                                       '(SELECT 1 FROM dbo._Items i WHERE i.ID64=x.ItemID)')
    union = ' UNION ALL '.join('SELECT ItemID FROM dbo.' + t + ' WHERE ItemID<>0' for t in STORES)
    checks['multi_slot_nonzero_item_groups'] = count(c, '(SELECT ItemID FROM (' + union +
                                                   ') s GROUP BY ItemID HAVING COUNT_BIG(*)>1) q')
    checks['nonzero_items_outside_six_slot_tables'] = count(c, '_Items i WHERE i.ID64<>0 AND NOT EXISTS '
                                                          '(SELECT 1 FROM (' + union + ') s WHERE s.ItemID=i.ID64)')
    types = fetch(c, '''SELECT Service,Bionic,TypeID1,TypeID2,COUNT_BIG(*) AS n FROM dbo._RefObjCommon
        GROUP BY Service,Bionic,TypeID1,TypeID2 ORDER BY Service,Bionic,TypeID1,TypeID2''')
    # Only four non-player reference rows already named by the world_play harness.
    fixtures = fetch(c, '''SELECT c.ID,c.CodeName128,c.Service,c.CashItem,c.Bionic,c.TypeID1,c.TypeID2,
        c.TypeID3,c.TypeID4,c.CanDrop,c.CanPick,c.Country,c.DecayTime,c.Link,i.MaxStack,c.NameStrID128,
        c.DescStrID128,c.AssocFileObj128,c.AssocFileDrop128,c.AssocFileIcon128,
        (SELECT COUNT_BIG(*) FROM dbo._RefObjCommon d WHERE d.Service<>0 AND d.CodeName128=c.CodeName128)
        AS enabled_code_count FROM dbo._RefObjCommon c LEFT JOIN dbo._RefObjItem i ON c.Link=i.ID
        WHERE c.ID IN (%s,%s,%s,%s) AND c.TypeID1=3 ORDER BY c.ID''', (4, 11, 61, 62))
    for row in fixtures:
        require(all(not isinstance(v, str) or re.fullmatch(r'[A-Za-z0-9_.\\/-]{1,128}', v)
                    for v in row.values()), 'unexpected fixture strings; review privately')
    require([r['ID'] for r in fixtures] == [4, 11, 61, 62] and
            all(r['Service'] and r['enabled_code_count'] == 1 and r['MaxStack'] for r in fixtures),
            'unexpected target reference fixture set')
    return checks, types, fixtures


def reconcile(c, checks):
    """Stratify exceptions; no item IDs, character IDs, text or account data leave SQL."""
    results = {}
    lost = '''FROM dbo._BindingOptionWithItem b WHERE b.nItemDBID<>0 AND NOT EXISTS
        (SELECT 1 FROM dbo._Items i WHERE i.ID64=b.nItemDBID)'''
    def totals(key, query):
        row, = fetch(c, query)
        require(all(isinstance(v, int) and v >= 0 for v in row.values()), 'review aggregate shapes')
        results[key] = row
        return row
    missing = totals('unmatched_bindings', 'SELECT COUNT_BIG(*) AS n, COUNT(DISTINCT b.nItemDBID) AS ids, '
                     'COUNT_BIG(CASE WHEN b.nItemDBID<0 THEN 1 END) AS negative ' + lost)
    require(missing['n'] == checks['binding_without_nonzero_item'], 'unmatched binding count changed')
    for kind, predicate in [('no_pool_row', 'NOT EXISTS'), ('has_pool_row', 'EXISTS')]:
        missing[kind] = fetch(c, 'SELECT COUNT_BIG(*) AS n ' + lost + ' AND ' + predicate +
                              ' (SELECT 1 FROM dbo._ItemPool p WHERE p.ItemID=b.nItemDBID)')[0]['n']
    require(missing['has_pool_row'] + missing['no_pool_row'] == missing['n'], 'binding reconciliation')
    nest = totals('unmatched_nests', '''SELECT COUNT_BIG(*) AS n, COUNT(DISTINCT dwTacticsID) AS ids,
        COUNT_BIG(CASE WHEN dwTacticsID=0 THEN 1 END) AS zero_id,
        COUNT_BIG(CASE WHEN btFlag=0 THEN 1 END) AS flag_zero,
        COUNT_BIG(CASE WHEN btType=0 THEN 1 END) AS type_zero,
        COUNT_BIG(CASE WHEN btType=1 THEN 1 END) AS type_one,
        COUNT_BIG(CASE WHEN dwMaxTotalCount>0 THEN 1 END) AS positive_max
        FROM dbo.Tab_RefNest x WHERE NOT EXISTS
        (SELECT 1 FROM dbo.Tab_RefTactics t WHERE t.dwTacticsID=x.dwTacticsID)''')
    require(nest['n'] == checks['nest_missing_tactics'], 'nest reconciliation')
    inactive = totals('unresolved_tactic_objects', '''SELECT COUNT_BIG(*) AS n,
        COUNT_BIG(CASE WHEN t.dwObjID=0 THEN 1 END) AS zero_id,
        COUNT_BIG(CASE WHEN c.ID IS NULL THEN 1 END) AS missing,
        COUNT_BIG(CASE WHEN c.Service=0 THEN 1 END) AS inactive
        FROM dbo.Tab_RefTactics t LEFT JOIN dbo._RefObjCommon c ON c.ID=t.dwObjID
        WHERE c.ID IS NULL OR c.Service=0''')
    require(inactive['n'] == checks['tactics_obj_missing_or_inactive'], 'tactics reconciliation')
    inactive['nest_rows'] = fetch(c, '''SELECT COUNT_BIG(*) AS n FROM dbo.Tab_RefNest n
        JOIN dbo.Tab_RefTactics t ON t.dwTacticsID=n.dwTacticsID WHERE NOT EXISTS
        (SELECT 1 FROM dbo._RefObjCommon c WHERE c.Service<>0 AND c.ID=t.dwObjID)''')[0]['n']
    totals('pool_membership', '''SELECT COUNT_BIG(*) AS n,
        COUNT_BIG(CASE WHEN p.InUse<>0 AND i.ID64 IS NULL THEN 1 END) AS nonzero_without_item,
        COUNT_BIG(CASE WHEN p.InUse=0 AND i.ID64 IS NOT NULL THEN 1 END) AS zero_with_item
        FROM dbo._ItemPool p LEFT JOIN dbo._Items i ON i.ID64=p.ItemID WHERE p.ItemID<>0''')
    return results


def run(connect, report, out):
    names = validate_restores(connect, report)
    all_keys = []
    out.mkdir(mode=0o700, exist_ok=False)
    result = dict(checked_utc=now(), checkout=report['checkout'], compared_stores=STORES)
    for db, target in names.items():
        with connect(target) as c:
            all_keys.extend(foreign_keys(c, db))
            if db == 'SRO_VT_SHARD':
                result['shard_counts'], types, rows = shard(c)
                result['review'] = reconcile(c, result['shard_counts'])
                csv_file(out / 'object-types.csv', types)
                csv_file(out / 'item-fixtures.csv', rows)
    result['constraints_checked'] = len(all_keys)
    result['unmatched_fk_rows_sum'] = sum(x['missing_parent_rows'] for x in all_keys)
    csv_file(out / 'fk-scan.csv', all_keys)
    json_file(out / 'checks.json', result)


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('report', type=Path)
    p.add_argument('output', type=Path)
    p.add_argument('--login', required=True)
    args = p.parse_args()
    run(local_client(args.login), json.loads(args.report.read_text(encoding='utf-8')), args.output)
