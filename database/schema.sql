-- AI Creator OS — PostgreSQL Schema

CREATE EXTENSION IF NOT EXISTS "pgcrypto";

-- PERSONA BRAIN
CREATE TABLE creator_persona (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  stage_name TEXT NOT NULL,
  brand_summary TEXT NOT NULL,
  tone_keywords TEXT[],
  emotional_style TEXT,
  niche_definition TEXT[],
  content_pillars TEXT[],
  banned_topics TEXT[],
  boundaries TEXT[],
  language_preferences JSONB,
  monetization_ladder JSONB,
  sponsorship_preferences JSONB,
  compliance_rules JSONB,
  updated_at TIMESTAMPTZ DEFAULT now()
);

-- AUDIENCE SEGMENTS
CREATE TABLE audience_segments (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  segment_name TEXT NOT NULL,
  platform TEXT,
  behavior_signals TEXT[],
  communication_style TEXT,
  value_score NUMERIC,
  updated_at TIMESTAMPTZ DEFAULT now()
);

-- CONTENT POSTS
CREATE TABLE content_posts (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  platform TEXT NOT NULL,
  post_type TEXT NOT NULL,
  pillar TEXT,
  hook TEXT,
  caption TEXT,
  cta TEXT,
  hashtags TEXT[],
  language TEXT DEFAULT 'en',
  posted_at TIMESTAMPTZ,
  views INT DEFAULT 0,
  likes INT DEFAULT 0,
  comments INT DEFAULT 0,
  shares INT DEFAULT 0,
  saves INT DEFAULT 0,
  link_clicks INT DEFAULT 0,
  conversions INT DEFAULT 0,
  watch_time_pct NUMERIC,
  sentiment_score NUMERIC,
  fatigue_flag BOOLEAN DEFAULT FALSE,
  experiment_id UUID
);

-- FAN CRM
CREATE TABLE fans (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  platform TEXT NOT NULL,
  platform_user_id TEXT NOT NULL,
  username TEXT,
  segment TEXT DEFAULT 'lurker',
  language_preference TEXT DEFAULT 'en',
  last_interaction TIMESTAMPTZ,
  interaction_count INT DEFAULT 0,
  dm_count INT DEFAULT 0,
  has_converted BOOLEAN DEFAULT FALSE,
  risk_flag TEXT DEFAULT 'none',
  notes TEXT,
  created_at TIMESTAMPTZ DEFAULT now(),
  UNIQUE(platform, platform_user_id)
);

-- DM CONVERSATIONS
CREATE TABLE dm_conversations (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  fan_id UUID REFERENCES fans(id),
  platform TEXT NOT NULL,
  direction TEXT NOT NULL, -- 'inbound' | 'outbound'
  message_text TEXT,
  conversation_state TEXT,
  auto_generated BOOLEAN DEFAULT TRUE,
  human_reviewed BOOLEAN DEFAULT FALSE,
  escalated BOOLEAN DEFAULT FALSE,
  created_at TIMESTAMPTZ DEFAULT now()
);

-- SPONSORSHIPS
CREATE TABLE sponsorships (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  brand_name TEXT NOT NULL,
  contact_email TEXT,
  status TEXT NOT NULL DEFAULT 'inbound',
  brand_fit_score NUMERIC,
  niche_alignment TEXT[],
  proposed_rate NUMERIC,
  agreed_rate NUMERIC,
  deliverables JSONB,
  deadline TIMESTAMPTZ,
  performance_report JSONB,
  renewal_score NUMERIC,
  created_at TIMESTAMPTZ DEFAULT now()
);

-- EXPERIMENTS
CREATE TABLE experiments (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  hypothesis TEXT NOT NULL,
  variant_a JSONB,
  variant_b JSONB,
  metric TEXT,
  started_at TIMESTAMPTZ,
  ended_at TIMESTAMPTZ,
  winner TEXT,
  learning TEXT,
  applied_to_brain BOOLEAN DEFAULT FALSE
);

-- AUDIT EVENT LOG
CREATE TABLE event_log (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  event_type TEXT NOT NULL,
  agent_name TEXT,
  entity_type TEXT,
  entity_id TEXT,
  status TEXT NOT NULL,
  escalation_tier INT DEFAULT 0,
  payload JSONB,
  created_at TIMESTAMPTZ DEFAULT now()
);

-- INDEXES
CREATE INDEX idx_fans_platform ON fans(platform);
CREATE INDEX idx_fans_segment ON fans(segment);
CREATE INDEX idx_content_posts_platform ON content_posts(platform);
CREATE INDEX idx_content_posts_pillar ON content_posts(pillar);
CREATE INDEX idx_event_log_type ON event_log(event_type);
CREATE INDEX idx_event_log_created ON event_log(created_at DESC);
CREATE INDEX idx_dm_conversations_fan ON dm_conversations(fan_id);
