# AI Creator OS

Production-ready, policy-aware multi-agent operating system for a consent-based digital creator brand.

## Scope
This repository is designed for compliant creator operations:
- Persona and brand consistency
- Multilingual content planning (English, Hinglish, Marathi)
- Cross-platform publishing workflows
- Community and DM assistance with human escalation
- Sponsorship workflow
- Analytics and experimentation
- Auditability and safety review

## Principles
- No deceptive impersonation
- No coercive monetization
- Human review for sensitive or risky interactions
- Policy-aware automation only

## Structure
```
ai-creator-os/
├── docs/              Architecture, persona brain, compliance, SOPs
├── agents/            System prompts and contracts for each agent
├── database/          PostgreSQL schema and seed data
├── workflows/         n8n workflow starters
├── scripts/           Platform and analytics Python stubs
└── dashboard/         Operator dashboard stub
```

## Recommended Stack
- **Orchestration**: Python + n8n
- **LLM**: Claude Sonnet (complex) + GPT-4o-mini (DMs/replies)
- **Memory**: PostgreSQL (Supabase) + Redis
- **Platform APIs**: Meta Graph API, Reddit PRAW
- **Human loop**: Telegram Bot approval queue
- **Scheduling**: GitHub Actions or n8n cron

## Quickstart
```bash
git clone https://github.com/Bhushan-Khachane/ai-creator-os
cd ai-creator-os
pip install -r requirements.txt
```

## 90-Day Roadmap
| Phase | Days | Focus |
|---|---|---|
| Foundation | 0–30 | Persona brain, content pipeline, first posts |
| Automation | 30–60 | DM assist, Reddit agent, analytics loop |
| Optimization | 60–90 | Experimentation, sponsorship, retention |
