# ADR-002: Host the pilot on AWS in Asia Pacific (Mumbai), ap-south-1

Status: Accepted; WAF placement amended by [ADR-034](ADR-034-lean-aws-pilot-shape.md); phased by [ADR-024](ADR-024-local-first-mvp-aws-target.md) on 2026-12-01 (local MVP first, AWS before recruiting). Model inference is now OpenAI (ADR-025)    Date: 2026-11-30
Owner: Tech lead · **Approved by the product owner on 2026-11-30** (Stage 2a thread; expensive to reverse)

**Context.** The PRD names no cloud. Personal data of people in India is processed under the DPDP Act 2023 (NFR-28, A-37), the model provider must not train on submitted data and must limit retention (A-33), and the PRD's architecture needs object storage with scoped access, a relational database, background workers and email (*Service architecture*). Availability target 99.0% monthly, RPO 24 h, RTO 4 h (NFR-15, NFR-16, A-17). The team is small, so managed services beat self-run infrastructure.

**Decision.** Run every environment (dev, staging, production) in AWS **ap-south-1 (Mumbai)**, each in its own AWS account under one organisation:

| Need | Service |
|---|---|
| Containers (`web`, `api`, `research-api`, workers, `link-fetcher`, `routing`) | Amazon ECS on Fargate, images in Amazon ECR |
| Public edge | Amazon CloudFront in front of an Application Load Balancer; AWS WAF on CloudFront, with the ALB accepting only CloudFront (amended by ADR-034) |
| Relational database | Amazon RDS for PostgreSQL (ADR-003) |
| Objects: media, public renditions, research raw files, large artifacts | Amazon S3, separate buckets per data class, SSE-KMS with separate keys for research data (ADR-010) |
| Email (sign-in links, recovery links, opted-in notifications) | Amazon SES (ADR-006, ADR-009) |
| Model inference | OpenAI API, GPT-6 Luna (ADR-025); Bedrock India (ADR-018) remains the alternative |
| Secrets and keys | AWS Secrets Manager, AWS KMS |
| Telemetry | OpenTelemetry collector exporting to Amazon CloudWatch (details in OBSERVABILITY.md, Stage 2b) |

Data at rest stays in ap-south-1. Backup copies go to **ap-south-2 (Hyderabad)** so disaster-recovery copies also stay in India (ADR-021). The infrastructure-as-code tool is chosen in TECH_STACK.md (Stage 2b) with its own ADR.

**Alternatives.**
- *Google Cloud, Mumbai (asia-south1):* Cloud Run and Cloud SQL are simpler to operate, and Gemini runs in-region. Rejected by the product owner in favour of AWS, which pairs with Claude through Bedrock's India profile.
- *Azure, Central India:* fewer in-India model options for the chosen provider. Rejected.
- *A PaaS (Render, Railway, Fly) with a hosted Postgres:* weaker residency guarantees and separate vendors for each need. Rejected.

**Consequences.**
- Easier: one provider for compute, data, email and model inference, with in-India residency for each; IAM roles give each process its own identity (NFR-22).
- Harder: AWS has more moving parts than a PaaS; IaC and least-privilege IAM must be in place from M0.
- Must now (from the AWS phase, ADR-024): request SES production access (accounts start in the sandbox) before cut-over; record it in RUNBOOK.md.

**Verification.** M0 exit: a request goes web → API → worker → database in the staging account, traced, deployed by the pipeline; an infrastructure check confirms every bucket, database and backup copy is in ap-south-1 or ap-south-2.

**Rollback.** Expensive. Containers, PostgreSQL and S3-compatible storage are portable; SES, Bedrock and IAM would be replaced by their equivalents. A move requires a new ADR and product-owner approval.
