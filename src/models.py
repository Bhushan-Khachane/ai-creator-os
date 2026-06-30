"""
models.py — Pydantic v2 input/output models for all 13 agents.
Phase 1: compliance_risk, brand_persona, script_caption, dm_concierge fully wired.
Phase 2 agents: stub models only, routes return HTTP 501.
"""
from __future__ import annotations

from enum import Enum
from typing import Any

from pydantic import BaseModel, Field


# ---------------------------------------------------------------------------
# Shared enums
# ---------------------------------------------------------------------------

class Platform(str, Enum):
    instagram = "instagram"
    reddit = "reddit"
    fanvue = "fanvue"
    youtube = "youtube"


class Language(str, Enum):
    en = "en"
    hi = "hi"
    mr = "mr"
    hinglish = "hinglish"
    auto = "auto"


class PostType(str, Enum):
    reel = "reel"
    carousel = "carousel"
    post = "post"
    story = "story"
    shorts = "shorts"
    reddit_post = "reddit_post"


class ConversationState(str, Enum):
    new_fan = "new_fan"
    engaged = "engaged"
    warm = "warm"
    pitched = "pitched"
    converted = "converted"
    retained = "retained"
    cold = "cold"


class EscalationTier(int, Enum):
    none = 0
    tier1 = 1   # human review within 4h
    tier2 = 2   # auto-pause, human must approve
    tier3 = 3   # emergency stop


class ComplianceDecision(str, Enum):
    PASS = "PASS"
    FLAG = "FLAG"
    BLOCK = "BLOCK"


class PersonaDecision(str, Enum):
    APPROVE = "APPROVE"
    REWRITE = "REWRITE"
    REJECT = "REJECT"


# ---------------------------------------------------------------------------
# Agent 1 — Compliance & Risk
# ---------------------------------------------------------------------------

class ComplianceRiskInput(BaseModel):
    content: str = Field(..., description="Text content to evaluate")
    platform: Platform = Platform.instagram
    content_type: str = Field(default="caption", description="caption|script|dm|comment|post")
    context: str | None = Field(default=None, description="Optional surrounding context")


class ComplianceRiskOutput(BaseModel):
    decision: ComplianceDecision
    risk_score: float = Field(..., ge=0.0, le=1.0)
    reasons: list[str]
    escalation_tier: EscalationTier
    safe_rewrite: str | None = None
    agent: str = "compliance_risk"


# ---------------------------------------------------------------------------
# Agent 2 — Brand Persona
# ---------------------------------------------------------------------------

class BrandPersonaInput(BaseModel):
    content: str = Field(..., description="Draft content to evaluate against persona")
    content_type: str = Field(default="caption", description="caption|script|dm|reply")
    platform: Platform = Platform.instagram


class BrandPersonaOutput(BaseModel):
    decision: PersonaDecision
    persona_score: float = Field(..., ge=0.0, le=1.0,
                                  description="0=completely off-brand, 1=perfect")
    issues: list[str]
    rewrite: str | None = None
    approved_content: str
    agent: str = "brand_persona"


# ---------------------------------------------------------------------------
# Agent 3 — Script & Caption
# ---------------------------------------------------------------------------

class ScriptCaptionInput(BaseModel):
    topic: str = Field(..., description="Content topic or angle")
    platform: Platform = Platform.instagram
    post_type: PostType = PostType.post
    pillar: str = Field(default="lifestyle",
                        description="confidence|lifestyle|BTS|premium_tease|daily_life")
    language: Language = Language.en
    cta_goal: str = Field(default="link_in_bio",
                          description="link_in_bio|dm_me|fanvue_join|save_post")
    experiment_id: str | None = None


class ScriptCaptionOutput(BaseModel):
    hook: str
    caption: str
    script: str | None = None          # for reels/shorts
    cta: str
    hashtags: list[str]
    suggested_post_time: str
    post_id: str                        # saved to content_posts table
    language: Language
    agent: str = "script_caption"


# ---------------------------------------------------------------------------
# Agent 4 — DM Concierge
# ---------------------------------------------------------------------------

class DMConciergeInput(BaseModel):
    platform: Platform = Platform.instagram
    platform_user_id: str = Field(..., description="Fan's platform user ID")
    inbound_message: str = Field(..., description="The fan's message text")
    username: str = Field(default="", description="Fan's username if known")
    language_hint: Language = Language.auto


class DMConciergeOutput(BaseModel):
    reply: str
    conversation_state: ConversationState
    escalation_tier: EscalationTier
    escalation_reason: str | None = None
    fanvue_cta_used: bool
    language_detected: Language
    fan_id: str
    agent: str = "dm_concierge"


# ---------------------------------------------------------------------------
# Phase 2 stub models (routes return 501)
# ---------------------------------------------------------------------------

class StubInput(BaseModel):
    data: dict[str, Any] = Field(default_factory=dict)


class StubOutput(BaseModel):
    status: str = "not_implemented"
    agent: str = ""
    message: str = "This agent is scheduled for Phase 2."
