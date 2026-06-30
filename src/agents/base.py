"""
base.py — Shared utilities for all agents:
  - Claude API wrapper
  - Persona context builder
  - Event logger
"""
from __future__ import annotations

import json
import os
from typing import Any

import anthropic

from src import brain

_client: anthropic.Anthropic | None = None


def get_claude() -> anthropic.Anthropic:
    global _client
    if _client is None:
        _client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])
    return _client


def build_persona_context(persona: dict[str, Any]) -> str:
    """Serialize Creator Brain persona into a terse system-prompt block."""
    if not persona:
        return "No persona loaded. Use default professional creator tone."
    return f"""=== CREATOR BRAIN ===
Name: {persona.get('creator_name', 'Des')}
Niche: {', '.join(persona.get('niche', []))}
Tone: {', '.join(persona.get('tone_keywords', []))}
Content pillars: {', '.join(persona.get('content_pillars', []))}
Emotional style: {persona.get('emotional_style', '')}
Banned topics: {', '.join(persona.get('banned_topics', []))}
Languages: {json.dumps(persona.get('language_preferences', {}))}
Monetisation ladder: {json.dumps(persona.get('monetization_ladder', {}))}
====================="""


def call_claude(
    system: str,
    user: str,
    model: str = "claude-sonnet-4-5",
    max_tokens: int = 1024,
    temperature: float = 0.7,
    messages: list[dict] | None = None,
) -> str:
    """Call Claude and return the raw text response."""
    client = get_claude()
    msgs = messages or [{"role": "user", "content": user}]
    response = client.messages.create(
        model=model,
        max_tokens=max_tokens,
        system=system,
        messages=msgs,
        temperature=temperature,
    )
    return response.content[0].text


def parse_json_response(raw: str) -> dict[str, Any]:
    """Extract JSON from Claude response, stripping markdown fences if present."""
    text = raw.strip()
    if text.startswith("```"):
        lines = text.split("\n")
        text = "\n".join(lines[1:-1] if lines[-1] == "```" else lines[1:])
    return json.loads(text)


def log_agent_event(
    agent_name: str,
    event_type: str,
    payload: dict[str, Any],
    risk_tier: int = 0,
) -> None:
    try:
        brain.log_event(agent_name, event_type, payload, risk_tier)
    except Exception:
        pass  # never let logging crash an agent
