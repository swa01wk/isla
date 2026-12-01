# ADR-031: Local object storage with SeaweedFS instead of MinIO

Status: Accepted    Date: 2026-12-01
Owner: Tech lead · Decided by the tech lead (Stage 2b). Amends [ADR-024](ADR-024-local-first-mvp-aws-target.md) (Phase L object storage); Phase A is unchanged (S3).

**Context.** ADR-024 runs the local stack with MinIO for the S3 API. While pinning versions for TECH_STACK.md we found that MinIO's community edition is no longer a usable dependency: it stopped publishing container images and binaries in October 2025, moved to maintenance mode in December 2025, and its repository was archived in 2026; the `minio/minio` images no longer pull from Docker Hub. A pinned tag would either fail to pull or freeze a server with known unpatched issues. ADR-024's parity rule requires object storage through the S3 API, so any S3-compatible server works.

**Decision.**
- Phase L uses **SeaweedFS** (`chrislusf/seaweedfs`, single container, `server -s3`) as the S3-compatible store, pinned by image digest (ADR-032). The four buckets from ADR-002 (`media-private`, `media-public`, `research-raw`, `artifacts`) are created by `make seed`.
- The application keeps talking to `S3_ENDPOINT_URL` through boto3; nothing in the code names the server.
- The S3 features the app relies on are tested against both SeaweedFS (CI, Compose) and real S3 (cut-over suite): presigned PUT and GET, object metadata, delete, and the per-bucket access split. Lifecycle rules and SSE-KMS are AWS-only and are tested only in Phase A; locally the retention job deletes objects itself (ADR-021).

**Alternatives.**
- *Building MinIO from source or using a third-party MinIO image:* we would own the supply chain of an archived server. Rejected.
- *Garage:* small and maintained, but it needs a layout step and per-key bucket grants before first use, which makes `make up` slower to bootstrap. Close second.
- *LocalStack S3:* convenient, but it now needs an account token even for the free tier. Rejected.
- *A directory on disk with a fake S3 client:* skips presigned URLs, which the upload flow depends on (R-04). Rejected.

**Consequences.** One more image to pin and refresh through Renovate; the Compose file gets a bucket-init step.

**Verification.** M0: `make up && make seed` creates the four buckets; the media upload E2E test passes with a presigned PUT from the browser; the cut-over suite passes the same test against S3.

**Rollback.** Swap the Compose service for Garage or another S3-compatible server; the code does not change.
