# R2 change and verification

[Pull request #1](https://github.com/sidharthsamanta/ttrp-e2e-s2/pull/1) adds POST /score/csv for a multipart CSV customer list. This lets sales prepare a targeted call list from the existing probabilities. The existing CSV report and POST /score output stay the same. Tests cover valid uploads, unknown customer IDs, the 1 MB limit, and unchanged existing scoring. See also [the R2 reflection](reflections/R2.md).
