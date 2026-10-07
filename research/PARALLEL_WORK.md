# Parallel Brawl work — scoped leases

The user authorized independent parallel work and this lease extension on
October 7, 2026. Existing main ownership stays on HANDOFF.md. Parallel claims
are managed in HANDOFF_LEASES.json, shown by the updated agent-handoff status.
Both Claude and Codex installations have the same script and guidance.

Each agent owns a separate Git branch/worktree, build directory and private
evidence paths. Reserve the whole fighter, not just one function, to prevent
two agents making conflicting split/symbol changes in the same module.

```text
python <your-skill>/scripts/handoff.py --dir research status
python <your-skill>/scripts/handoff.py --dir research lease-claim codex codex-fighter "fighter/unit" --repo ../brawl-parallel --resource fighter/ft_name
python <your-skill>/scripts/handoff.py --dir research lease-log codex codex-fighter -m "milestone" --verified "127/127 and independent check" --next "exact next action"
python <your-skill>/scripts/handoff.py --dir research lease-release codex codex-fighter -m "commit ID and outcome" --next "integrator pickup"
```

The physical checkout is implicitly reserved. Logical parents conflict with
children; shared headers/tools need explicit shared resource claims. Isolated
copies of configure.py/verified_objects can change independently; integration
resolves those Git conflicts afterward and reruns all verification gates.
Declare known resources up front. If a new shared change is needed, pause work
and release/reclaim with the expanded resource set before editing it.

Main claims may declare `--resource fighter/ft_donkey` (repeatable). Existing
tasks naming exactly one ft_* module infer that fighter automatically. An
unknown main task is conservatively project-wide; integration/autopilot is
always global. Never use --force to bypass scoped conflicts.

Parallel agents leave the main board and PROJECT_STATE to the main owner;
their scoped log/release commands append worktree-stamped journal entries
without changing main Next/verified fields. Maintain a separate task pickup
file under codex_parallel/. Originals are private local copies, never committed.

Integration: release parallel leases once commits and handoff are ready; the
integrator claims main with a task containing `integration`, then retains that
exclusive lease through cherry-picks/rebases and fresh verification. BrawlTool
integrate requires `leases --require-integration` to pass. The exclusive lease
blocks new parallel claims, closing the gap between checking and merging.

This coordinates cooperating agents; it does not intercept arbitrary filesystem
writes. All agents must use their own checkout and obey the resource declarations.
Expiry is not proof a build stopped: inspect running processes before takeover.

Validation: 16 temporary-board scoped-lease tests in each runtime, including
concurrent conflicting claims, expiry, ownership, corrupt ledgers, legacy main
compatibility, scoped-log isolation and exclusive integration. BrawlTool's
existing 69 tests passed; the integration guard has a separate failure-path test.
