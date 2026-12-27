# Requirements and evidence

| ID | Requirement | Where | Evidence |
|----|-------------|-------|----------|
| FR-01 | Sign in and out | `web.py`, `auth.py` | `test_wrong_password`, `test_sign_out_removes_access` |
| FR-02 | Create issue | `api.py`, `web.py` | `test_create_read_update_delete` |
| FR-03 | List and details | `api.py`, `web.py` | `test_create_read_update_delete` |
| FR-04 | Edit permissions | `auth.can_edit` | `test_reporter_limits`, `test_reporter_cannot_edit_others` |
| FR-05 | Change status | `web.py`, `api.py` | `test_create_edit_and_change_status`, `test_reporter_limits` |
| FR-06 | Priority by developer only | `api.py`, `web.py` | `test_reporter_limits` |
| FR-07 | Delete by developer | `api.py`, `web.py` | `test_delete_and_missing_issue`, `test_reporter_limits` |
| FR-08 | Search and filter | `web.issue_list` | `test_search_and_filter`, `test_category_filter` |
| FR-09 | Category suggestion | `ml.py` | `test_suggestions`, [evaluation](../week05/results.md) |
| FR-10 | Duplicate suggestions | `ml.py` | `test_review_step_shows_duplicates_and_saves_nothing`, `test_unrelated_issue_is_not_a_duplicate` |
| NFR-01 | List page within 2 s, 500 issues | | [response times](performance.md), measured locally |
| NFR-02 | Salted password hashes | `auth.py` | `test_passwords_are_salted_and_hashed` |
| NFR-03 | Server-side validation | `schemas.py` | `test_invalid_create_saves_nothing`, `test_invalid_update` |
| NFR-04 | Data survives restart and redeploy | Neon | `test_data_survives_restart`, [live check](../week07/deployment.md) |
| NFR-05 | Usable at 360 px width | Bootstrap | manual check on a phone |
| NFR-06 | Secrets from environment | `api.py`, `database.py` | code and Render settings |

Run the tests with `pytest`. CI runs them on each push.
