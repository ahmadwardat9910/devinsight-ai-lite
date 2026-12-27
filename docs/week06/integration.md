# Integration: accounts and suggestions

## Accounts
Anyone can register as a reporter. The developer account is created at start-up
from the `DEV_USERNAME` and `DEV_PASSWORD` environment variables (password of at
least 8 characters). Passwords are stored as salted PBKDF2 hashes.

PowerShell:

    $env:DEV_USERNAME = "choose_a_name"
    $env:DEV_PASSWORD = "choose-a-password"
    uvicorn devinsight.api:app --app-dir src

| Action | Visitor | Reporter | Developer |
|--------|---------|----------|-----------|
| View and search | yes | yes | yes |
| Create | no (401) | yes | yes |
| Edit | no | own open issues | any |
| Status, priority, delete | no | no (403) | yes |

Cookies use SameSite=Lax to limit cross-site form posts; there are no separate
CSRF tokens and no login rate limit.

## Suggestions
- Category: the Week 05 model. The user can change it.
- Duplicates: TF-IDF cosine similarity with existing issues, at most 3 with a score
  of 0.2 or more. It compares shared words, so reworded duplicates can be missed.
