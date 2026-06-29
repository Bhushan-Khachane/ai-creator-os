"""Reddit posting agent stub for AI Creator OS."""
from dataclasses import dataclass


@dataclass
class RedditPost:
    subreddit: str
    title: str
    body: str
    flair: str | None = None


def check_subreddit_rules(subreddit: str) -> dict:
    """Stub: fetch and parse subreddit rules via PRAW."""
    return {"promo_allowed": False, "nsfw": False, "banned_terms": []}


def validate_post(post: RedditPost, rules: dict) -> tuple[bool, str]:
    if not rules.get("promo_allowed") and any(
        term in post.body.lower() for term in ["link in bio", "subscribe", "fanvue"]
    ):
        return False, "Promotional content not allowed in this subreddit."
    banned = set(rules.get("banned_terms", []))
    text = f"{post.title} {post.body}".lower()
    for term in banned:
        if term.lower() in text:
            return False, f"Banned term found: {term}"
    return True, "PASS"


def publish_post(post: RedditPost) -> dict:
    """Stub: submit post via PRAW after validation."""
    rules = check_subreddit_rules(post.subreddit)
    valid, reason = validate_post(post, rules)
    if not valid:
        return {"status": "BLOCKED", "reason": reason}
    # praw_reddit.subreddit(post.subreddit).submit(post.title, selftext=post.body)
    return {"status": "PUBLISHED", "subreddit": post.subreddit, "title": post.title}


if __name__ == "__main__":
    p = RedditPost(subreddit="selfpromotion", title="Hey r/selfpromotion!", body="Check my IG 😊")
    print(publish_post(p))
