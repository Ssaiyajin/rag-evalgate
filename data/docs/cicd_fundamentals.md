# CI/CD Fundamentals

## 1. What Is CI/CD?

CI/CD is a software development practice that automates building, testing, and delivering applications.

- **Continuous Integration (CI):** Developers frequently merge code changes into a shared repository. Automated builds and tests detect problems early.
- **Continuous Delivery:** Code is automatically prepared for release, but production deployment may require manual approval.
- **Continuous Deployment:** Every change that passes the required checks is automatically deployed to production.

## 2. Typical CI/CD Pipeline

A common pipeline follows these stages:

1. Source: A developer pushes code to a Git repository.
2. Build: The application is compiled or packaged.
3. Test: Automated tests verify application behavior.
4. Quality checks: Linting, security scans, and code-quality checks run.
5. Package: A deployable artifact or container image is created.
6. Deploy: The application is deployed to a target environment.
7. Monitor: Logs, metrics, and alerts help detect problems.

## 3. Continuous Integration

CI pipelines commonly run when developers push commits or open pull requests.

Typical CI checks include:
- Unit tests
- Integration tests
- Code formatting and linting
- Dependency and security scanning
- Build verification

The goal is to detect defects before code reaches the main branch.

## 4. Continuous Delivery and Deployment

Continuous delivery ensures that validated software is always ready for release.

Continuous deployment goes further by automatically releasing successful changes to production.

Deployment environments commonly include:
- Development
- Testing or staging
- Production

## 5. Deployment Strategies

Common deployment strategies include:

- **Rolling deployment:** Gradually replaces old application instances with new ones.
- **Blue-green deployment:** Maintains two environments and switches traffic from the old environment to the new one.
- **Canary deployment:** Releases changes to a small percentage of users before expanding the rollout.

These strategies help reduce deployment risk and downtime.

## 6. Pipeline Artifacts

An artifact is a file or package produced by a pipeline.

Examples include:
- Compiled application packages
- Container images
- Test reports
- Evaluation results
- Build logs

Artifacts allow pipeline stages to share outputs without rebuilding everything.

## 7. Infrastructure as Code

Infrastructure as Code (IaC) manages infrastructure through version-controlled configuration files.

Tools such as Terraform allow teams to define and provision infrastructure consistently.

IaC can be integrated into CI/CD pipelines to validate infrastructure changes before deployment.

## 8. Quality Gates

A quality gate is a set of conditions that must pass before a pipeline can continue.

Examples include:
- All required tests pass.
- Code coverage meets a minimum threshold.
- No critical security vulnerabilities are detected.
- Application build succeeds.
- RAG retrieval evaluation scores meet configured thresholds.

A failed quality gate should stop the pipeline and report the failure.

## 9. Monitoring and Rollback

Monitoring helps teams understand application health after deployment.

Common monitoring signals include:
- Request count
- Response latency
- Error rate
- CPU and memory usage
- Application logs

If a deployment causes problems, rollback restores a previously working version.

## Official Documentation

- GitHub Actions: https://docs.github.com/en/actions
- GitLab CI/CD: https://docs.gitlab.com/ci/
- Terraform: https://developer.hashicorp.com/terraform/docs
- Kubernetes Deployments: https://kubernetes.io/docs/concepts/workloads/controllers/deployment/
