"""Progress metrics computed from event logs."""
import datetime
from db import get_events, get_topic_events


def get_topic_progress(user_id: str, topic_idx: int) -> dict:
    """Return a progress summary dict for a single topic.

    Keys: mastery, completed, lesson_opens, video_watches, notes_opens,
          quiz_attempts, last_quiz_score, flash_sessions.
    """
    events = get_topic_events(user_id, topic_idx)

    lesson_opens = sum(1 for e in events if e["event_type"] == "lesson_open")
    video_watches = sum(1 for e in events if e["event_type"] == "video_watch")
    notes_opens = sum(1 for e in events if e["event_type"] == "notes_open")

    quiz_scores = [
        float(e["value"])
        for e in events
        if e["event_type"] == "quiz_attempt" and e["value"]
    ]
    flash_ratings = [
        int(e["value"])
        for e in events
        if e["event_type"] == "flash_rate" and e["value"]
    ]
    completed = any(e["event_type"] == "topic_complete" for e in events)

    # Mastery: latest quiz score contributes 80 %, avg flashcard rating 20 %
    quiz_mastery = quiz_scores[-1] if quiz_scores else 0.0
    flash_mastery = (
        (sum(flash_ratings) / len(flash_ratings) / 5 * 100) if flash_ratings else 0.0
    )

    if quiz_scores or flash_ratings:
        mastery = quiz_mastery * 0.8 + flash_mastery * 0.2
    else:
        mastery = 0.0

    return {
        "mastery": round(mastery),
        "completed": completed,
        "lesson_opens": lesson_opens,
        "video_watches": video_watches,
        "notes_opens": notes_opens,
        "quiz_attempts": len(quiz_scores),
        "last_quiz_score": quiz_scores[-1] if quiz_scores else None,
        "flash_sessions": len(flash_ratings),
    }


def get_overall_progress(user_id: str, num_topics: int) -> dict:
    """Return aggregate progress stats across all topics.

    Keys: topics_done, num_topics, avg_mastery, total_events,
          activity_week (list of (day_abbr, count)), topic_masteries.
    """
    all_events = get_events(user_id)

    topics_done = len(
        set(
            e["topic_idx"]
            for e in all_events
            if e["event_type"] == "topic_complete"
        )
    )
    total_time_events = len(all_events)

    # Build daily activity for the last 7 days
    now = datetime.datetime.utcnow().timestamp()
    week_ago = now - 7 * 86400
    daily: dict[str, int] = {}
    for e in all_events:
        if e["created_at"] >= week_ago:
            day = datetime.datetime.utcfromtimestamp(e["created_at"]).strftime("%a")
            daily[day] = daily.get(day, 0) + 1

    days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    activity = [(d, daily.get(d, 0)) for d in days]

    masteries = [get_topic_progress(user_id, i)["mastery"] for i in range(num_topics)]
    avg_mastery = sum(masteries) / len(masteries) if masteries else 0.0

    return {
        "topics_done": topics_done,
        "num_topics": num_topics,
        "avg_mastery": round(avg_mastery),
        "total_events": total_time_events,
        "activity_week": activity,
        "topic_masteries": masteries,
    }


def get_study_streak(user_id: str) -> int:
    """Compute consecutive active UTC days ending today (or yesterday) from real events."""
    events = get_events(user_id)
    if not events:
        return 0
    active_days = {
        datetime.datetime.utcfromtimestamp(e["created_at"]).date()
        for e in events
        if e.get("created_at")
    }
    if not active_days:
        return 0
    today = datetime.datetime.utcnow().date()
    cursor = today if today in active_days else (today - datetime.timedelta(days=1))
    streak = 0
    while cursor in active_days:
        streak += 1
        cursor = cursor - datetime.timedelta(days=1)
    return streak
