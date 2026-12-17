# Offline AFM score verification

Karla worker results. Metric is the mean pass rate over seven check classes. Each count gives failures out of checks. All 40 native scans had prior design exposure.

| Scorer | Split | Metric | Prior ordering | Texture, no lag | Texture, own lag | Blur | Blur then noise | Lag | Repeat rank |
|---|---|---|---|---|---|---|---|---|---|
| Prior scorer (fixed baseline) | validation | 0.857 | 0 of 192 | 0 of 32 | 0 of 32 | 0 of 32 | 112 of 112 | 0 of 32 | 0 of 26 |
| Prior scorer (fixed baseline) | holdout | 0.799 | 0 of 288 | 0 of 48 | 0 of 48 | 0 of 48 | 164 of 168 | 0 of 48 | 12 of 28 |
| Candidate, with feedback input | validation | 0.960 | 0 of 192 | 8 of 32 | 1 of 32 | 0 of 32 | 0 of 112 | 0 of 32 | 0 of 26 |
| Candidate, with feedback input | holdout | 0.915 | 0 of 288 | 7 of 48 | 1 of 48 | 0 of 48 | 0 of 168 | 0 of 48 | 12 of 28 |
| Candidate, topography only | validation | 0.960 | 0 of 192 | 8 of 32 | 1 of 32 | 0 of 32 | 0 of 112 | 0 of 32 | 0 of 26 |
| Candidate, topography only | holdout | 0.918 | 0 of 288 | 6 of 48 | 1 of 48 | 0 of 48 | 0 of 168 | 0 of 48 | 12 of 28 |
| Candidate detail part alone | validation | 0.821 | 1 of 192 | 32 of 32 | 8 of 32 | 0 of 32 | 0 of 112 | 0 of 32 | 0 of 26 |
| Candidate detail part alone | holdout | 0.821 | 0 of 288 | 46 of 48 | 14 of 48 | 0 of 48 | 0 of 168 | 0 of 48 | 0 of 28 |
