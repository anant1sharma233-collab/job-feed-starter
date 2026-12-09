1. City bug: "Bangalore" missed the alias list (case). Fixed with c.lower().
2. Years bug: "0-2 yrs" read the last number (2). Fixed to first number (0).
3. Duplicate bug: same job in big/small letters counted twice. Fixed with strip+lower.
4. Added search(jobs, city, role_contains, fresher_only=True), newest first.
5. Added app.py (Python only, no install): GET /jobs?city=Pune&q=analyst.
6. Threw away: a Flask version - extra install, not needed for this task.
7. Tests: pytest -q passes 3/3. No tests were changed.