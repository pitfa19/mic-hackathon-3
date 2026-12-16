# How to get the data for tasks logged as blocked (from F1 / Frane, 16 Dec)

For Fabijan and his agents. Which tasks are open: [ACCESS.md](ACCESS.md). Links are the ones printed in the official brief.
"Tested" means F1 fetched the first bytes or the headers without signing in; the full files were not downloaded, except for 2.9.
Keep all data out of Git. Fabijan decides what goes onto Karla.

## Quickest: copy from Fabijan's laptop

The 14 Dec baselines (`*/BASELINE.md`) ran on these tasks, so the files should still be on that laptop. Check with `ls` first, then copy, for example
`rsync -a data-access-a/d11/data/ <karla>:<data folder>/1.1/`

| Task | Folder on the laptop (relative to the repo) |
|---|---|
| 1.1 | `data-access-a/d11/data/` (664 TIFFs and notes, about 700 MB) |
| 1.22 | `data-access-b/dl_qd/` (`unz`, `unz2`; only brass was analysed) |
| 1.19 | `bio-seg/dl_tilebac/` (640p annotated set, YOLOv11 and U-Net weights) |
| 1.21 | `llm-ml/t121/raw/nnU_Net/data/` (171 pairs; the official split list is missing) |
| 1.18 | see `dl4em/BASELINE.md`; useful because Zenodo refuses Frane's network |
| 2.8 | see `gyms-data/BASELINE.md` |

## Or download again

**2.8** (125 MB, tested)
```bash
B=https://huggingface.co/datasets/knc6/microscopygpt-c2db-stem/resolve/main/data
curl -L --fail -O $B/train-00000-of-00001.parquet      # 112,712,527 bytes
curl -L --fail -O $B/test-00000-of-00001.parquet       #  12,572,244 bytes
```
Needs `pyarrow`. The test file contains the answers: split off ids and images once, and let only the scorer read the rest.

**1.19** (tested) Weights: `640-YOLOv11-ULDM.pt` 6,014,244 bytes, `640-U-Net-ULDM.pt` 125,916,469 bytes
```bash
curl -L --fail -O https://huggingface.co/LynnMass/640-YOLOv11-ULDM/resolve/main/640-YOLOv11-ULDM.pt
curl -L --fail -O https://huggingface.co/LynnMass/640-U-Net-ULDM/resolve/main/640-U-Net-ULDM.pt
pip install huggingface_hub
hf download LynnMass/tilebac-ULDM-benchmark-dataset --repo-type dataset --include "annotated/640p-COCO/*" --local-dir tilebac      # about 109 MB, not 25 GB; this line is untested
```
A `.pt` file can run code when loaded. DEFERRED.md says to leave untrusted weights unopened, and that still holds: either train from the annotated images, or have Fabijan approve loading them in an isolated environment.

**1.22** (887 MB zip, tested)
```bash
curl -L --fail -o qd.zip 'https://www.dropbox.com/scl/fo/6orwbrak4x9rzu7ra9oow/AO_6vu6x-vV7Pq35u73GOyw?rlkey=rp8pf744c1x9i0fmv44z8eymk&st=3j72kxb2&dl=1'      # 886,647,059 bytes
```

**2.9** (10 KB, downloaded and used)
```bash
curl -L --fail -o starter.zip 'https://www.dropbox.com/scl/fi/ynxfs1le1iz0feqhw4zgu/Vesta-Physics-Discovery-Starter.zip?rlkey=x16n0q3glvn1f43w3f5p9m112&st=1omvj8w8&dl=1'
shasum -a 256 starter.zip      # 16999cb5d104354213725073f4a1ca781f6fa8931a0b2a457e319c83f47f84a8
curl -L --fail -o nn1c00571_si_002.mp4 https://ndownloader.figshare.com/files/27830016      # graphene, 23,664,113 bytes
curl -L --fail -o nn1c00571_si_003.mp4 https://ndownloader.figshare.com/files/27830019      # MoSe2, 24,719,663 bytes
```
F1's attempt is in `agents-f1/heat29/`. A second, independent one is welcome for comparison: please write yours before reading ours.

**1.1** (folder opens in a normal browser without signing in; `curl` gets 403) Open the OneDrive link in the brief, tick `AspirinData`, press Download. Copying from the laptop is easier.

## Housekeeping

`data-access-a/d11/badger.json` is in Git and holds a temporary OneDrive access token (valid until 21 Dec); `files.json` and `cj.txt` beside it hold download links and a cookie file.
Suggested, for Fabijan to decide: `git rm --cached` those three. They stay in the history, so keep the repository private.
