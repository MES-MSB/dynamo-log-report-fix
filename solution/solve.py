import json
import re
from collections import Counter

paths = Counter()
methods = Counter()
status_codes = Counter()
ips = set()
total = 0

pattern = re.compile(
    r'(\S+) .* "(GET|POST|PUT|DELETE|PATCH|HEAD|OPTIONS) (\S+) [^"]+" (\d{3})'
)

with open("/app/access.log", "r") as f:
    for line in f:
        line = line.strip()
        if not line:
            continue

        total += 1

        match = pattern.search(line)
        if not match:
            continue

        ip = match.group(1)
        method = match.group(2)
        path = match.group(3)
        status = match.group(4)

        ips.add(ip)
        methods[method] += 1
        status_codes[status] += 1
        paths[path] += 1

report = {
    "total_requests": total,
    "unique_ips": len(ips),
    "methods": dict(methods),
    "status_codes": dict(status_codes),
    "top_path": paths.most_common(1)[0][0] if paths else None,
}

with open("/app/report.json", "w") as out:
    json.dump(report, out, indent=2)

print("Report written to /app/report.json")