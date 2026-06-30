"""
brain.py — PostgreSQL + Redis read/write helpers for the Creator Brain.
All table/column names match database/schema.sql exactly.
"""
from __future__ import annotations

import json
import os
import uuid
from contextlib import contextmanager
from datetime import datetime, timezone
from typing import Any

import psycopg2
import psycopg2.extras
import redis

# ---------------------------------------------------------------------------
# Connection singletons
# ---------------------------------------------------------------------------

_pg_conn: psycopg2.extensions.connection | None = None
_redis_client: redis.Redis | None = None

PG_PERSONA_CACHE_TTL = 300  # 5 minutes


def get_pg() -> psycopg2.extensions.connection:
    global _pg_conn
    if _pg_conn is None or _pg_conn.closed:
        _pg_conn = psycopg2.connect(
            host=os.getenv("POSTGRES_HOST", "localhost"),
            port=int(os.getenv("POSTGRES_PORT", "5432")),
            dbname=os.getenv("POSTGRES_DB", "creator_os"),
            user=os.getenv("POSTGRES_USER", "creator"),
            password=os.getenv("POSTGRES_PASSWORD", "creator_pass"),
            cursor_factory=psycopg2.extras.RealDictCursor,
        )
        _pg_conn.autocommit = False
    return _pg_conn


def get_redis() -> redis.Redis:
    global _redis_client
    if _redis_client is None:
        _redis_client = redis.Redis(
            host=os.getenv("REDIS_HOST", "localhost"),
            port=int(os.getenv("REDIS_PORT", "6379")),
            password=os.getenv("REDIS_PASSWORD", None),
            decode_responses=True,
        )
    return _redis_client


@contextmanager
def pg_cursor():
    conn = get_pg()
    cur = conn.cursor()
    try:
        yield cur
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        cur.close()


# ---------------------------------------------------------------------------
# Persona Brain helpers
# ---------------------------------------------------------------------------

def load_persona(creator_name: str | None = None) -> dict[str, Any]:
    """Load creator persona, using Redis cache to avoid repeated DB hits."""
    r = get_redis()
    cache_key = "creator:persona:current"
    cached = r.get(cache_key)
    if cached:
        return json.loads(cached)

    with pg_cursor() as cur:
        if creator_name:
            cur.execute(
                "SELECT * FROM creator_persona WHERE creator_name = %s LIMIT 1",
                (creator_name,),
            )
        else:
            cur.execute("SELECT * FROM creator_persona ORDER BY updated_at DESC LIMIT 1")
        row = cur.fetchone()

    if not row:
        return {}

    persona = dict(row)
    # Serialize datetime for JSON
    for k, v in persona.items():
        if isinstance(v, datetime):
            persona[k] = v.isoformat()

    r.setex(cache_key, PG_PERSONA_CACHE_TTL, json.dumps(persona))
    return persona


def invalidate_persona_cache() -> None:
    get_redis().delete("creator:persona:current")


# ---------------------------------------------------------------------------
# Fan CRM helpers
# ---------------------------------------------------------------------------

def get_or_create_fan(
    platform: str, platform_user_id: str, username: str = ""
) -> dict[str, Any]:
    with pg_cursor() as cur:
        cur.execute(
            "SELECT * FROM fans WHERE platform = %s AND platform_user_id = %s",
            (platform, platform_user_id),
        )
        row = cur.fetchone()
        if row:
            return dict(row)
        fan_id = str(uuid.uuid4())
        cur.execute(
            """
            INSERT INTO fans (id, platform, platform_user_id, username, segment,
                              language_preference, dm_count, has_converted,
                              fanvue_subscriber, risk_flag, created_at)
            VALUES (%s, %s, %s, %s, 'new_fan', 'en', 0, FALSE, FALSE, 'none', NOW())
            RETURNING *
            """,
            (fan_id, platform, platform_user_id, username),
        )
        return dict(cur.fetchone())


def update_fan(fan_id: str, updates: dict[str, Any]) -> None:
    if not updates:
        return
    allowed = {
        "segment", "language_preference", "last_interaction",
        "dm_count", "has_converted", "fanvue_subscriber",
        "notes", "risk_flag", "username",
    }
    filtered = {k: v for k, v in updates.items() if k in allowed}
    if not filtered:
        return
    cols = ", ".join(f"{k} = %s" for k in filtered)
    vals = list(filtered.values()) + [fan_id]
    with pg_cursor() as cur:
        cur.execute(f"UPDATE fans SET {cols} WHERE id = %s", vals)


# ---------------------------------------------------------------------------
# DM conversation history (Redis)
# ---------------------------------------------------------------------------

DM_HISTORY_TTL = 86400 * 7  # 7 days
DM_HISTORY_MAX = 20  # keep last 20 turns


def get_dm_history(platform: str, platform_user_id: str) -> list[dict]:
    r = get_redis()
    key = f"fan:{platform}:{platform_user_id}:ctx"
    raw = r.lrange(key, 0, DM_HISTORY_MAX - 1)
    return [json.loads(x) for x in raw]


def append_dm_history(
    platform: str, platform_user_id: str, role: str, content: str
) -> None:
    r = get_redis()
    key = f"fan:{platform}:{platform_user_id}:ctx"
    entry = json.dumps({"role": role, "content": content,
                        "ts": datetime.now(timezone.utc).isoformat()})
    pipe = r.pipeline()
    pipe.lpush(key, entry)
    pipe.ltrim(key, 0, DM_HISTORY_MAX - 1)
    pipe.expire(key, DM_HISTORY_TTL)
    pipe.execute()


# ---------------------------------------------------------------------------
# Content posts
# ---------------------------------------------------------------------------

def save_content_post(data: dict[str, Any]) -> str:
    post_id = str(uuid.uuid4())
    with pg_cursor() as cur:
        cur.execute(
            """
            INSERT INTO content_posts
                (id, platform, post_type, caption, hook, cta, hashtags,
                 language, pillar, experiment_id, fatigue_flag)
            VALUES
                (%(id)s, %(platform)s, %(post_type)s, %(caption)s, %(hook)s,
                 %(cta)s, %(hashtags)s, %(language)s, %(pillar)s,
                 %(experiment_id)s, FALSE)
            """,
            {
                "id": post_id,
                "platform": data.get("platform", "instagram"),
                "post_type": data.get("post_type", "post"),
                "caption": data.get("caption", ""),
                "hook": data.get("hook", ""),
                "cta": data.get("cta", ""),
                "hashtags": data.get("hashtags", []),
                "language": data.get("language", "en"),
                "pillar": data.get("pillar", ""),
                "experiment_id": data.get("experiment_id"),
            },
        )
    return post_id


# ---------------------------------------------------------------------------
# Escalation queue
# ---------------------------------------------------------------------------

def push_escalation(payload: dict[str, Any]) -> None:
    r = get_redis()
    payload["queued_at"] = datetime.now(timezone.utc).isoformat()
    r.lpush("escalation:queue", json.dumps(payload))


# ---------------------------------------------------------------------------
# Event log
# ---------------------------------------------------------------------------

def log_event(
    agent_name: str,
    event_type: str,
    payload: dict[str, Any],
    risk_tier: int = 0,
) -> None:
    """Write to event_log table for full audit trail."""
    with pg_cursor() as cur:
        cur.execute(
            """
            INSERT INTO event_log
                (id, agent_name, event_type, payload, risk_tier, created_at)
            VALUES (%s, %s, %s, %s, %s, NOW())
            """,
            (
                str(uuid.uuid4()),
                agent_name,
                event_type,
                json.dumps(payload),
                risk_tier,
            ),
        )
