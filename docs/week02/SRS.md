# Software Requirements Specification: DevInsight AI Lite

## 1. Purpose and scope
A small web system where users report software issues and developers review and
resolve them. It suggests a category for each issue and warns about possible duplicates.
All data is fictional.

Out of scope: file attachments, email notifications, mobile apps, paid services.

## 2. Users
| Role | Can do |
|------|--------|
| Reporter | Sign in, create issues, view and search issues, edit own open issues |
| Developer | Everything a reporter can, plus change status and priority, edit and delete any issue |

## 3. Main workflow
1. A reporter signs in and submits a title and description.
2. The system validates the input, suggests a category and lists similar issues.
3. The reporter confirms, and the issue is saved as `open`.
4. A developer sets the priority and moves it to `in_progress`, then `resolved`, then `closed`.

Unsuccessful actions:
- Missing title or description: the issue is not saved and an error is shown.
- A reporter tries to change status or delete an issue: access is denied (HTTP 403).
- A visitor who is not signed in tries to create an issue: access is denied (HTTP 401).
- Unknown issue ID: HTTP 404.

## 4. Functional requirements
| ID | Requirement |
|----|-------------|
| FR-01 | A user can sign in and sign out. |
| FR-02 | A signed-in user can create an issue with a title and description. |
| FR-03 | A user can view a list of issues and the details of one issue. |
| FR-04 | A reporter can edit own open issues; a developer can edit any issue. |
| FR-05 | A developer can change status: open, in_progress, resolved, closed. |
| FR-06 | A developer can set priority: low, medium, high, critical. |
| FR-07 | A developer can delete an issue. |
| FR-08 | A user can search by keyword and filter by status, priority and category. |
| FR-09 | The system suggests a category (bug, feature, performance, documentation) that the user can change. |
| FR-10 | The system shows up to 3 similar existing issues before saving a new one. |

## 5. Nonfunctional requirements
| ID | Requirement |
|----|-------------|
| NFR-01 | With 500 issues, the list page responds within 2 seconds on a warm server. |
| NFR-02 | Passwords are stored only as salted hashes. |
| NFR-03 | All input is validated on the server; titles are 3 to 120 characters, descriptions 10 to 2000. |
| NFR-04 | Saved records remain after a restart or redeployment. |
| NFR-05 | Pages are usable at a screen width of 360 px. |
| NFR-06 | Secrets are read from environment variables and never committed. |
