BEGIN;

CREATE EXTENSION IF NOT EXISTS vector;

CREATE TABLE IF NOT EXISTS schema_migrations (
    version integer PRIMARY KEY,
    applied_at timestamptz NOT NULL DEFAULT now()
);

CREATE TABLE IF NOT EXISTS corpus_records (
    id text PRIMARY KEY,
    corpus_version text NOT NULL,
    source_id text NOT NULL,
    source_url text NOT NULL,
    source_hash text NOT NULL,
    content_hash text NOT NULL,
    content text NOT NULL,
    metadata jsonb NOT NULL DEFAULT '{}'::jsonb,
    embedding vector(384),
    lexical tsvector GENERATED ALWAYS AS (to_tsvector('spanish', content)) STORED,
    created_at timestamptz NOT NULL DEFAULT now()
);

CREATE INDEX IF NOT EXISTS corpus_records_version_idx
    ON corpus_records (corpus_version);
CREATE INDEX IF NOT EXISTS corpus_records_lexical_idx
    ON corpus_records USING GIN (lexical);

INSERT INTO schema_migrations (version)
VALUES (1)
ON CONFLICT (version) DO NOTHING;

COMMIT;
