## 2025-06-15 - [HIGH] Fix HTTP Parameter Injection
**Vulnerability:** HTTP parameter injection due to manual string formatting and concatenation of URL queries with user-supplied variables (like `task_id` or `category`). This could allow attackers to manipulate queries if unencoded characters like `&` or `#` are supplied.
**Learning:** Hardcoding or string formatting URLs with dynamic input in `requests` calls bypasses encoding protection and leaves the API vulnerable to parameter injection and unexpected behaviors.
**Prevention:** Always use the `params` keyword argument provided by the `requests` library to pass query parameters. It handles URL encoding securely and cleanly.
