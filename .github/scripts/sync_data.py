import json
import re
import sys
from datetime import date


def parse_job_date(raw):
    s = str(raw or "").strip()
    if not s:
        return None
    m = re.match(r"^(\d{1,2})\.(\d{1,2})\.(\d{2,4})$", s)
    if m:
        year = int(m.group(3))
        if year < 100:
            year += 2000
        try:
            return date(year, int(m.group(2)), int(m.group(1)))
        except ValueError:
            return None
    m = re.match(r"^(\d{4})-(\d{1,2})-(\d{1,2})", s)
    if m:
        try:
            return date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
        except ValueError:
            return None
    return None


def main():
    src_path = sys.argv[1] if len(sys.argv) > 1 else "data.new.json"
    dst_path = sys.argv[2] if len(sys.argv) > 2 else "data.json"

    with open(src_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    assert "jobsData" in data and "eventsData" in data and "submissionData" in data

    today = date.today()
    kept = []
    for job in data["jobsData"].get("jobs", []):
        hay = (job.get("source", "") + " " + job.get("url", "")).lower()
        if "karriere.at" in hay or "willhaben.at" in hay:
            continue
        job_date = parse_job_date(job.get("date"))
        if job_date and (today - job_date).days > 30:
            continue
        kept.append(job)

    data["jobsData"]["jobs"] = kept
    data["jobsData"]["totalCount"] = len(kept)

    with open(dst_path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


if __name__ == "__main__":
    main()
