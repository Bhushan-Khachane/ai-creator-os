# Architecture

## Executive Summary
AI Creator OS is an event-driven, multilingual, policy-aware multi-agent system for a creator business. It centralizes persona memory, content planning, publishing, DM assistance, sponsorship workflow, analytics, and compliance review.

## Core Design
- **Main Orchestrator Agent** coordinates all tasks and resolves conflicts.
- **Creator Brain** (PostgreSQL + Redis) stores persona, tone, audience, content history, CRM, and experiments.
- **Specialist agents** are stateless workers that read fresh memory and produce structured JSON outputs.
- **Compliance gate** reviews all content before publish or send.
- **Human-in-the-loop** is mandatory for sensitive, risky, or high-stakes actions.

## Agent List
| Agent | Role |
|---|---|
| Orchestrator | Routes tasks, enforces approvals, tracks OKRs |
| Brand Persona | Validates tone, voice, boundaries |
| Content Strategy | Weekly/monthly calendars, pillar mix |
| Script & Caption | Hooks, scripts, captions, CTAs, multilingual |
| Visual Creative | Thumbnail briefs, image generation prompts |
| Distribution | Schedules/publishes to Instagram, Reddit, community |
| Community Reply | Public comment responses |
| DM Concierge | Inbound fan messages, soft conversation paths |
| Reddit Agent | Subreddit-aware posting and replies |
| Revenue Funnel | Compliant audience journey toward premium offers |
| Sponsorship | Brand fit scoring, outreach, campaign tracking |
| Analytics | Performance ingestion, experiments, brain updates |
| Compliance & Risk | Policy, safety, legal review before action |
| CRM & Retention | Fan segmentation, churn detection, re-engagement |

## End-to-End Flow
```
Sunday → Content Strategy → Script → Brand Review → Compliance → Human Gate
       → Visual Creative → Distribution → Post Live
       → Community Reply + DM Concierge → Revenue Funnel
       → Analytics (48h) → Experiments → Brain Update
       → Next week's calendar
```

## Event Bus Design
- Events are JSON messages on a Redis list queue.
- Each agent subscribes to relevant event types.
- All events are written to `event_log` table for audit.
- Escalations push to Telegram operator bot.
- Failed events retry up to 3 times with exponential backoff.

## Human Approval Gates
| Trigger | Gate Level |
|---|---|
| Sensitive DM content | TIER 1 — notify, review within 4h |
| Pricing or offer changes | TIER 1 |
| Sponsor commitments | TIER 1 |
| Compliance flag | TIER 2 — pause automation, human decides |
| Harassment, threats, legal | TIER 3 — full stop, manual takeover |
