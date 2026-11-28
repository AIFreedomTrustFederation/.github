# Automation concurrency and branch-ownership convention

Status: proposed convention for Federation automation (human operators, GitHub Copilot, Dependabot and the AIFT automation agents). It records working rules only; it does not change any repository setting, ruleset or deployment gate.

## Goal

Prevent competing automation from modifying the same integration target (a repository's default branch or an open PR branch) at the same time, and keep a trace of who changed what.

## Branch naming and ownership

- Automation branches use `auto/<agent>/<topic>`, for example `auto/grok-bot/dependabot-config`. Dependabot keeps its own `dependabot/...` branches; Copilot keeps its `copilot/...` branches.
- One open integration PR per topic. Before pushing, check for an existing owner:

  ```sh
  gh pr list --repo <owner>/<repo> --state open --json number,headRefName --jq '.[] | select(.headRefName | contains("<topic>"))'
  ```

  If a PR or branch for the topic exists and belongs to another agent, extend or comment on it instead of opening a duplicate.
- Always branch from the latest default branch and keep PRs short-lived. Delete the branch after merge (repositories already delete merged branches automatically).
- Never force-push a default branch and never overwrite another agent's branch.

## Workflow concurrency groups

- CI-only jobs (read-only, safe to supersede) use:

  ```yaml
  concurrency:
    group: ci-${{ github.workflow }}-${{ github.ref }}
    cancel-in-progress: true
  ```

- Workflows that write to the default branch, PR branches, releases or other repositories use one shared queue per repository and never cancel a running write:

  ```yaml
  concurrency:
    group: integrate-${{ github.repository }}-${{ github.ref }}
    cancel-in-progress: false
  ```

- Deployment workflows keep their own group per target environment (for example `deploy-<environment>`), `cancel-in-progress: false`, and stay behind their existing gates and protected environments. Merging source is not authorization to deploy.
- Declare explicit `permissions:` per workflow (read-only by default; grant `contents: write` or `pull-requests: write` only on the job that needs it).

## Merging

- Use squash merges.
- Where a repository requires status checks on its default branch, enable auto-merge on the PR and let GitHub merge when the required checks pass.
- Where a repository has no required checks, GitHub merges an auto-merge PR immediately. In that case wait for the PR's checks to finish green first, then enable auto-merge.
- Do not use administrator bypass flags to merge PRs.

## Recording changes

Record each automated GitHub configuration change with: previous value, new value, rollback command, verification result and timestamp (a dated log file in the operator's workspace or the PR description is sufficient). Report exact commit SHAs and CI results.
