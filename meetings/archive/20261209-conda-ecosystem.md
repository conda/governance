---
tags: [meeting-notes]
---
# 2026-12-09 Conda Ecosystem Meeting

[Zoom link](https://zoom.us/j/9138593505?pwd=SWh3dE1IK05LV01Qa0FJZ1ZpMzJLZz09) · [What time is the meeting in my time zone: 5pm](https://dateful.com/convert/utc?t=5pm), [2pm](https://dateful.com/convert/utc?t=2pm)

Various parts of the conda ecosystem gather on a regular basis. This meeting brings together all of these sub-communities for a community wide call.

## Attendees

<!-- Use this syntax:
* Initials: Full Name (@github-username), Affiliation.
* SD: Sam Doe (@samdoe), Company
-->

1. DY: Dan Yeaw (@danyeaw), Anaconda
1. CHL: Cheng H. Lee (@chenghlee), Anaconda, C/SC, CF/C
1. ME: Marco Esters (@marcoesters), Anaconda
1. DJC: Daniel Ching (@carterbox), NVIDIA, CF/C
1. WV: Wolf Vollprecht (@wolfv), prefix.dev, CF/C, C/SC

<!-- Delete sections that do not apply before committing to repo -->
<!-- Every agenda item must use the initials of the person adding the item -->


## Introductions

- [ ] ...

## Announcements

<!-- New releases, upcoming changes, ongoing votes --->

- [x] DY: [Wheels CEP](https://github.com/conda/ceps/pull/145) in now at end of 3 week RFC period
    - Should we continue the RFC period, or should we put it up for a vote?
        - CHL: Okay with putting it up for a vote, though we might need to consider whether we will hit quorum with the end-of-year holidays.
    - How does the proposal handle OS-specific specifiers in wheel requirements metadata?
        - Handled via optional and conditional dependency support added in other CEPs
- [x] WV: Confirmed FOSDEM booth / conda day; end of January
    - Everyone is invited; also everyone can come help at the booth
    - Considering ordering conda, conda-forge booth swag
        - JK, WV: Should work with finance sub-team to see if money can be released
- [x] WV: heads up: some "vulnerabilities" are adressed in (py-)rattler and will get a release soon
- [x] JRG: conda-forge/core, please check Helios with your Github login to vote in a Numfocus-related decision before Dec 15th.

## New agenda items

- [x] CHL: cancelling end-of-year calls
    - JRG, WV: I support this.
    - Will cancel meetings for last two weeks of Dec 2026, first week of Jan 2026

## Deferred to next meeting

- [ ] WV: sigstore attestations for conda-forge
