# Taskboard — React To-Do List
React frontend, Node.js HTTP API and SQLite database. Register and sign in, add/edit/delete/complete tasks, filter by status, and refresh server data with Sync. Passwords use salted scrypt hashes; session tokens are hashed server-side, with HttpOnly/SameSite cookies. Queries are scoped to the signed-in user.

Requires Node.js 22.13+ (node:sqlite may emit an experimental warning).
```bash
npm install
npm run server
# second terminal:
npm run dev
```
Open the Vite URL. The same account can retrieve the same tasks when accessing the same running backend. This is a local demo, not a cloud deployment: cross-device access needs hosting with HTTPS, secure cookies and production security review. No offline editing. The former localStorage data is not automatically imported; the original browser data remains in taskboard-v1. Do not commit tasks.sqlite or personal data. Use npm run build for the frontend bundle.
