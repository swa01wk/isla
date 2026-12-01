# ADR-034: A lean AWS shape for the pilot: Graviton, one WAF at CloudFront with the ALB locked to it, staging without NAT, GuardDuty on

Status: Accepted    Date: 2026-12-01
Owner: Tech lead · **Decided by the tech lead on the product owner's delegation of 2026-12-01** ("take the right call" on the Stage 2b budget question). Amends [ADR-002](ADR-002-cloud-aws-mumbai.md) (WAF placement); changes no region, service or data-residency decision.

**Context.** TECH_STACK.md (Stage 2b) estimated Phase A at about $535 a month as ADR-002 describes it, or about $400 with four cost levers. The product owner asked for the right call. Constraints that do not move: separate service identities per process, so tasks cannot be merged (NFR-22); 99.0% monthly availability (ADR-028); data at rest in India (ADR-002); DPDP's reasonable security safeguards (SECURITY.md).

**Decision.**
- **Graviton (ARM) for every Fargate task except `routing`.** Python and Node images are built for `linux/arm64`; about 20% cheaper. OSRM stays `linux/amd64` until its published image is confirmed for arm64.
- **One WAF web ACL, on CloudFront only**, with AWS managed rule groups (common, known bad inputs, IP reputation) and rate-based rules. The ALB accepts traffic only from CloudFront: its security group allows only the CloudFront origin-facing managed prefix list, and a listener rule requires a secret origin header (rotated with the other secrets, SECURITY.md). So nothing reaches the ALB without passing the WAF, and a second ACL adds nothing.
- **Staging without a NAT gateway.** Staging tasks run in public subnets with public IPs; their security groups allow no inbound traffic except from the ALB. Production keeps private subnets and one NAT gateway, so production tasks are never directly addressable.
- **Staging is scaled to zero** outside 09:00–19:00 IST on weekdays, as estimated.
- **Amazon GuardDuty on in production** (about $5 a month): threat detection over CloudTrail, VPC flow and DNS logs is part of reasonable security safeguards and costs little at pilot scale.
- **No Savings Plan yet.** A one-year Compute Savings Plan is a commitment that cannot be undone; buy it after the first month in Phase A, once the task shape has held, for about a further 20% off compute.

**Resulting estimate:** about $455 a month (production ≈ $319, staging ≈ $119, dev ≈ $2, model ≈ $12, GitHub ≈ $4), about $420 after the Savings Plan. TECH_STACK.md holds the breakdown.

**Alternatives.**
- *As ADR-002 wrote it (≈ $535):* a second WAF on the ALB protects nothing once the ALB only accepts CloudFront, and a staging NAT gateway buys nothing for synthetic data.
- *The full $400 set now:* gets there by committing to a Savings Plan before the shape is known, and leaves GuardDuty off. Rejected for now.
- *Merging small workers into fewer tasks:* breaks NFR-22. Rejected.

**Consequences.** CI builds multi-architecture images; the origin header is one more secret; staging tasks have public IPs, so their security groups are part of the Terraform policy checks.

**Verification.** At cut-over: a request straight to the ALB's DNS name is refused; a request through CloudFront succeeds and is visible in WAF logs; staging security groups have no inbound rule except from the ALB; GuardDuty is enabled in production; the Pricing Calculator estimate is recorded in RUNBOOK A1.

**Rollback.** Each part is Terraform configuration: add an ALB ACL, a staging NAT gateway or x86 tasks back without code changes.
