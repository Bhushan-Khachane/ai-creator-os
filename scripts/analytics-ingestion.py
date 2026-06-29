"""Analytics ingestion and reporting stub for AI Creator OS."""
from dataclasses import dataclass


@dataclass
class PostMetrics:
    post_id: str
    platform: str
    views: int
    likes: int
    comments: int
    shares: int
    saves: int
    link_clicks: int
    conversions: int


def compute_engagement_rate(m: PostMetrics) -> float:
    if m.views <= 0:
        return 0.0
    return round(((m.likes + m.comments + m.shares) / m.views) * 100, 2)


def compute_conversion_rate(m: PostMetrics) -> float:
    if m.link_clicks <= 0:
        return 0.0
    return round((m.conversions / m.link_clicks) * 100, 2)


def generate_report(metrics: list[PostMetrics]) -> dict:
    reports = []
    for m in metrics:
        reports.append({
            "post_id": m.post_id,
            "platform": m.platform,
            "engagement_rate": compute_engagement_rate(m),
            "conversion_rate": compute_conversion_rate(m),
        })
    sorted_by_eng = sorted(reports, key=lambda x: x["engagement_rate"], reverse=True)
    return {
        "top_3": sorted_by_eng[:3],
        "bottom_3": sorted_by_eng[-3:],
        "avg_engagement": round(sum(r["engagement_rate"] for r in reports) / len(reports), 2) if reports else 0
    }


if __name__ == "__main__":
    sample = [
        PostMetrics("p1", "instagram", 5000, 300, 42, 12, 88, 210, 7),
        PostMetrics("p2", "instagram", 8000, 600, 91, 30, 210, 390, 18),
        PostMetrics("p3", "reddit", 2000, 80, 22, 5, 0, 60, 2),
    ]
    import json
    print(json.dumps(generate_report(sample), indent=2))
