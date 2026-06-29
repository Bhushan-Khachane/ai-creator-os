# Persona Brain

The Creator Brain is a persistent memory layer stored in PostgreSQL and cached in Redis. All agents read from it fresh on each task. It is never baked into a model's context window permanently.

## Required Fields

| Field | Type | Description |
|---|---|---|
| stage_name | string | Public creator name |
| brand_summary | string | One-paragraph brand identity |
| tone_keywords | array | e.g. warm, playful, confident |
| emotional_style | string | How the brand feels in conversation |
| niche_definition | array | Content categories |
| content_pillars | array | Recurring themes |
| banned_topics | array | Never discuss or create |
| boundaries | array | Behavioral guardrails |
| language_preferences | object | Primary + supported languages |
| monetization_ladder | array | Ordered compliant revenue tiers |
| sponsorship_preferences | array | Brand categories that fit |
| compliance_rules | array | Platform and legal rules |

## Example Persona Object
```json
{
  "stage_name": "Des",
  "brand_summary": "Confident, warm, lifestyle-first creator brand with playful but respectful audience engagement.",
  "tone_keywords": ["warm", "playful", "confident", "emotionally intelligent"],
  "emotional_style": "friendly, light, culturally aware, never pushy",
  "niche_definition": ["lifestyle", "confidence", "behind the scenes", "creator journey"],
  "content_pillars": ["daily moments", "creator journey", "confidence", "community"],
  "banned_topics": ["minors", "doxxing", "illegal requests", "harassment"],
  "boundaries": ["no coercive language", "no deceptive claims", "escalate sensitive issues"],
  "language_preferences": {"primary": "English", "supported": ["Hinglish", "Marathi"]},
  "monetization_ladder": ["free social follow", "newsletter/community", "subscription platform", "sponsor campaigns"],
  "sponsorship_preferences": ["beauty", "fashion", "creator tools", "wellness"],
  "compliance_rules": ["age-gate where needed", "escalate sensitive interactions to human", "audit log required"]
}
```

## Redis Hot Keys
```
creator:persona:current          JSON persona snapshot
creator:calendar:week:{iso}      Weekly content calendar
fan:{platform}:{user_id}:ctx     Last 10 DM turns
escalation:queue                 Pending human approvals
analytics:daily:{date}           Real-time KPI snapshot
rate_limit:{platform}:{action}   Remaining API quota
```
