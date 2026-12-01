
# GitHub Actions Fundamentals

## 1. What Is GitHub Actions?

GitHub Actions is a CI/CD automation platform integrated into GitHub.

It allows developers to automate workflows such as:
- Running automated tests.
- Building applications.
- Performing code quality checks.
- Publishing packages.
- Deploying applications.

Workflows are defined using YAML files stored in `.github/workflows/`.

## 2. Workflow Structure

A workflow is an automated process triggered by an event in a repository.

Main components:

- Workflow: the complete automation process.
- Event: an action that triggers a workflow.
- Job: a group of steps executed on a runner.
- Step: an individual task inside a job.
- Action: a reusable unit of automation.
- Runner: the machine that executes workflow jobs.

## 3. Workflow Triggers

The `on` keyword defines when a workflow runs.

Common triggers include:

- `push`: runs when commits are pushed.
- `pull_request`: runs when a pull request event occurs.
- `workflow_dispatch`: allows manual execution.
- `schedule`: runs workflows on a cron-based schedule.

Example:

```yaml
name: CI

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]
  workflow_dispatch:
```

## 4. Jobs and Steps

A workflow can contain one or more jobs.

Jobs run in parallel by default unless dependencies are defined using `needs`.

Steps within a job execute sequentially.

Example:

```yaml
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout repository
        uses: actions/checkout@v4

      - name: Run tests
        run: pytest
```

The `runs-on` property specifies the runner environment.

## 5. Runners

GitHub-hosted runners are virtual machines maintained by GitHub.

Self-hosted runners are machines configured and maintained by the repository or organization owner.

Self-hosted runners provide greater control over the execution environment but require maintenance and security management.

## 6. Artifacts and Caching

Artifacts allow workflows to preserve and share files produced during a run.

Examples include:
- Test reports.
- Build outputs.
- Evaluation results.
- Diagnostic logs.

Caching stores reusable dependencies or files to speed up future workflow runs.

Artifacts and caches serve different purposes: artifacts preserve outputs, while caches improve execution efficiency.

## 7. Secrets and Permissions

GitHub Actions can access repository and environment secrets through the `secrets` context.

Secrets are useful for credentials, API tokens, and deployment keys.

The `permissions` field controls the access granted to the workflow's `GITHUB_TOKEN`.

Workflows should follow the principle of least privilege and avoid exposing secrets in logs.

## 8. Workflow Dependencies

The `needs` keyword defines dependencies between jobs.

A job with `needs: build` waits for the `build` job to complete successfully before running.

This enables workflows such as:

1. Build the application.
2. Run tests.
3. Deploy only after successful tests.

## 9. Common GitHub Actions Concepts

- `github`: provides information about the workflow run and repository.
- `env`: defines environment variables.
- `secrets`: accesses configured secrets.
- `matrix`: runs a job against multiple configurations.
- `if`: conditionally executes jobs or steps.
- `continue-on-error`: allows a step to fail without failing the entire job.

## Sources

- https://docs.github.com/en/actions/about-github-actions
- https://docs.github.com/en/actions/writing-workflows
- https://docs.github.com/en/actions/using-workflows/events-that-trigger-workflows
- https://docs.github.com/en/actions/using-jobs/using-jobs-in-a-workflow
- https://docs.github.com/en/actions/concepts/runners
- https://docs.github.com/en/actions/concepts/workflows-and-actions/dependency-caching
- https://docs.github.com/en/actions/concepts/workflows-and-actions/workflow-artifacts
- https://docs.github.com/en/actions/security-for-github-actions/security-guides/automatic-token-authentication

Document type: Curated technical notes
Topic: GitHub Actions fundamentals

