# REST APIs

> A REST API is a predictable way for apps to request and change data over HTTP using URLs and verbs like GET and POST.
> **Difficulty:** Beginner | **Time:** ~45 minutes | **Prerequisites:** basic JavaScript, JSON

## 1. Introduction — what is it?
REST (Representational State Transfer) is a style for web APIs. Resources (users, orders, lessons) live at URLs; HTTP methods say what to do: GET read, POST create, PUT/PATCH update, DELETE remove.

## 2. Purpose — why does it exist?
So a phone app, website and partner system can all use the same backend without custom protocols.

## 3. Real-world applications
Payment status checks, lesson progress sync, product catalogues, weather data, login sessions.

## 4. How it works
Client sends a request (method + URL + headers + optional JSON body). Server validates, does the work, returns a status code (200 OK, 201 Created, 400 Bad Request, 401 Unauthorised, 404 Not Found, 500 Server Error) and usually JSON.

## 5. Architecture
Client → HTTPS → API server (routing, auth, validation) → database. Stateless: each request carries its own auth token; the server stores no session memory between requests.

## 6. Popular tools
| Tool | What it does | Link |
|---|---|---|
| Public APIs list | Free APIs to practise with, with auth/HTTPS/CORS metadata | [public-apis](https://github.com/public-apis/public-APIs) |
| Browser DevTools Network tab | See real requests | Built in |

## 7. Implementation
Design nouns not verbs: `GET /lessons`, `POST /lessons`, `GET /lessons/42`. Validate input, return consistent errors, version when you must break compatibility (`/v2/`).

## 8. Code example
```js
async function getLesson(id, token) {
  const res = await fetch(`https://api.example.com/lessons/${id}`, {
    headers: { Authorization: `Bearer ${token}` }
  });
  if (!res.ok) throw new Error(`Request failed: ${res.status}`);
  return res.json();
}
```
Replace the example domain with a real API from the Public APIs list.

## 9. Best practices
HTTPS always, pagination for lists, idempotent retries for payments, clear error messages, rate limits, OpenAPI documentation.

## 10. Common mistakes
Verbs in URLs (`/getLesson`), 200 for errors, no auth on write endpoints, returning whole tables, leaking stack traces.

## 11. Security considerations
Authenticate every non-public endpoint, authorise per resource (user A must not read user B's data), validate and sanitise input, never put secrets in URLs.

## 12. Performance considerations
Cache GET responses, compress JSON, select only needed fields, add database indexes behind hot endpoints, measure p95 latency.

## 13. Project ideas
- **Beginner:** fetch and display data from a free public API.
- **Intermediate:** CRUD API for a shop inventory with auth.
- **Advanced:** versioned API with rate limiting and tests.

## 14. Learning resources
- [Public APIs](https://github.com/public-apis/public-APIs) — practise targets.
- [MDN Web Docs](https://github.com/mdn/content/) — HTTP and Fetch reference.

## 15. Further reading
- [System Design Primer](https://github.com/donnemartin/system-design-primer) — scaling APIs.
- [HTML/CSS/JS basics](../frontend/html-css-javascript-basics.md)
