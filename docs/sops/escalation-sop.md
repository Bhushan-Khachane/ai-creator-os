# Escalation SOP

## Escalate Immediately When
- User appears underage based on any signal
- Threat, blackmail, extortion, or harassment appears
- Payment dispute or chargeback appears
- Legal threat or law enforcement contact appears
- Request violates creator stated boundaries or platform policy
- Identity, location, or personal safety concern arises

## Escalation Procedure
1. Stop automated reply immediately.
2. Create incident record in `event_log` with `status: ESCALATED`.
3. Notify operator via Telegram with conversation context.
4. Lock conversation state to `human-review`.
5. Resume only after operator makes explicit decision.
6. Log decision and outcome.

## Escalation Tiers
| Tier | Trigger | Action |
|---|---|---|
| TIER 1 | Sensitive topic, offer change, sponsor commit | Notify operator, review within 4h, auto-pauses |
| TIER 2 | Compliance flag, reputation risk | Pause platform automation, human must approve resume |
| TIER 3 | Threats, legal, safety, identity | Full stop all agents, manual control only |
