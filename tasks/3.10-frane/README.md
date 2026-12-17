# 3.10 · Detect probe wear during scanning

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L743-L761) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**In progress** · [Frane](../../team/FRANE.md) · P1 · high effort · Preliminary

Detect tip degradation from incoming scan lines while limiting false alarms.

[Baseline](../../tasks/3.10-frane/baseline) · [Solutions](../../tasks/3.10-frane/solutions) · [Research](../../tasks/3.10-frane/research) · [active-b notes](../../shared/active-b/BASELINE.md)

**Local evidence** · Simulated damage only. Scored once on the 50 public validation scans: 35 of 40 caught (organisers' baseline 16), mean delay 74.5 lines (baseline 283.2), median 3; 1 of 10 clean scans alarmed.

Both alarms among the 40 public clean scans are on outside images (2 of 6; none on 34 analytic surfaces). Real DNA training scans: 3 of 8 caught. After the final result, on new simulated scans: median delay 3 lines for an abrupt onset, 18.5 for a 10-line onset and 42 for a 50-line onset; one 2 nm glitch line alarms 64 of 120 clean scans. 20 validation scans were used in older work; one checkpoint was picked from several. Earlier records, kept: The original detector triggered on one of six clean scans. The best zero-alarm variants detected just one event. Thirty clean calibration scans cannot establish a 5% risk bound at 95% confidence. Grating median delay fell from 78 lines to one. The two false alarms among nine clean fiber scans still prevent promotion. Independent local replay (synthetic diagnostic). The mean penalty fell from 290.75 to 142 lines. The detector missed all four double tips and raised one false alarm in 60 clean scans. Independent synthetic check. Spacing detected all four double tips on each panel. Seven false alarms among 60 clean scans on replay gave a 20.80% upper confidence bound, above the 5% requirement. Independent synthetic check. Both split and spacing detected all four double tips. Split triggered six false alarms on 60 clean scans versus zero for spacing. The one-sided 95% upper risk bounds were 18.79% and 4.87% respectively, against a 5% limit. One premature call accounted for 733 of the 815 penalty lines for split. Independent synthetic check. Joint detection had zero false alarms in 60 clean scans, with a one-sided 95% upper limit of 4.87%. All methods missed the same weak double tip. The median penalty was 19 lines for joint versus five for split. Independent synthetic replay. Persistent detection found all eight weak double tips with zero false alarms on 60 clean scans. It missed three of four gradual events. Split detected all four. Synthetic replay. Persistence detected seven of eight doubles with no false calls on 60 clean scans. An alarm 17 lines before onset disqualified it independently of provisional spacing results. Review 119 found zero clean alarms in 60 scans. Both methods missed one double and the median penalty rose from five to nine lines.

Last review [33](../../archive/swarm/karla-reports/reviews/33.md) · negative.

## Scoring

Minimize mean and median lines after onset. Early or missed alarms pay the remaining lines. Clean-scan false alarms must stay at or below 5%.

## Data and access

Public Auburn training and validation scans plus new simulated scans. The 1.7 GB package stays outside the repo. Grading images stay excluded.

## Reproduction

In tasks/3.10-frane/solutions/frane run python3 reproduce.py (seconds, saved results only) and python3 -m unittest discover -s tests. Never rerun the final validation scoring.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 3.10 /absolute/new/folder`. External inputs are separate.

## Next tests after restart

1. Ask the organisers whether training on their simulator is allowed and whether mean or median delay decides.
2. Train against glitch lines and slow onsets, then test on new simulated scans only.
3. Test on real clean scans with spikes and on real tip damage, since the validation scans are used up.

## Delivery requirements

Supply an online detector, delay and false-alarm results, plus secondary geometry and degradation-type outputs.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
