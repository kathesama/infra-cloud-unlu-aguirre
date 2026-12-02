BEGIN;

DO $roles$
DECLARE
    role_name text;
BEGIN
    FOREACH role_name IN ARRAY ARRAY['cdke_app', 'cdke_eval_v0', 'cdke_eval_v1']
    LOOP
        IF NOT EXISTS (SELECT FROM pg_roles WHERE rolname = role_name) THEN
            EXECUTE format('CREATE ROLE %I NOLOGIN NOINHERIT', role_name);
        END IF;
    END LOOP;
END
$roles$;

GRANT USAGE ON SCHEMA public TO cdke_app, cdke_eval_v0, cdke_eval_v1;
GRANT SELECT ON corpus_records TO cdke_app, cdke_eval_v0, cdke_eval_v1;
GRANT INSERT (id, corpus_version, source_id, source_url, source_hash, content_hash, content, metadata),
      UPDATE (embedding) ON corpus_records TO cdke_app;
GRANT SELECT, INSERT, UPDATE ON knowledge_gaps TO cdke_app;
GRANT INSERT ON request_events TO cdke_app;
GRANT SELECT (request_id) ON request_events TO cdke_app;
GRANT SELECT (id) ON knowledge_gaps, request_events TO cdke_eval_v0, cdke_eval_v1;

ALTER TABLE corpus_records ENABLE ROW LEVEL SECURITY;
DROP POLICY IF EXISTS cdke_app_read ON corpus_records;
CREATE POLICY cdke_app_read ON corpus_records FOR SELECT TO cdke_app USING (true);
DROP POLICY IF EXISTS cdke_app_insert_delta ON corpus_records;
CREATE POLICY cdke_app_insert_delta ON corpus_records FOR INSERT TO cdke_app
    WITH CHECK (corpus_version ~ '^v[01]-gap-[0-9a-f]{12}$');
DROP POLICY IF EXISTS cdke_app_update_delta ON corpus_records;
CREATE POLICY cdke_app_update_delta ON corpus_records FOR UPDATE TO cdke_app
    USING (corpus_version ~ '^v[01]-gap-[0-9a-f]{12}$')
    WITH CHECK (corpus_version ~ '^v[01]-gap-[0-9a-f]{12}$');
DROP POLICY IF EXISTS cdke_eval_v0_read ON corpus_records;
CREATE POLICY cdke_eval_v0_read ON corpus_records FOR SELECT TO cdke_eval_v0
    USING (corpus_version = 'v0');
DROP POLICY IF EXISTS cdke_eval_v1_read ON corpus_records;
CREATE POLICY cdke_eval_v1_read ON corpus_records FOR SELECT TO cdke_eval_v1
    USING (corpus_version = 'v1');

INSERT INTO schema_migrations (version) VALUES (3) ON CONFLICT (version) DO NOTHING;

COMMIT;
