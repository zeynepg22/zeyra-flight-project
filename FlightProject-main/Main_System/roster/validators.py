"""
EASA FTL (Flight Time Limitations) validators.

Each validator queries the Crew API's /api/flight-logs/ endpoint and raises
django.core.exceptions.ValidationError on a breach.  The caller (RosterCreateView)
catches these and accumulates them into a single 400 response.

EASA OPS 1.1100 limits used here:
  - 60 h in any 7 consecutive days
  - 190 h in any 28 consecutive days
  - 11 h minimum rest between end-of-last-flight and start-of-next-duty
"""

import requests
from decimal import Decimal
from datetime import datetime, timedelta, timezone as dt_timezone

from django.core.exceptions import ValidationError

CREW_API_URL = "http://127.0.0.1:8002/api"
_REQUEST_TIMEOUT = 5  # seconds


def _fetch_logs(crew_id, crew_type, since_iso):
    """Return list of flight-log dicts from the Crew API since *since_iso* (ISO-8601 string)."""
    try:
        resp = requests.get(
            f"{CREW_API_URL}/flight-logs/",
            params={"crew_id": crew_id, "crew_type": crew_type, "since": since_iso},
            timeout=_REQUEST_TIMEOUT,
        )
        if resp.status_code == 200:
            data = resp.json()
            return data if isinstance(data, list) else data.get("results", [])
    except requests.exceptions.RequestException:
        pass
    return []


def check_ftl_7days(crew_id, crew_type, proposed_date, crew_name="Unknown"):
    """
    EASA FTL: total flight hours in the 7 days ending on proposed_date must not exceed 60 h.

    Raises ValidationError with a structured dict so the caller can build
    the {"ftl_violations": [...]} response body.
    """
    LIMIT = Decimal("60.00")
    since_dt = datetime.combine(proposed_date, datetime.min.time()) - timedelta(days=7)
    logs = _fetch_logs(crew_id, crew_type, since_dt.isoformat())

    total = sum(Decimal(str(log.get("duration_hours", 0))) for log in logs)

    if total >= LIMIT:
        raise ValidationError(
            "ftl_violation",
            params={"crew": crew_name, "rule": "7-day limit", "current": float(total), "limit": float(LIMIT)},
        )
    return float(total)


def check_ftl_28days(crew_id, crew_type, proposed_date, crew_name="Unknown"):
    """
    EASA FTL: total flight hours in the 28 days ending on proposed_date must not exceed 190 h.
    """
    LIMIT = Decimal("190.00")
    since_dt = datetime.combine(proposed_date, datetime.min.time()) - timedelta(days=28)
    logs = _fetch_logs(crew_id, crew_type, since_dt.isoformat())

    total = sum(Decimal(str(log.get("duration_hours", 0))) for log in logs)

    if total >= LIMIT:
        raise ValidationError(
            "ftl_violation",
            params={"crew": crew_name, "rule": "28-day limit", "current": float(total), "limit": float(LIMIT)},
        )
    return float(total)


def check_rest_period(crew_id, crew_type, proposed_datetime, crew_name="Unknown"):
    """
    EASA FTL: at least 11 h must elapse between the end of the last flight
    (flight_date + duration_hours) and proposed_datetime.
    """
    REST_HOURS = 11
    # Look back 2 days to find the most recent log
    since_dt = proposed_datetime - timedelta(days=2)
    logs = _fetch_logs(crew_id, crew_type, since_dt.isoformat())

    if not logs:
        return None  # no prior flights → no violation

    # Find the log with the latest end-time
    def _end_time(log):
        raw = log.get("flight_date", "")
        try:
            dt = datetime.fromisoformat(raw.replace("Z", "+00:00"))
            duration = Decimal(str(log.get("duration_hours", 0)))
            return dt + timedelta(hours=float(duration))
        except (ValueError, TypeError):
            return datetime.min.replace(tzinfo=dt_timezone.utc)

    last_end = max(_end_time(log) for log in logs)

    # Make proposed_datetime timezone-aware if needed
    if proposed_datetime.tzinfo is None:
        proposed_datetime = proposed_datetime.replace(tzinfo=dt_timezone.utc)

    rest_elapsed = (proposed_datetime - last_end).total_seconds() / 3600

    if rest_elapsed < REST_HOURS:
        raise ValidationError(
            "ftl_violation",
            params={"crew": crew_name, "rule": "rest period", "current": round(rest_elapsed, 2), "limit": REST_HOURS},
        )
    return round(rest_elapsed, 2)
