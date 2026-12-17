---
tags: [meeting-notes]
---
# 2026-12-16 Conda Ecosystem Meeting

[Zoom link](https://zoom.us/j/9138593505?pwd=SWh3dE1IK05LV01Qa0FJZ1ZpMzJLZz09) · [What time is the meeting in my time zone: 5pm](https://dateful.com/convert/utc?t=5pm), [2pm](https://dateful.com/convert/utc?t=2pm)

Various parts of the conda ecosystem gather on a regular basis. This meeting brings together all of these sub-communities for a community wide call.

## Attendees

1. DY: Dan Yeaw (@danyeaw), Anaconda
2. WV: Wolf Vollprecht @wolfv, prefix.dev, 
3. TH: Travis Hathaway @travishathaway, Anaconda
4. LC: Lucas Colley (@lucascolley), prefix.dev
5. JRG: Jaime RGP (@jaimergp), Quansight
6. LH: Ludovic Henry (@luhenry), Qualcomm
7. CL: Cheng Lee (@chenghlee), Anaconda
8. Parth

## Announcements

<!-- New releases, upcoming changes, ongoing votes --->

- [X] Taking a break for the rest of the year. We'll resume our community calls on Jan 13th 2027.

## From previous meetings

- [X] DY: Wheels CEP time to start a vote?
- [X] LC: Virtual Detector CEP? https://github.com/conda/ceps/pull/191
    - [x] TH: Issue for tracking review by the conda-maintainer's team https://github.com/conda/conda/issues/16952

## New agenda items

- [x] WV / JRG: NumFOCUS discussions and next steps
    - [x] Joining LF, making our own foundation or PSF?
    - [x] Rebranding conda-forge? Suggest names for a hypothetical joint conda + conda-forge organization?
- [X] WV: sigstore in conda-forge and additional security work
    - Create a new Zulip channel and make sigstore friends group.
    - Start issue as well to make the call open for other participants
- [X] LC: Pixi for staged-recipes CI — can we unblock? https://github.com/conda-forge/staged-recipes/pull/33007
    - JRG: Will send you a calendar invite
- [x] JRG: Multi-feedstock maintenance teams: plan and implementation are ready. See https://github.com/conda-forge/conda-forge.github.io/issues/2940.
- [x] LC: I'm investigating Python cross-compilation without `crossenv` / `cross-python`
    - https://github.com/conda-forge/cross-python-feedstock
    - https://peps.python.org/pep-0739/
