An Apache-style access log is at /app/access.log. Parse it and write a JSON summary
to /app/report.json (a single JSON object, UTF-8).

The report must contain exactly these three keys:

1. "total_requests" — an integer: the number of non-empty log lines (requests).
2. "unique_ips" — an integer: the count of distinct client IP addresses (the first
   whitespace-separated field of each line).
3. "top_path" — a string: the request path (the URL between the HTTP method and the
   protocol in the quoted request) that appears most often. If several paths tie,
   report the one that reaches the highest count first when reading the log top to bottom.

Write only those three keys and nothing else to /app/report.json.
