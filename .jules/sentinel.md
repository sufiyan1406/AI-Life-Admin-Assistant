## 2025-06-08 - PostgREST Query Parameter Injection
**Vulnerability:** Found PostgREST Query Parameter Injection in `backend/services/db.py`. Supabase REST API URLs were being constructed by directly concatenating unsanitized user inputs (`task_id`, `category`, etc.) into the URL query string.
**Learning:** Concatenating user inputs into URLs when using a PostgREST-based API like Supabase allows attackers to inject arbitrary query parameters (like `&select=...` or filters). This effectively acts as SQL injection for the REST API.
**Prevention:** Always use the request library's built-in parameterization (e.g., `params` kwarg in python `requests`) rather than manual string formatting to build URL query strings safely. This ensures variables are properly URL-encoded.
