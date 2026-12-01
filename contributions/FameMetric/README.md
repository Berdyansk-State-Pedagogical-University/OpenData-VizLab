# Same follower archive, different cutoff

Author: Andrew Rober / FameMetric. Created with Codex assistance.

The chart compares the share held by the first 1,000 accounts with the share held by the top 1% of accounts in three November 2026 archives. The two cutoffs select the same number of accounts on X and Facebook. On Instagram they select 1,000 and 480, respectively, because its archive has 47,921 rows.

| Platform | First 1,000 | Top 1% |
| --- | ---: | ---: |
| Instagram | 41.1% | 31.1% |
| X | 26.1% | 26.1% |
| Facebook | 12.5% | 12.5% |

Ask learners to find the cutoff that holds the number of accounts constant, then the cutoff that holds the percentage constant. Discuss what population each bar describes before comparing across platforms. The denominators are summed follower counts for measured accounts. People can follow several accounts, and source counts can be rounded.

![Two panels show the follower-count shares under the 1,000-account and 1-percent cutoffs.](follower-cutoffs.png)

## Reproduce

Download the [12-row snapshot](https://andrewrober.github.io/which-feed-is-top-heavy/codap/follower-cutoffs.csv). Install Matplotlib, then run:

    python plot_cutoffs.py follower-cutoffs.csv follower-cutoffs.png

The [original data report](https://famemetric.com/en/research/follower-concentration?via=fm-opendata-vizlab) explains how the observations were assembled and links the current export. The chart uses the fixed snapshot above so the table can be reproduced when the report updates.

Code: MIT. Original visualization: CC BY 4.0.
