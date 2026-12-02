"""DEI-65 AC-03 migration replay and snapshot projection on disposable PostgreSQL."""

from __future__ import annotations

import hashlib
import json
import subprocess
import time
from pathlib import Path
from uuid import uuid4

import pytest


POSTGRES_IMAGE = "pgvector/pgvector@sha256:484e838076e04939d27d3e176e91c86eea96236126023be8d3059761122e579f"
MIGRATIONS = Path(__file__).resolve().parents[1] / "db" / "migrations"


def docker(*args: str, sql: str | None = None, check: bool = True) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ("docker", *args), input=sql, text=True, capture_output=True, check=check, timeout=50
    )


@pytest.fixture
def fixture_db():
    container = f"cdke-dei65-test-{uuid4().hex[:12]}"
    docker(
        "run", "--detach", "--pull=never", "--network", "none", "--name", container,
        "--tmpfs", "/var/lib/postgresql/data",
        "--env", "POSTGRES_HOST_AUTH_METHOD=trust",
        "--env", "POSTGRES_DB=cdke_fixture",
        POSTGRES_IMAGE,
    )
    try:
        for _ in range(40):
            ready = docker("exec", container, "pg_isready", "-q", "-h", "127.0.0.1", check=False)
            if ready.returncode == 0:
                break
            time.sleep(0.5)
        else:
            pytest.fail("Isolated PostgreSQL did not become ready")

        def query(sql: str) -> str:
            result = docker(
                "exec", "-i", container, "psql", "-X", "-qAt", "-v", "ON_ERROR_STOP=1",
                "-U", "postgres", "-d", "cdke_fixture", sql=sql,
            )
            return result.stdout.strip()

        yield query
    finally:
        docker("rm", "-f", container)


def snapshot_projection(version: str) -> tuple[str, str]:
    content = "registro de prueba"
    content_digest = hashlib.sha256(content.encode()).hexdigest()
    manifest = {"corpus_version": version, "source_id": "fixture-source", "content_digest": content_digest}
    manifest_digest = hashlib.sha256(json.dumps(manifest, sort_keys=True).encode()).hexdigest()
    record_id = hashlib.sha256(f"{version}\nfixture-source\ntext\n{content_digest}".encode()).hexdigest()
    statement = f"""
        INSERT INTO corpus_records (
            id, corpus_version, source_id, source_url, source_hash, content_hash,
            content, metadata, embedding
        ) VALUES (
            '{record_id}', '{version}', 'fixture-source', 'https://example.invalid/fixture',
            '{content_digest}', '{content_digest}', '{content}',
            jsonb_build_object('manifest_sha256', '{manifest_digest}'),
            array_fill(0.25::real, ARRAY[384])::vector
        ) ON CONFLICT (id) DO NOTHING;
    """
    return record_id, statement


def test_ac03_replay_and_rebuild_one_version_from_its_snapshot(fixture_db):
    query = fixture_db
    for migration in sorted(MIGRATIONS.glob("*.sql")):
        query(migration.read_text(encoding="utf-8"))
    assert query("SELECT COALESCE(to_regclass('public.schema_migrations')::text, 'missing')") == "schema_migrations"
    assert query("SELECT extversion FROM pg_extension WHERE extname = 'vector'") == "0.8.7"
    assert query("SELECT array_agg(version ORDER BY version)::text FROM schema_migrations") == "{1,2,3}"
    for table in ("corpus_records", "knowledge_gaps", "request_events", "evaluation_runs"):
        assert query(f"SELECT to_regclass('public.{table}')") == table

    initial, v0 = snapshot_projection("v0")
    enriched, v1 = snapshot_projection("v1")
    query(v0)
    query(v1)
    readback = """
        SELECT id || ':' || corpus_version || ':' || vector_dims(embedding) ||
               ':' || (metadata->>'manifest_sha256') || ':' || lexical::text
        FROM corpus_records ORDER BY corpus_version;
    """
    expected = query(readback)
    assert len(expected.splitlines()) == 2
    assert expected.splitlines()[0].startswith(f"{initial}:v0:384:")
    assert expected.splitlines()[1].startswith(f"{enriched}:v1:384:")
    assert query("SELECT count(*) FROM corpus_records WHERE lexical @@ plainto_tsquery('spanish', 'registro')") == "2"
    history = query("SELECT md5(jsonb_agg(to_jsonb(m) ORDER BY version)::text) FROM schema_migrations m")

    for migration in sorted(MIGRATIONS.glob("*.sql")):
        query(migration.read_text(encoding="utf-8"))
    query(v0)
    query(v1)
    assert query(readback) == expected
    assert query("SELECT md5(jsonb_agg(to_jsonb(m) ORDER BY version)::text) FROM schema_migrations m") == history

    query("DELETE FROM corpus_records WHERE corpus_version = 'v1'")
    assert query(readback) == expected.splitlines()[0]
    query(v1)
    assert query(readback) == expected



def test_runtime_and_evaluation_privileges(fixture_db):
    query = fixture_db
    for migration in sorted(MIGRATIONS.glob("*.sql")):
        query(migration.read_text(encoding="utf-8"))
    for version in ("v0", "v1", "v0-gap-0123456789ab"):
        query(snapshot_projection(version)[1])
    for version in ("v0", "v1"):
        role = "cdke_eval_" + version
        assert query(f"SET ROLE {role}; SELECT corpus_version FROM corpus_records") == version
        assert query(f"SET ROLE {role}; SELECT count(*) FROM knowledge_gaps") == "0"
        with pytest.raises(subprocess.CalledProcessError, match="returned non-zero"):
            query(f"SET ROLE {role}; UPDATE corpus_records SET embedding = NULL")
        with pytest.raises(subprocess.CalledProcessError, match="returned non-zero"):
            query(f"SET ROLE {role}; SELECT question_hash FROM knowledge_gaps")
    assert query("SET ROLE cdke_app; SELECT count(*) FROM corpus_records") == "3"
    assert query(
        "SET ROLE cdke_app; UPDATE corpus_records SET embedding = NULL "
        "WHERE corpus_version = 'v0-gap-0123456789ab' RETURNING corpus_version"
    ) == "v0-gap-0123456789ab"
    assert not query(
        "SET ROLE cdke_app; UPDATE corpus_records SET embedding = NULL "
        "WHERE corpus_version = 'v0' RETURNING corpus_version"
    )
    with pytest.raises(subprocess.CalledProcessError, match="returned non-zero"):
        query("SET ROLE cdke_app; DROP TABLE corpus_records")
