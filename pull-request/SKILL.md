---
name: pull-request
description: >-
  Complete a pull request from branch preparation through review readiness and
  automated-review closure. Use when Codex must open or update a PR, request
  shanewiseman as a required reviewer, monitor Jenkins and the
  jenkinsservice/ai-review check, fix check failures, respond to review comments,
  deduplicate repeated findings, resolve review threads, and repeat until the
  latest revision is clean.
---

# Pull Request

Drive the PR to a reviewable, validated state. Do not merge it.

## Establish scope

1. Read the repository's agent instructions and contribution guidance.
2. Inspect the worktree, current branch, remote, base branch, and existing PRs.
3. Preserve unrelated work. Stage and commit only files belonging to the task.
4. Confirm that the current branch contains the intended changes and is not the
   protected base branch.
5. Inspect every applicable pull request template before creating the PR.
6. Authenticate with the hosting provider and determine the current account
   before performing PR operations.

Treat opening the PR, requesting the reviewer, posting review replies, and
resolving threads as authorized only when the user's request includes those
actions.

## Prepare the submission

1. Review the diff against the base branch.
2. Run the repository's relevant formatting, lint, test, and build checks.
3. Correct failures caused by the submission. Do not hide failures by weakening
   tests or checks.
4. Commit the scoped changes with a clear message.
5. Push the branch without force unless the user explicitly authorizes a force
   push.

## Open and ready the pull request

1. Reuse the existing PR for the head branch if one exists; otherwise create the
   PR as a draft.
2. Build the title and description from the repository template. Summarize the
   change, validation performed, and any known limitations.
3. Request `shanewiseman` as a reviewer and treat that review as required. Verify
   that the request is visible on the PR. Do not modify repository branch
   protection merely to make the reviewer required.
4. Move the PR from draft to ready for review after its description, commits,
   and local validation are complete.
5. Record the PR URL and current head commit.

## Monitor the latest revision

Always evaluate checks and comments against the current PR head commit. A push
invalidates prior check results for completion purposes.

1. Poll the PR checks frequently enough to detect progress while still reporting
   a concise status update at least once per minute.
2. Wait for the Jenkins pipeline checks associated with the latest head commit.
3. If a Jenkins check fails:
   - Open its details and inspect the failing stage and logs.
   - Determine whether the failure is caused by the PR, infrastructure, or an
     unrelated external dependency.
   - Fix in-scope PR failures, validate locally, commit, push, and restart this
     monitoring workflow for the new head.
   - Report an infrastructure or out-of-scope failure with evidence when it
     cannot be fixed safely within the task. Do not guess or make unrelated
     changes.
4. After the latest Jenkins pipeline succeeds, monitor
   `jenkinsservice/ai-review`.
5. Start a five-minute deadline when the latest Jenkins pipeline finishes
   successfully. Poll `jenkinsservice/ai-review` until it reaches a terminal
   state.
6. If `jenkinsservice/ai-review` does not complete within five minutes, treat the
   timeout as an issue, report its last observed status and elapsed time, and end
   responsibility for this run.
7. If the check completes unsuccessfully, inspect and address it like any other
   check failure when actionable. Otherwise report the blocking result with
   evidence and end the run.

Never use a check result from an older commit to declare the PR complete.

## Address review comments

After `jenkinsservice/ai-review` completes successfully, refresh all PR review
threads and conversation comments. Process every new unresolved actionable
comment before declaring completion.

Before responding, compare each new comment with previously handled threads. A
comment is repeated only when it raises the same underlying claim or requests
the same change as an earlier thread and the earlier fix or disagreement still
applies to the latest head. Wording, severity, or line-location changes alone do
not make a finding new. If the prior disposition no longer applies or the match
is uncertain, treat the comment as new.

For a comment whose recommendation is correct:

1. Reply before editing. State explicitly that you agree and briefly describe
   how you will address it.
2. Implement the fix, run the relevant validation, commit it, and push it.
3. Reply again after the push. Identify the commit, the relevant file or
   location, and that the fix was introduced in the new revision.
4. Resolve the review thread only after the fix is available on the PR.

For a comment whose recommendation is not correct:

1. Verify the code and relevant requirements.
2. Reply with a concrete explanation of why you disagree, including supporting
   evidence when useful.
3. Resolve the thread after posting the explanation.

For a verified repeated comment:

1. Confirm the earlier thread's fixing commit or disagreement evidence still
   applies to the latest head.
2. Do not reply, modify code, resolve the repeated thread, or rerun checks solely
   because it was repeated.
3. Treat the repeated comment as non-actionable and record its prior disposition
   for the final report.

Do not silently dismiss, hide, or resolve a new comment. Do not claim a fix
before it has been pushed. Avoid duplicate replies by checking the thread
history before posting. Verified repeated comments are the explicit exception:
ignore them according to the procedure above.

## Repeat after changes

When addressing a comment or failure changes the branch:

1. Capture the new head commit.
2. Monitor the Jenkins pipeline for that revision.
3. Apply the five-minute `jenkinsservice/ai-review` deadline after the pipeline
   succeeds.
4. Refresh comments after the AI-review check completes.
5. Address new comments with the same reply, fix or explain, and resolve
   sequence.

Repeat until a terminal condition is reached.

## Completion conditions

Finish successfully only when all of the following are true for the latest head
commit:

- The PR is ready for review.
- `shanewiseman` is requested as a reviewer and is treated as required.
- The Jenkins pipeline completed successfully.
- `jenkinsservice/ai-review` completed successfully within five minutes of the
  successful pipeline.
- A final refresh after that check found no new unresolved actionable comments.
  Verified repeated comments are non-actionable and do not block completion.

If every remaining unresolved comment is a verified repeat of a previously
handled finding, consider the PR complete.

Also finish, while clearly reporting an issue, when the AI-review deadline
expires or an unfixable external blocker prevents progress. Leave the PR open
and do not merge it.

## Final report

Return:

- The PR URL and latest commit.
- Ready-for-review and reviewer-request status.
- Jenkins and `jenkinsservice/ai-review` outcomes.
- Each review comment disposition and the fixing commit, or the disagreement
  rationale.
- Each ignored repeated comment and the prior disposition it duplicates.
- Any unresolved blocker or the statement that no unresolved actionable
  comments remain.
