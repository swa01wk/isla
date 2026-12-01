# ADR-032: Runtimes, package managers and version pinning

Status: Accepted    Date: 2026-12-01
Owner: Tech lead · Decided by the tech lead (Stage 2b)

**Context.** ADR-004 chose Next.js, FastAPI and Python workers but left versions to TECH_STACK.md; ADR-008 asks for the AG-UI SDKs to be pinned to exact versions by the M0 lockfiles; PROCESS.md (*CI/CD*) asks for automated dependency updates and a licence check, each merged through a normal PR. Cursor and CI must build the same thing as a developer's machine. Supply-chain attacks on npm and PyPI were frequent through 2025 and 2026.

**Decision.**
- **Runtimes:** Node.js **26 LTS** for `web`; Python **3.14** for every Python process. Python 3.15 is adopted later through a spec once FastAPI, SQLAlchemy, psycopg and the OTel SDK all support it.
- **Package managers and lockfiles:** **pnpm** with `pnpm-lock.yaml` for the web app; **uv** with `uv.lock` for Python. CI installs with frozen lockfiles (`pnpm install --frozen-lockfile`, `uv sync --frozen`) and fails on drift. Lifecycle scripts of npm dependencies are off by default (pnpm `onlyBuiltDependencies` allow-list).
- **Exact pins:** every direct dependency is pinned to an exact version in the manifest, not a range. The lockfile pins transitive ones. TECH_STACK.md lists the versions chosen for M0; the lockfile is the source of truth after M0.
- **Container images** are pinned by digest (`image@sha256:…`) in `compose.yaml`, Dockerfiles and Terraform task definitions, with the tag kept as a comment.
- **Updates:** Renovate opens grouped PRs weekly, with a minimum release age of 7 days for npm and PyPI packages (security fixes exempt), so a compromised release has time to be caught upstream. Each update merges through a normal PR with CI green; AG-UI SDK and model SDK upgrades are specs, because they re-run recorded streams and evals (ADR-008, ADR-025).
- **Licence and vulnerability checks in CI:** OSV-Scanner on both lockfiles and on image SBOMs; a licence allow-list (MIT, Apache-2.0, BSD, ISC, MPL-2.0, PostgreSQL, ODbL for data). AGPL dependencies are not linked into the application; AGPL servers run as separate containers only if needed (none chosen).

**Alternatives.**
- *npm or Yarn:* pnpm is faster and stricter about undeclared dependencies. *Poetry or pip-tools:* uv is faster and handles Python version pinning too.
- *Ranges with lockfiles only:* the lockfile pins anyway, but exact manifest pins make upgrades explicit in review. Chosen exact.
- *Dependabot:* fine, but Renovate's grouping and minimum release age suit a small team better.

**Consequences.** Developers need Node 26, pnpm, Python 3.14 and uv, or only Docker (`make` targets run everything in containers). Renovate PRs add a small weekly review load.

**Verification.** CI job fails on a lockfile drift, an unpinned image, a dependency younger than the minimum age (outside security exceptions) or a licence outside the allow-list.

**Rollback.** Tooling swap through a spec; manifests are standard.
