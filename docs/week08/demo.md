# Demonstration plan

Open the live site a few minutes early, because it may be asleep.

1. **Visitor:** show the list. Open `/ui/new` while signed out: "Sign in first" (401).
2. **Register a reporter** and create "Upload crashes on large files". Show the
   suggested category, then save.
3. **Duplicate:** create a similar issue and show the duplicate warning.
4. **Denied action:** as reporter, open the edit address of an issue that someone
   else reported (`/ui/issues/1/edit`): "Access denied" (403).
5. **Developer:** sign in, change the status and priority.
6. **Search and filter** for the changed issue.
7. **Evidence:** GitHub Actions run, commit history, evaluation results, limitations.
