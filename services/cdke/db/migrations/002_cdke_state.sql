BEGIN;

CREATE TABLE IF NOT EXISTS knowledge_gaps (
    id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    question_hash char(64) NOT NULL,
    corpus_version text NOT NULL,
    status text NOT NULL CHECK (status IN ('open', 'resolved', 'abstained')),
    source_id text,
    evidence_hash char(64),
    created_at timestamptz NOT NULL DEFAULT now(),
    resolved_at timestamptz
);

CREATE UNIQUE INDEX IF NOT EXISTS knowledge_gaps_open_question_idx
    ON knowledge_gaps (question_hash, corpus_version)
    WHERE status = 'open';

CREATE TABLE IF NOT EXISTS request_events (
    id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    request_id text NOT NULL UNIQUE,
    question_hash char(64) NOT NULL,
    corpus_version text NOT NULL,
    inference_profile text,
    outcome text NOT NULL,
    error_type text,
    created_at timestamptz NOT NULL DEFAULT now()
);

CREATE TABLE IF NOT EXISTS evaluation_runs (
    id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    run_id text NOT NULL UNIQUE,
    corpus_version text NOT NULL,
    model_id text NOT NULL,
    model_digest text,
    prompt_sha256 char(64) NOT NULL,
    parameters jsonb NOT NULL DEFAULT '{}'::jsonb,
    metadata jsonb NOT NULL DEFAULT '{}'::jsonb,
    started_at timestamptz NOT NULL DEFAULT now()
);

INSERT INTO schema_migrations (version)
VALUES (2)
ON CONFLICT (version) DO NOTHING;

COMMIT;
