# Transferred offline security requirements

The owner approved transfer and supersession of donor-only rollout drafts as part
of repository consolidation. Their unfinished requirements are retained here:

| Donor draft | Last reviewed head | Receiving owner |
| --- | --- | --- |
| [LaTeX #13](https://github.com/edithatogo/unimelb-thesis-template-latex/pull/13) | `8fd3e3563a36b1efa2b75612822ecba320926b1f` | [Typst #9](https://github.com/edithatogo/unimelb-thesis-template-typst/pull/9) and this track |
| [Quarto #13](https://github.com/edithatogo/unimelb-thesis-template-quarto/pull/13) | `0be78fe5a6605c224c015ede57d4d66f7123c6ad` | [Typst #9](https://github.com/edithatogo/unimelb-thesis-template-typst/pull/9) and this track |

The receiver's actual rollout draft stays open. Closing a donor-only caller is an
approved migration disposition, not a merged feature or passing security scan.
Preserve ordinary privacy-and-secrets, CodeQL, dependency review, workflow lint
and required document/coverage gates during migration.

## Outstanding operational gates

- [!] Provision an available runner qualified for `ai-security-offline`. The
  observed central runner `pleiadeswin-heavy-3` is offline and does not establish
  this qualified execution environment.
- [!] Qualify the immutable tool image, no-network execution and installed model
  artifacts. Retain the GLiNER model/download/license and resource requirements;
  do not route private manuscripts through a hosted service to obtain green CI.
- [!] Resolve the central image/vulnerability/privacy findings and retain actual
  evidence before enabling the required caller. A cancelled or never-started job
  is unexecuted. Hosted fallback qualification elsewhere is not portable evidence.
- [ ] Reconcile the central reusable workflow pin (donor drafts last reviewed
  `36362fa872e4ce747266a6e795fcefa3dd343f67`) with the receiving rollout after the
  central qualified workflow is available.
- [ ] Run the receiver against the qualified image/runner/model with synthetic
  positive/negative fixtures, least permissions, bounded execution and safe log
  retention; bind the receipt to the exact receiving commit and image digest.
- [ ] Verify required-check behavior and failure propagation before enabling a
  new mandatory gate. Preserve the sole maintainer's zero-review requirement.

Central programme and current blocker disposition remain in
[repository-standards PR #437](https://github.com/edithatogo/repository-standards/pull/437).
Do not infer runner provisioning from desired configuration checked into Git.
