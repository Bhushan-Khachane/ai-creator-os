"""Operator dashboard stub — Telegram approval bot for AI Creator OS."""

APPROVAL_COMMANDS = ["/approve", "/reject", "/escalate", "/pause", "/resume"]


def handle_approval(command: str, task_id: str) -> dict:
    if command not in APPROVAL_COMMANDS:
        return {"status": "error", "message": f"Unknown command: {command}"}
    return {
        "task_id": task_id,
        "action": command.lstrip("/"),
        "status": "queued"
    }


def format_escalation_alert(context: dict) -> str:
    return (
        f"🚨 ESCALATION REQUIRED\n"
        f"Agent: {context.get('agent', 'unknown')}\n"
        f"Risk: {context.get('risk_level', 'unknown')}\n"
        f"Reason: {context.get('reason', 'n/a')}\n"
        f"Task ID: {context.get('task_id', 'n/a')}\n"
        f"Reply /approve {context.get('task_id')} or /reject {context.get('task_id')}"
    )


if __name__ == "__main__":
    alert = format_escalation_alert({
        "agent": "dm-concierge",
        "risk_level": "high",
        "reason": "User requested personal location info",
        "task_id": "abc-123"
    })
    print(alert)
