# Governance changelog

Notable changes to the conda governance documents, newest first.

> [!NOTE]
> Until the reorganisation in [#487](https://github.com/conda/governance/pull/487),
> all governance lived in the root `README.md`.

Changes that only update the lists of Steering Council or emeritus members are not included.
PRs before 2024 were opened in `conda-incubator/governance`, which was later transferred to `conda/governance`.

## 2026

- **Reorganisation** ([#487](https://github.com/conda/governance/pull/487)): moved the governance
  documentation from the root `README.md` into `governance/governance.md`,
  `governance/steering-council/charter.md` and `governance/project-team/charter.md`. No policy changes.
- The Steering Council and emeritus member tables in the README are now generated from `teams/*.yml`
  ([#377](https://github.com/conda/governance/pull/377)).
- Added Quick Links to the graduation request ([#374](https://github.com/conda/governance/pull/374))
  and incubation request ([#354](https://github.com/conda/governance/pull/354)) issue templates.

## 2025

- Fixed the vote-fraction rule: only `yes` and `no` votes count towards whether a vote passes,
  abstentions don't ([#244](https://github.com/conda/governance/pull/244)).
- Added a Quick Links section with the new sub-team/project team request form
  ([#220](https://github.com/conda/governance/pull/220)).

## 2024

- Updated links and team handles after the repository moved from `conda-incubator` to `conda`
  ([#153](https://github.com/conda/governance/pull/153)).

## 2023

- Voting deadlines use [Anywhere on Earth (AoE)](https://en.wikipedia.org/wiki/Anywhere_on_Earth)
  ([#82](https://github.com/conda/governance/pull/82)).
- Updated the vote call templates: members vote by commenting `yes`, `no` or `abstain` instead of
  approving or requesting changes on a PR ([#82](https://github.com/conda/governance/pull/82)).

## 2022

- Formatting and linking improvements, and removed the manual table of contents
  ([#79](https://github.com/conda/governance/pull/79)).
- Renamed the "Attic" maintenance status to "Archive". Archived projects move to the `conda-archive`
  organization, which is now part of the conda Organization ([#57](https://github.com/conda/governance/pull/57)).
- **Governance finalization** ([#51](https://github.com/conda/governance/pull/51)), the main policy update:
  - Steering Council has a minimum size of 9. Below it, the only Council business allowed is votes to restore the minimum.
  - Added Provisional Steering Council members for organizations investing in the conda ecosystem.
    They can be at most 1/3 of the Council, can be removed by vote, and organizations can appeal.
  - Added shared funding restrictions and funding documentation for Steering Council members.
  - Votes need a minimum quorum of 5 members (or the full Council, if smaller).
  - Added sections on trademarks, project requirements (including a permissive open source license),
    and Community Project Teams being open to qualified new members.
  - New voting items: nominate or remove a Provisional member, resolve overlapping funding,
    Project Team membership appeal, remove a Project Team member, and all other items.
  - Removed the "Graduate a Specification Project" voting item and the ratification section.
- Switched to Markdown headers so sections can be linked ([#48](https://github.com/conda/governance/pull/48)).
- **Clarifications** ([#42](https://github.com/conda/governance/pull/42)):
  - Renamed teams: "core" became the **Steering Council**, "maintainers" became **Project Teams**,
    and "emeritus-core" became **Emeritus Steering**.
  - Clarified 50% votes: at least half of the members must vote, and more than half of the votes must be `yes`.
  - Added minimal voting policies for Community Project Teams.
- Moved the Code of Conduct to `CODE_OF_CONDUCT.md`, based on the NumFOCUS template, plus typo and
  formatting fixes ([#40](https://github.com/conda/governance/pull/40)).

## 2020

- **0.0.2** (2020-08-04): defined abstentions (they must be explicit, count towards quorum, and are
  excluded when deciding if a vote passes), added voting examples, renamed "Graduate a Software
  Project" to "Incorporate a Software Project into the main `conda` Organization", and required a
  vote before submitting grant proposals.
- **0.0.1** (2020-07-28): first version, written by [Anthony Scopatz](https://github.com/scopatz), [CJ Wright](https://github.com/CJ-Wright), [Matthew R. Becker](https://github.com/beckermr), [Uwe Korn](https://github.com/xhochy), and [Eric Dill](https://github.com/ericdill).
