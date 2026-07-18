Analyze the access log located at /app/access.log and produce a summary report in JSON format.

Write the report to:

/app/report.json

The output must be valid JSON and contain the following fields:

- "total_requests": the total number of requests in the log.
- "unique_ips": the number of unique client IP addresses.
- "top_path": the most frequently requested path.