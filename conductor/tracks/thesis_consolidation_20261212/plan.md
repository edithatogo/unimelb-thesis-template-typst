# Implementation plan

- [x] Audit thesis engines, licenses, current main and open work. Donors are MIT;
  Typst receiver is Apache-2.0. Branding retains separate restrictions.
- [~] Reconcile existing substantive PRs before source import. Completed source
  merges: LaTeX #38, #29, #28, #34; Typst #40 and #41. Remaining source defects
  and exact checks are being qualified on their original PRs.
- [x] Install upstream Conductor 0.4.1, preserve UMTHESIS history, complete native
  context and verify extension registration/command loading. Pinned checkout and
  both tracks pass `scripts/conductor_runtime.py check`; Gemini CLI 0.73.0 links
  the actual upstream extension and lists it as enabled, with its GEMINI.md loaded.
- [~] Transfer donor-only offline draft requirements and publish this track before
  closing those drafts using the user's approved supersession disposition.
- [!] Receiver offline rollout remains unexecuted: qualified isolated runner,
  approved image/model and vulnerability/privacy evidence are still required.
- [ ] Import exact merged LaTeX/Quarto trees with separate licenses and a complete
  source manifest; record any path adaptations and preserved release provenance.
- [ ] Install current qualified dependencies, document useful alternatives and
  exclusions, run source/native/coverage/receiving checks on the exact candidate.
- [ ] Merge receiving PR and record main-branch checks; root may then make verified
  donors private and archive them. No donor has been retired by this track yet.
