# ADR-023: Infrastructure as code with Terraform, one state per AWS account

Status: Accepted; applies from the AWS phase (ADR-024)    Date: 2026-12-01
Owner: Tech lead · Decided by the tech lead (closing the G2 2a gaps; M0 needs it)

**Context.** ADR-002 puts dev, staging and production in separate AWS accounts in ap-south-1, with least-privilege IAM from M0, and leaves the IaC tool to this ADR. The AWS cut-over milestone needs a pipeline that deploys to staging; until then M0 runs on the local Compose stack (ADR-024). Several controls must be code-reviewed infrastructure, not console settings: the IAM policy that allows only Bedrock's India inference profile and Bedrock invocation logging kept off (ADR-018); buckets, keys and lifecycle rules per data class (ADR-010, ADR-021); and backup copies to ap-south-2 (ADR-021).

**Decision.**
- **Terraform (HCL)** with the AWS provider. The configuration stays compatible with OpenTofu, so the licence choice is reversible.
- **State:** one S3 backend per account with versioning and S3-native locking; no shared state across accounts.
- **Layout:** `infra/modules/` (network, ecs-service, rds, s3-bucket, ses, iam-service-role, cloudfront-waf, backups) and `infra/envs/{dev,staging,prod}`.
- **Pipeline:** `plan` on every PR that touches `infra/`; `apply` to staging on merge to `main`; `apply` to production only from a release with a manual approval (PROCESS.md, CI/CD).
- **Policy checks in CI:**
  - every bucket has encryption and a lifecycle rule;
  - no Bedrock permissions while ADR-025 applies; if the ADR-018 route is ever enabled, only `in.anthropic.*` inference profiles;
  - no resource is outside ap-south-1 or ap-south-2.
- Exact Terraform and provider versions are pinned in `.terraform.lock.hcl` and listed in TECH_STACK.md.

**Alternatives.**
- *AWS CDK (Python):* same language as the backend, but it ties us to CloudFormation's drift and rollback behaviour, and plan output is harder to review.
- *Pulumi:* adds a hosted state service or self-managed backend.
- *Console set-up:* not reviewable or repeatable.

**Consequences.** Infrastructure changes go through PRs like code. The team needs Terraform skills, which are common.

**Verification.** At cut-over: `terraform plan` is clean for staging, and the CI policy checks fail on a bucket without a lifecycle rule and on any resource outside the two Indian regions.

**Rollback.** Switch to OpenTofu with the same HCL. Moving to CDK means rewriting the modules.
