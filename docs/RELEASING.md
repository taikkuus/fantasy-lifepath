# Release procedure

The stable release is [1.0.0](RELEASE_1_0_0.md). Application SemVer, rules profiles and the save schema are independent.

## Candidate deployment

- [ ] Confirm `main` of `taikkuus/fantasy-lifepath` passes independent CI and the tracked source and generated artifact pass the distribution review.
- [ ] Configure Pages to use GitHub Actions and restrict the `github-pages` deployment environment to `main`. Add an environment reviewer if the repository plan and account setup support it.
- [ ] Dispatch **Fantasy static site** on `main` with **publish** enabled and its full reviewed commit in **revision**. The workflow checks the revision, builds and verifies it, and records its source, file-manifest digest and Pages artifact ID.
- [ ] Confirm the HTTPS site and post-deployment browser tests. Back up a test character and verify same-origin persistence on update and rollback.
- [ ] Ask the owner to complete physical mobile acceptance. [Mobile checklist](MILESTONE_7_4.md#physical-mobile-acceptance)

## Stable releases

- Record owner acceptance and release authorization for the candidate.
- Set `FANTASY_VERSION` in `Dockerfile.fantasy`, update the changelog and prepare release notes. Compare the emitted artifact with the accepted candidate.
- Verify the source and artifact and run the hosted acceptance checks. Record the deployment digest and previous revision.
- Create an annotated version tag on the verified commit. Publish the GitHub release from that tag with the approved notes.
- Obtain separate approval for community posts and publisher contact.

[Release 1.0.0](MILESTONE_7_4.md) · [Deployment and rollback](DEPLOYMENT.md) · [Security assessment](SECURITY_REVIEW.md) · [Distribution assessment](LICENSING_REVIEW.md)
