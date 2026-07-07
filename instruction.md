There is an Apache-style access log located at /app/access.log.

Analyze the log and generate a JSON report at:

/app/report.json

The report must include:

- Total number of requests
- Number of unique client IP addresses
- Request counts grouped by HTTP method
- Request counts grouped by HTTP status code
- The most frequently requested path

The output must be valid JSON.

Write only the report to /app/report.json.