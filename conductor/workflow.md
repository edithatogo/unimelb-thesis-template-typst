# Sole-developer agent workflow

1. Read this index, the track registry, active track and repository instructions.
   Inspect current main and open PRs. Assign file ownership when agents work in
   parallel; use isolated worktrees and preserve other agents' edits.
2. Record the requested outcome, accepted scope, meaningful acceptance checks,
   dependency decisions and rollback path. Reuse an existing track when it owns
   the work. User authorization already present in the session remains valid.
3. Mark one actionable task `[~]`, implement a focused change, and run the checks
   that establish its behavior. Use a regression test for a concrete defect.
   Record a real missing runtime or provisioning gate as `[!]` with evidence.
4. Reconcile existing PRs before importing their source. Verify the exact PR head,
   conversations and required checks, merge under existing rules, then inspect
   receiving-branch checks. Do not treat cancelled, skipped required jobs or
   nonexecuted service jobs as success. Never bypass to disguise a failed gate.
5. Keep mandatory approving reviews at zero. Independent agent review is useful
   for substantial changes, but does not create a permanent reviewer requirement.
   Branch updates use expected-head leases. Releases and publishing remain tag-only.
6. Update the plan with observed results, commit/PR/run links and remaining limits.
   Mark `[x]` only when acceptance evidence exists. End with concrete completed
   work and remaining blockers, without presenting a prepared PR as a merged one.

Use `make verify` for native Typst acceptance and `make coverage` for the existing
Python gate. Keep the four-profile builds, privacy checks, workflow lint, contract
tests and required ruleset checks intact. The offline-security rollout in PR #9
requires a qualified isolated runner, image and model; ordinary hosted checks do
not satisfy those conditions.

Install native Conductor using `git submodule update --init .repo-tools/conductor`
and `gemini extensions link "$PWD/.repo-tools/conductor" --consent` after verifying
the pinned revision. Run `gemini extensions list` to confirm the actual link.
Then `/conductor:status`, `/conductor:newTrack`, `/conductor:implement` and
`/conductor:review` use this context. An agent should honor the active user's
approval and current task scope when upstream workflow text suggests confirmation.

For client-independent verification, run
`python scripts/conductor_runtime.py check --track thesis_consolidation_20261212`.
The runtime validates the actual upstream checkout, gitlink, six command prompts,
current context and explicit track. `status --track ...` reads the durable plan;
`prompt implement --track ...` loads the pinned upstream workflow for another
agent client. These commands do not claim an AI model inference was executed.
