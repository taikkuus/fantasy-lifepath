# Release procedure

The stable release is [1.0.0](RELEASE_1_0_0.md). Application SemVer, rules profiles and the save schema are independent.

## Candidate deployment

- [ ] Confirm `main` of `taikkuus/fantasy-lifepath` passes independent CI and the tracked source and generated artifact pass the distribution review.
- [ ] Configure Pages to use GitHub Actions and restrict the `github-pages` deployment environment to `main`. Add an environment reviewer if the repository plan and account setup support it.
- [ ] Dispatch **Fantasy static site** on `main` with **publish** enabled and its full reviewed commit in **revision**. The workflow checks the revision, builds and verifies it, and records its source, file-manifest digest and Pages artifact ID.
- [ ] Confirm the HTTPS site and post-deployment browser tests. Back up a test character and verify same-origin persistence on update and rollback.
- [ ] Ask the owner to complete physical mobile acceptance. [Mobile checklist](MILESTONE_7_4.md#physical-mobile-acceptance)

## Stable v1.0.0

- [ ] Obtain the owner’s acceptance of the hosted candidate and authorization for the stable release.
- [ ] In a reviewed change, set `FANTASY_VERSION=1.0.0` in `Dockerfile.fantasy` and update the changelog and [draft release notes](LAUNCH_DRAFTS.md#stable-github-release-notes). Use the same reviewed functionality.
- [ ] Verify the stable commit and artifact, run the hosted acceptance checks, and record the stable deployment identity and restoration commit.
- [ ] With owner approval, tag the verified source `v1.0.0` and publish the stable GitHub release.
- [ ] Obtain separate approval to post announcements, contact Stellagama or add the project-moved notice. [Drafts](LAUNCH_DRAFTS.md)

[Deployment and rollback](DEPLOYMENT.md) · [Security assessment](SECURITY_REVIEW.md) · [Distribution assessment](LICENSING_REVIEW.md)
