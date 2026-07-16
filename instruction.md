There is an access log at this location: /app/access.log.
Parse it and write a summary report as JSON to /app/report.json.
The report must be a single JSON object with exactly these three keys:
"total_requests" — an integer, the total number of request lines in the log.
"unique_ips" — an integer, the number of distinct client IP addresses that made requests.
"top_path" — a string, the request path (e.g. "/index.html") that appears most often across all requests.
Write the file so it can be loaded with a standard JSON parser.

