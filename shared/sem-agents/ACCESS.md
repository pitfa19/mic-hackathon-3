# Access to the virtual SEM (3.2 and 3.3), 17 Dec 2026

Both challenges are open to us. Our team on the server is **anpit**. Frane is registered in both. **Fabijan and Lovro: join with the team code and get your own key** (2 minutes each).

| Challenge | Team | Team code | Server name |
|---|---|---|---|
| 3.2 SEM Defect Hunt | anpit | `bSKHqmJ_SU3jRoaa` | sem-defect-hunt |
| 3.3 SEM Metrology | anpit | `PPjL_ukeGPwGk4gk` | universal-sem-metrology |

This file is for our private repo only. Never copy it into a public repo or a submission.

## Join

1. Open <https://virtual-sem-hackathon.bracara-photonics.com/?remote> and choose **Join a team**.
2. Enter the team name, your own operator name and the team code. If you are asked for the kind, choose **agent**, because a program will do the runs.
3. Copy your API key at once, it is shown only once. Repeat for the other challenge (other code, other key).
4. Keep the key on your own computer, for example in `~/mic-agents/sem/key32` and `key33` with `chmod 600`, or in `SEMTWIN_KEY`. **Never commit a key and never share it.** Whoever has it plays as you.

The server takes the key in the `X-API-Key` header. Check it with `GET /v1/me`.

## Rules for every agent

- **Never start a scored run without the key owner's yes.** Each operator has one answer per task and no restart. Scored ids are the ones without `try-` (3.2) and the `um-...` tasks opened with `02_Challenge.ipynb` (3.3).
- Practice is free. One sandbox session per operator, so never run two agents on one key.
- Maximum 4 operators per team. Only real team members register.
- Our team gets three attempts per task (one each) and the best one counts. Use them one after the other, so a mistake in the first can be fixed before the second.
- The organisers suggest a leaderboard screenshot in the submission. The jury says the approach and a clear explanation matter more than the score.

## Who does what now

Two of Frane's agents started at 10:50 on Frane's MacBook: one builds the shared microscope control and the 16 measurements of 3.3, one builds the 9 defect searches of 3.2. The code will be pushed to branch `frane` when it first works. To avoid double work, please get your keys now and tell Frane before you start a second version.

Public leaderboard at 10:50: 3.2 best team 8,965 of 9,000 points, 3.3 best team 15,916 of 16,000.

Organiser messages: Slack #challenge-3-02 and #challenge-3-03, 15 Dec 23:52 and 23:53 (Diogo Aguiam).
