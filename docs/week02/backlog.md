# User stories and backlog

Priority: P1 = smallest complete workflow, P2 = needed, P3 = AI features.
Assignee for all items: Ahmad.

| ID | Priority | Week | User story | Acceptance criteria | Requirements |
|----|----------|------|------------|---------------------|--------------|
| US-01 | P1 | 3 | As a reporter, I want to submit an issue so that the team knows about a problem. | A valid issue appears in the list as `open`; an empty title shows an error and saves nothing. | FR-02, NFR-03, NFR-04 |
| US-02 | P1 | 3 | As a user, I want to view issues so that I can follow their progress. | The list shows title, status and priority; an unknown ID returns 404. | FR-03, NFR-01 |
| US-03 | P1 | 3 | As a developer, I want to update status and priority so that work is tracked. | The new value is still there after refresh and restart. | FR-05, FR-06, NFR-04 |
| US-04 | P2 | 3 | As a user, I want to correct or remove issues so that data stays accurate. | A reporter edits only own open issues; only a developer deletes. | FR-04, FR-07 |
| US-05 | P2 | 4 | As a user, I want to search and filter so that I can find an issue quickly. | Only matching issues appear; no match shows an empty-state message. | FR-08, NFR-05 |
| US-06 | P2 | 6 | As a user, I want to sign in so that actions are protected. | Signed-out creation returns 401; a reporter changing status gets 403. | FR-01, NFR-02, NFR-06 |
| US-07 | P3 | 5-6 | As a reporter, I want a suggested category so that classifying is faster. | A category is pre-selected and can be changed before saving. | FR-09 |
| US-08 | P3 | 6 | As a reporter, I want to see similar issues so that I do not report duplicates. | Up to 3 similar issues are shown with links before saving. | FR-10 |
