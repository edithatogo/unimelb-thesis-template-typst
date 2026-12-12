# Tech stack

The maintained engine is Typst 0.15.1, recorded in `typst.toml`. Python standard
library tools plus pinned JSON Schema validation and coverage dependencies provide
the contract, source, policy and rendered-output checks. qpdf and Poppler inspect
actual PDF structure and extracted content. GitHub Actions pins actions by commit;
Renovate is the single dependency update bot.

`contracts/thesis/v1/` is the sole canonical contract owner. Preserve manifest and
fixture identities. Engine consumers must declare their supported slice instead
of creating a competing policy schema. Planned donor engines retain their own
license files and entrypoints beneath `engines/` after the migration gate.

Conductor 0.4.1 is the upstream Gemini extension pinned at
`7a5c560a4fdf5297be58594cc37527eb12790272` in `.repo-tools/conductor`.
It supplies native setup, newTrack, implement, review, status and revert commands.
The repository-local context remains readable by agents using other clients.
Gemini CLI 0.73.0 is the qualified optional command host. No model call is needed
to validate context or list the linked extension.

Latest stable tool selection and migration qualification are recorded in the
[consolidation track](tracks/thesis_consolidation_20261212/index.md). Updating a
version requires installing it and running the affected checks; a version string
alone is not qualification. TeX Live container digest and Quarto tool pins will be
retained with their engines, not silently unified with Typst dependencies.
