"""SQL Server 2022 catalog projections (compatible with these level-100 databases).

All joins are within one restored database. Object IDs alone are NOT unique
across restores. No principal names, SIDs, credentials, physical source paths,
connection strings, user values or free-form property text in the public set.
"""

QUERIES = {
    'objects': '''SELECT o.object_id, SCHEMA_NAME(o.schema_id) AS [schema], o.name,
        RTRIM(o.type) AS kind, o.type_desc, o.parent_object_id, o.create_date, o.modify_date
        FROM sys.objects o WHERE o.is_ms_shipped=0 ORDER BY [schema], o.name, o.object_id''',
    'tables': '''SELECT object_id, SCHEMA_NAME(schema_id) AS [schema], name, lob_data_space_id,
        filestream_data_space_id, lock_escalation_desc, is_memory_optimized, temporal_type_desc,
        is_filetable, is_external, is_replicated, is_tracked_by_cdc, is_node, is_edge, ledger_type_desc
        FROM sys.tables WHERE is_ms_shipped=0 ORDER BY [schema], name''',
    'columns': '''SELECT o.object_id, SCHEMA_NAME(o.schema_id) AS [schema], o.name AS [object],
        RTRIM(o.type) AS kind, c.column_id, c.name, TYPE_NAME(c.user_type_id) AS sql_type,
        c.max_length AS max_bytes, c.precision, c.scale, c.collation_name, c.is_nullable,
        c.is_ansi_padded, c.is_identity, CAST(i.seed_value AS nvarchar(100)) AS seed,
        CAST(i.increment_value AS nvarchar(100)) AS increment_by, i.is_not_for_replication,
        c.is_computed, cc.definition AS computed_expression, cc.is_persisted, c.is_rowguidcol,
        CONVERT(bit,CASE WHEN c.system_type_id=189 THEN 1 ELSE 0 END) AS is_rowversion,
        c.default_object_id, c.rule_object_id, c.is_sparse, c.is_column_set, c.is_filestream,
        c.is_hidden, c.is_masked, c.encryption_type_desc, c.generated_always_type_desc
        FROM sys.columns c JOIN sys.objects o ON c.object_id=o.object_id
        LEFT JOIN sys.identity_columns i ON c.object_id=i.object_id AND c.column_id=i.column_id
        LEFT JOIN sys.computed_columns cc ON c.object_id=cc.object_id AND c.column_id=cc.column_id
        WHERE o.is_ms_shipped=0 ORDER BY [schema], [object], c.column_id''',
    'defaults': '''SELECT object_id, parent_object_id, parent_column_id, name, definition AS expression,
        is_system_named FROM sys.default_constraints WHERE is_ms_shipped=0 ORDER BY object_id''',
    'checks': '''SELECT object_id, parent_object_id, parent_column_id, name, definition AS expression,
        is_disabled, is_not_trusted, is_not_for_replication, is_system_named FROM sys.check_constraints
        WHERE is_ms_shipped=0 ORDER BY object_id''',
    'keys': '''SELECT object_id, parent_object_id, name, RTRIM(type) AS kind,
        unique_index_id, is_system_named FROM sys.key_constraints WHERE is_ms_shipped=0 ORDER BY object_id''',
    'foreign-keys': '''SELECT f.object_id, f.name, c.constraint_column_id, f.parent_object_id,
        OBJECT_NAME(f.parent_object_id) AS child_table, c.parent_column_id,
        COL_NAME(f.parent_object_id,c.parent_column_id) AS child_column,
        f.referenced_object_id, OBJECT_NAME(f.referenced_object_id) AS parent_table,
        c.referenced_column_id, COL_NAME(f.referenced_object_id,c.referenced_column_id) AS parent_column,
        f.key_index_id, f.update_referential_action_desc, f.delete_referential_action_desc,
        f.is_disabled, f.is_not_trusted, f.is_not_for_replication, f.is_system_named
        FROM sys.foreign_keys f JOIN sys.foreign_key_columns c ON f.object_id=c.constraint_object_id
        WHERE f.is_ms_shipped=0 ORDER BY f.object_id, c.constraint_column_id''',
    'indexes': '''SELECT i.object_id, o.name AS [object], i.index_id, i.name, i.type_desc, i.data_space_id,
        ds.name AS storage, i.is_unique, i.is_primary_key, i.is_unique_constraint, i.is_disabled,
        i.is_hypothetical, i.fill_factor, i.is_padded, i.ignore_dup_key, i.allow_row_locks, i.allow_page_locks,
        i.has_filter, i.filter_definition AS expression, i.optimize_for_sequential_key, s.no_recompute
        FROM sys.indexes i JOIN sys.objects o ON o.object_id=i.object_id
        LEFT JOIN sys.data_spaces ds ON ds.data_space_id=i.data_space_id
        LEFT JOIN sys.stats s ON s.object_id=i.object_id AND s.stats_id=i.index_id
        WHERE o.is_ms_shipped=0 ORDER BY i.object_id, i.index_id''',
    'index-members': '''SELECT c.object_id, c.index_id, c.index_column_id, c.column_id,
        COL_NAME(c.object_id,c.column_id) AS name, c.key_ordinal, c.partition_ordinal,
        c.is_descending_key, c.is_included_column FROM sys.index_columns c
        JOIN sys.objects o ON c.object_id=o.object_id WHERE o.is_ms_shipped=0
        ORDER BY c.object_id, c.index_id, c.index_column_id''',
    'partitions': '''SELECT p.object_id, p.index_id, p.partition_number, p.data_compression_desc,
        p.xml_compression_desc, p.rows AS metadata_rows_not_authoritative FROM sys.partitions p
        JOIN sys.objects o ON p.object_id=o.object_id WHERE o.is_ms_shipped=0
        ORDER BY p.object_id, p.index_id, p.partition_number''',
    'triggers': '''SELECT t.object_id, t.name, t.parent_class_desc, t.parent_id, t.type_desc,
        t.is_disabled, t.is_instead_of_trigger, t.is_not_for_replication, e.type_desc AS [event],
        e.is_first, e.is_last FROM sys.triggers t LEFT JOIN sys.trigger_events e ON e.object_id=t.object_id
        WHERE t.is_ms_shipped=0 ORDER BY t.object_id, e.type''',
    'parameters': '''SELECT p.object_id, o.name AS [object], p.parameter_id, p.name,
        TYPE_NAME(p.user_type_id) AS sql_type, p.max_length AS max_bytes, p.precision, p.scale,
        p.is_output, p.is_readonly, p.is_cursor_ref, p.is_nullable, p.has_default_value AS catalog_default_flag
        FROM sys.parameters p JOIN sys.objects o ON p.object_id=o.object_id WHERE o.is_ms_shipped=0
        ORDER BY p.object_id, p.parameter_id''',
    'dependencies': '''SELECT d.referencing_id, OBJECT_NAME(d.referencing_id) AS caller,
        d.referencing_minor_id, d.referencing_class_desc, d.is_schema_bound_reference,
        d.referenced_class_desc, CONVERT(bit, CASE WHEN d.referenced_server_name IS NULL THEN 0 ELSE 1 END) AS remote,
        d.referenced_database_name, d.referenced_schema_name, d.referenced_entity_name,
        d.referenced_id, d.referenced_minor_id, d.is_caller_dependent, d.is_ambiguous
        FROM sys.sql_expression_dependencies d LEFT JOIN sys.objects o ON d.referencing_id=o.object_id
        WHERE o.is_ms_shipped=0 OR d.referencing_class=12
        ORDER BY d.referencing_id, d.referencing_minor_id, d.referenced_database_name,
        d.referenced_schema_name, d.referenced_entity_name, d.referenced_id, d.referenced_minor_id''',
    'schemas': '''SELECT s.schema_id, CASE WHEN EXISTS(SELECT 1 FROM sys.objects o
        WHERE o.schema_id=s.schema_id AND o.is_ms_shipped=0) OR s.schema_id<=4 OR s.schema_id>=16384
        THEN s.name ELSE N'[private schema]' END AS name, s.principal_id FROM sys.schemas s ORDER BY s.schema_id''',
    'principals': '''SELECT principal_id, CASE WHEN is_fixed_role=1 OR principal_id<=4 THEN name
        ELSE N'[redacted]' END AS principal, type_desc, authentication_type_desc, is_fixed_role,
        owning_principal_id FROM sys.database_principals ORDER BY principal_id''',
    'role-members': '''SELECT role_principal_id, member_principal_id FROM sys.database_role_members
        ORDER BY role_principal_id, member_principal_id''',
    'permissions': '''SELECT class_desc, major_id, minor_id, grantee_principal_id, grantor_principal_id,
        state_desc, permission_name FROM sys.database_permissions ORDER BY class, major_id, minor_id,
        grantee_principal_id, grantor_principal_id, permission_name''',
    'properties': '''SELECT class_desc, major_id, minor_id, name, CONVERT(nvarchar(30),
        SQL_VARIANT_PROPERTY(value,'BaseType')) AS value_type, DATALENGTH(value) AS value_bytes
        FROM sys.extended_properties ORDER BY class, major_id, minor_id, name''',
    'db-settings': '''SELECT configuration_id, name, CONVERT(nvarchar(128),value) AS setting,
        CONVERT(nvarchar(128),value_for_secondary) AS setting_secondary, is_value_default
        FROM sys.database_scoped_configurations ORDER BY configuration_id''',
    'data-spaces': '''SELECT data_space_id, name, type_desc, is_default, is_system
        FROM sys.data_spaces ORDER BY data_space_id''',
    'files': '''SELECT file_id, name, type_desc, data_space_id, state_desc, size AS size_pages,
        max_size AS max_pages, growth, is_percent_growth, is_read_only, is_sparse
        FROM sys.database_files ORDER BY file_id''',
}

# Absence is measured, not inferred from the names of application objects. Any
# unexpected nonzero counts require an additional type-specific review.
SPECIAL = {
    'synonyms': 'synonyms', 'sequences': 'sequences', 'table_types': 'table_types',
    'user_types': 'types WHERE is_user_defined=1', 'assemblies': 'assemblies WHERE is_user_defined=1',
    'clr_modules': 'assembly_modules', 'user_xml': 'xml_schema_collections WHERE xml_collection_id>1',
    'partition_functions': 'partition_functions', 'partition_schemes': 'partition_schemes',
    'fulltext_catalogs': 'fulltext_catalogs', 'fulltext_indexes': 'fulltext_indexes',
    'ddl_triggers': 'triggers WHERE parent_class=0 AND is_ms_shipped=0',
    'external_tables': 'external_tables', 'security_policies': 'security_policies',
    'external_sources': 'external_data_sources', 'database_credentials': 'database_scoped_credentials',
    'change_tracking_tables': 'change_tracking_tables', 'service_queues': 'service_queues WHERE is_ms_shipped=0',
    'native_compiled_modules': 'sql_modules WHERE uses_native_compilation=1',
    'masked_columns': 'masked_columns', 'plan_guides': 'plan_guides', 'spatial_indexes': 'spatial_indexes',
    'xml_indexes': 'xml_indexes', 'columnstore': 'indexes WHERE type IN (5,6)',
    'database_encryption': 'databases WHERE database_id=DB_ID() AND is_encrypted=1',
}

MODULES = '''SELECT m.object_id, SCHEMA_NAME(o.schema_id) AS [schema], o.name, RTRIM(o.type) AS kind,
    m.uses_ansi_nulls, m.uses_quoted_identifier, m.is_schema_bound, m.execute_as_principal_id,
    DATALENGTH(m.definition) AS bytes_utf16, HASHBYTES('SHA2_256',m.definition) AS sql_digest,
    CONVERT(varbinary(max),m.definition) AS body FROM sys.sql_modules m JOIN sys.objects o
    ON m.object_id=o.object_id WHERE o.is_ms_shipped=0 ORDER BY m.object_id'''

# Describes, does NOT invoke the module. Never expose error text or free-form result aliases.
RESULTS = '''SELECT column_ordinal, is_nullable, system_type_name, collation_name, error_number,
    error_type_desc FROM sys.dm_exec_describe_first_result_set_for_object(%s,0) ORDER BY column_ordinal'''
