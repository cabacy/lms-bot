import requests
from datetime import datetime, date, timezone
from icalendar import Calendar
from config import ICS_URL, MAX_DEADLINES

def _normalize_datetime(dt_obj):
    """Приводит date/datetime к aware datetime в UTC"""
    if isinstance(dt_obj, datetime):
        return dt_obj if dt_obj.tzinfo else dt_obj.replace(tzinfo=timezone.utc)
    if isinstance(dt_obj, date):
        return datetime(dt_obj.year, dt_obj.month, dt_obj.day, tzinfo=timezone.utc)
    raise ValueError(f"Неподдерживаемый формат даты: {type(dt_obj)}")

def get_deadlines() -> list[dict]:
    try:
        resp = requests.get(ICS_URL, timeout=10)
        resp.raise_for_status()
        cal = Calendar.from_ical(resp.text)
    except Exception as e:
        raise RuntimeError(f"Ошибка загрузки календаря: {e}")

    now = datetime.now(timezone.utc)
    deadlines = []

    for event in cal.walk('VEVENT'):
        dt_end = event.get('DTEND')
        dt_start = event.get('DTSTART')
        raw_due = dt_end.dt if dt_end else dt_start.dt

        try:
            due = _normalize_datetime(raw_due)
        except ValueError:
            continue  # Пропускаем события с битой датой

        if due > now:
            deadlines.append({
                "due": due,
                "title": str(event.get('SUMMARY', 'Без названия')),
                "url": str(event.get('URL', ''))
            })

    deadlines.sort(key=lambda x: x["due"])
    return deadlines[:MAX_DEADLINES]