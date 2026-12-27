# Known limitations and future work

## Limitations
- No separate CSRF tokens (cookies use SameSite=Lax) and no login rate limit.
- Anyone can register as a reporter, and anyone can read issues.
- No password reset, pagination or database migrations.
- Two registrations of one username at the same moment can cause a server error.
- The model is trained on a small synthetic English dataset and is often wrong.
- Duplicate detection compares words, not meaning.
- Free hosting sleeps when idle, so the first request is slow.

## Optional future improvements
CSRF tokens and rate limiting, pagination, migrations, more varied training data.
