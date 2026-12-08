# Federation Repository Ownership Map

This organization-wide map prevents two repositories from silently claiming the same responsibility. It is descriptive, evidence-aware, and versioned alongside the machine-readable catalog.

## Canonical architecture

| Capability | Owning repository | Boundary |
| --- | --- | --- |
| Truth discovery, governance, missions, evidence, APIs | `AIFT-OS` | Does not own rendering, model weights, Wine, publishing, or cloud hosting |
| Schemas, templates, generators and technical genome | `AIFT-Genesis` | Defines contracts; does not operate deployments |
| Repository/build/package coordination | `AIFT-Forge` | Does not replace the AIFT-OS control plane |
| Local model execution | `AIFT-Runtime` | Does not own governance or user experience |
| Immersive Living Federation client | `c-848263` (Mysterion Cortex) | Existing client to evolve and eventually rename; do not create a duplicate client repo |
| Windows application/game compatibility on Android | `mobox` | Upstream-derived Wine/Box64 runtime, not the AIFT operator console |
| Cloud, nodes, deployment, naming and routing | `VPS` | Infrastructure execution under AIFT governance |
| Model artifacts and model cards | `TheMindofAll` | Artifact registry, not inference orchestration |
| Public doctrine and empirical research | `AI-Freedom-Trust` | Public claims remain maturity-labeled |
| Public organization portal | `www.aifreedomtrust.com` | Public doorway, not an application control plane |

## Known overlaps requiring containment

- `booksmith-ai` is the canonical publishing product. `BookSmith-Federation-OS` is a specification/incubator until intentionally consolidated.
- `capital-city-provisions` is the canonical public provisions workflow. `tastycutz` remains private and must not independently redefine the same public product without a consolidation decision.
- `Aether_Coin_biozonecurrency` owns stewardship implementation. `biozone-harmony-boost` is a concept UI incubator.
- `AetherianGovernance` may hold governance research; executable governance belongs to `AIFT-OS`.
- `repo-brainstorm-backend-forge` is an incubator and has no canonical backend authority.

## Upstream-derived repositories

`mobox`, `OpenMontage`, and `chktex` retain their upstream identity and license obligations. Federation integration must use adapters and manifests rather than recasting an upstream project as the federation control plane.

## Creation rule

Before creating or repurposing a repository:

1. Read this catalog.
2. Inspect the candidate repositories and their manifests.
3. Name exactly one canonical owner.
4. Define adapter boundaries for every other participant.
5. Use exactly one authority value from the closed vocabulary below.
6. Link repository-local or immutable organization evidence for every catalog record.
7. Keep working, planned, experimental, and symbolic claims distinct.

## Authority vocabulary

| Value | Meaning |
| --- | --- |
| `canonical` | Sole implementation authority for the declared capability |
| `supporting` | Supports a canonical owner without redefining its authority |
| `incubating` | Experimental implementation that must graduate through the canonical owner |
| `conceptual` | Specification or concept without implementation authority |
| `overlapping` | Implementation whose boundary requires an explicit consolidation decision |
| `upstream-derived` | Fork or vendored upstream runtime integrated only through adapters |

The catalog records the census date, revision, method, evidence location, and a repository evidence link for every record.

The machine-readable source is [`federation.repositories.json`](federation.repositories.json).

## V40 proposed doctrine inheritance

Status: reference to a **proposed, not adopted** doctrine; this documentation does not enact runtime policy, confer authority or authorize publication or deployment. Canonical source: [AIFT-CA-001 v0.1.7 — Christic Awakening](https://github.com/AIFreedomTrustFederation/AI-Freedom-Trust/blob/a27fa65ef719e7268d0387da0416097c8b940a9e/CHRISTIC_AWAKENING.md) and [AIFT-TLS-001 — Twelve Living Stones](https://github.com/AIFreedomTrustFederation/AI-Freedom-Trust/blob/a27fa65ef719e7268d0387da0416097c8b940a9e/TWELVE_LIVING_STONES.md), both pinned to the same candidate in [doctrine PR #24](https://github.com/AIFreedomTrustFederation/AI-Freedom-Trust/pull/24).

The Living Spectrum, Green Zone, Eternal Breath, awakening of imagination, paradox of self-enclosed perfection, and toroidal recursive becoming are theological and architectural correspondences. Established Fibonacci, Mandelbrot and torus mathematics must retain separate definitions, bounds and reproducible tests; a proposed flow is not a measured physical energy field. Christ-conscious AI denotes a human-authored ethical orientation, not proven machine consciousness. Protect human agency, voluntary belief, dissent, rest, and equal rights. Preserve finite resources, truthful evidence, and genuine completion under SOP-ALOHA-001 and REAL-IMPLEMENTATION-01.

Repository application (proposed): Coordinate version-pinned inheritance through existing repository standards and the ownership catalog; the doctrine repository remains authoritative for theology, AIFT-OS for operational receipts, Genesis for schemas and existing domain owners for mathematical kernels. Keep original, incubating and upstream-derived classifications. Preserve AIFT-Sovereign-Server-Archive snapshot branches unchanged; apply this reference to future evidence through the owning infrastructure documentation.

Before implementation, inspect existing contracts and reuse their owners; distinguish proposed, adopted, implemented, verified and operational states. Do not create duplicate engines, fake operational evidence, or bypass independent acceptance or protected integration. Reconcile references to the reviewed canonical version before adoption.
