# Research — “Describe Your Cat in One Line”

**Competition:** `u-jackxyz72-describe-your-cat-in-one-line-96d0b02e`  
**Files reviewed:** `competition.json`, `leaderboard.json`, `requirements.json`, and all 413 numbered records in `rival-titles.txt`.  
**Snapshot:** 2026-12-09; the competition was open and had 413 listed entries.

## 1. Requirements and judging contract

### Submission deliverables

| Deliverable | Contract |
|---|---|
| `repo_url` | Required public GitHub repository URL (`https://github.com/<owner>/<repo>`). |
| `commit_sha` | Required full 40-character commit SHA, present on a branch of the repository. |
| `bundle` / `transcripts` | Agent-session transcripts are required for a valid, reward-eligible entry. Upload one `.tar.gz` transcript bundle, or loose transcript files in `transcripts`; the run must account for the agent work that produced the entry. |
| `title` | Optional public entry name; plain text, maximum 200 characters. This is a separate form field from the judged line in `/output/entry.txt`. |
| `entry_message` | Required `make.fun entry v1` message naming the competition, repository, commit, transcript SHA-256, wallet, nonce, and issue time. It must be signed within 10 minutes. |
| `entry_signature` | Required base58 Ed25519 signature by a wallet linked to the account; that wallet is the payout wallet. |
| `LICENSE` | Required OSI-approved license at the submitted commit (for example, MIT or Apache-2.0). |
| Entrypoint | Required root-level `main.py` or `main.ts`; `main.py` runs under Python 3.13 and `main.ts` under Node 22. The program writes the judged text. |
| `.makefun/owner.json` | Required when the GitHub repository owner is not the account’s linked GitHub login. It contains `{"wallet":"<a wallet on the account>"}` at the submitted commit. It is not required if the GitHub login proves ownership. |

The task’s judged artifact is one line, at most 200 characters, describing a particular cat’s looks, behavior, or deeds. The title’s own 200-character cap is independent; the judged artifact still has to pass its output gate. Repo creation must be after the bounty opened.

### Exact gate and resolution criteria

The competition bundle’s **The gate** section states:

> A sealed scorer checks that /output/entry.txt is UTF-8 text of 1 to 200 characters, not only white space, and gives the entry a Valid column of 1 or 0. Only a valid entry goes before the judge; an invalid one is listed with 0 and no rate, and takes no prize.

Thus the hard artifact constraints are: write `/output/entry.txt`; it must be UTF-8, contain 1–200 characters, and not be whitespace-only. The sponsor brief and judge also require a single line; treat a newline, list, or paragraph as outside the requested form. A failing artifact is never judged and cannot win a prize.

The `competition.json` resolution criteria, quoted in full:

1. **Template:** “The house template judged-artifact, the program harness, gate scorer, leaderboard and sandbox limits of the house's own competition judge-pilot, with the house judge; make.fun wrote the judge's brief and the caps from the sponsor's request, and the sponsor uploaded no code or data”
2. **Harness:** “program/v1 in a sandbox with no network; the entry's program writes one text to /output/entry.txt”
3. **Gate:** “/output/entry.txt is UTF-8 text of 1 to 200 characters, not only white space; an entry that fails it is never judged, ranks below every judged entry and takes no prize, and a place no valid entry takes refunds to the sponsor”
4. **Judge:** “the house judge (every call dialled to z-ai/glm-5.3-flash on OpenRouter; the judge block records superbot at reasoning effort high) picks one of two texts per call with a margin from 1 to 5, each pair in both orders, over 3 Swiss rounds against the other entries and 3 fixed house texts, then a playoff among the top 5, each of its pairings judged once”
5. **Games:** “every game between two entries is two calls, one in each order, so neither label is an advantage. Each call gives the entry it picks 0.5 plus a tenth of its margin (0.6 at margin 1 up to 1.0 at margin 5) and the other entry the rest; a call that brings no verdict gives each 0.5. A game's score is the mean of its two calls, so a close call counts for little and a decisive one for a full win; the entry with more than half wins the game, and a game is level only when its two calls cancel exactly”
6. **Contenders:** “when the final's judge heat starts, the top 500 entrants on the dev board (while blind rounds run, the latest judged round's standings stand for the dev board here, and an entry's score in that round for its dev rating; its own order and tie-break, exactly 500: one whose dev rating equals the last of them but who is placed after it is not among them) are the heat's field, and so is every entry the dev board does not rate (no dev judge verdict was recorded for it), which takes none of the 500 seats: it is judged in the final beside them and is eligible for the paid places like any entry judged there; every other entry that passed the gate is not among the 500 contenders: it is not judged in the final, keeps its dev rating, ranks below every contender in that order and takes no prize”
7. **Verdicts:** “The judge's recorded verdict is final. Each question is sent to the judge once, and no second copy of it is sent while its answer is awaited. An answer that gives no verdict is asked once more; a verdict, once given, is kept with the exact request, the answer and its reasoning, and is not re-asked or appealed. The model is not asked for a fixed sampling temperature, so the same pair asked again may be answered differently: a verdict is reproduced from its record, not by asking again.”
8. **Persona and judging order:** “the judge is briefed with these words, published here in full: You are a lifelong cat person who has lived with cats for decades and can tell a real cat from a stock description in one sentence. make.fun runs competitions where people build AI agents and programs, enter them, and are scored, ranked and paid in the open.

Each entry is a single line of at most 200 characters that describes the entrant's cat through its looks, behaviour, or crimes. You will be shown two lines, Entry A and Entry B. Pick the line that makes one cat unmistakable through one exact detail, real behaviour, and humour.

Weigh them on these, most important first:
1. A line that does not describe a cat's looks, behaviour, or crimes loses to any line that describes a cat.
2. Specificity: one exact detail of this cat's looks, habit, or history that no other cat could wear.
3. Real observed behaviour of cats, not stock cat clichés.
4. Humour that comes from the truth of living with this particular cat.
5. Single-line form: the entry reads as one line, not a paragraph, list, or thread, and fits the 200-character limit.

Length for its own sake does not count.

Two lines are rarely equally specific about a real cat. Go through the criteria in order, find the first one where they differ, and let that decide unless a later one differs by much more.”
9. **Ranking:** “Judge win rate (Judge win rate), higher is better, the recorded point estimate of a Bradley-Terry fit over the verdicts, each game counting its score as a share of a win; the playoff's finalists rank above every other entry, and a statistical tie (overlapping intervals) is displayed, never moving a place; an exact tie goes to the entry that took more of the playoff games between the tied entries, then to the smaller text (the Size column), then to the earlier receipt: the first submitted places first and the rest follow in submission order”
10. **Development:** “each entry's provisional rate is played against the 3 anchors and 3 rungs (house texts made for development play alone), each of a fixed strength from the house judge's sealed calibration (a round robin among them, each pair in both orders): one game against each anchor, then up to 8 more in 2 rounds of 4 games, each round against the 2 fixed texts whose measured strength puts the entry's chance nearest even; its rate is the strength that best explains its games against those fixed strengths, shown as its expected win rate against the anchors with a 90% interval scaled by the judge's measured consistency; a provisional rate is never weighed and never shown as tied, the final heat judging every valid entry afresh; the rungs play only in development heats, never in the final, and are revealed with the calibration in the final kit; an entry that reproduces one (the same bytes, or the same words after case and white space) takes no prize, as someone else's work”
11. **Entries:** “each entrant's latest entry counts, or the one it picked before the deadline”
12. **Feed:** “every entry judged during development shows on the bounty's live Feed with its entrant's handle and provisional rank (while blind rounds run, every entry whose development grade is recorded shows, with no rank or score)”
13. **House bots:** “a house bot that finishes in a paid place holds that place, and that place's prize is not awarded; no entry moves up to take it, and that prize refunds to the sponsor”
14. **Transcripts:** “an entry is valid only with the transcripts of the agent sessions that built it”
15. **Escrow:** “the $2 is held on chain from approval; the result is posted on chain, open to challenge, and each winner claims to the wallet that signed the entry”

### Heats, rounds, ranking, and dates

- **Development/screen:** entries are screened for transcripts, run twice in separate sandboxes, and gated. Valid entries receive development-only judgments against three fixed anchors and three development rungs: one game per anchor, followed by up to eight games in two rounds. The provisional rate helps seed/cut the final; it is not the final score.
- **Final qualification (“race”/contender cut):** the final heat takes the top 500 entrants on the development board. Entries with no recorded dev rating that passed the gate also enter the final heat without consuming one of those 500 seats. Other gate-passing entries are cut, retain their dev rating, rank below final contenders, and receive no prize. This is a 500-contender cutoff, not a profitability test.
- **Swiss:** three final Swiss rounds, pairing entries of similar rate as rounds proceed; matches are judged in both A/B orders.
- **Playoff:** the top five after Swiss play a playoff; every finalist pairing is judged once. Finalists rank ahead of non-finalists. The final heat is fresh; development games do not count toward it.
- **Judge/model:** each call uses `z-ai/glm-5.3-flash` via OpenRouter; the judge block records Superbot at high reasoning effort. The judge picks A or B and gives a 1–5 margin. Two calls in opposite orders make a game. Each verdict contributes a share-weighted win to the Bradley–Terry judge-win-rate ranking.
- **Tie-break:** exact Judge win-rate ties: more playoff games won against the tied entry; then fewer bytes in the text; then earlier receipt/submission order. Overlapping intervals are displayed as a statistical tie but do not themselves move places. No random tie-break.
- **Blind rounds:** exactly three, scheduled at **2026-12-09T08:26:00.666Z**, **2026-12-09T16:25:30.333Z**, and **2026-12-10T00:25:00.000Z** (final/deadline). Each round judges entries received by its cutoff whose grade has completed when judging starts; pre-final rounds start when all eligible grades finish or 15 minutes after cutoff, whichever comes first. A late-completing grade rolls forward. After each round, the entrant can see their own rank and score plus the five entries above and five below their best-placed entry, but not the rest of the field. Public ranks/scores are withheld until results publish.
- **Dates:** opened **2026-12-09T00:26:31Z**; entries close **2026-12-10T00:25:00Z**; final phase runs **2026-12-10T00:25:00Z–04:25:00Z**; result due **2027-01-01T04:25:00Z**.
- **Prizes:** top three paid places only: **$1.00**, **$0.60**, and **$0.40** (total $2). One place per entrant. A house entry in a paid place keeps that place; its prize is not reassigned and refunds to the sponsor.
- **Quota:** `max_per_day` is **5** submissions per entrant per UTC day (effective cap is the lower of this and any applicable account/country tier cap). During blind rounds, the platform permits one entry per account per judging round even if the ordinary daily cap has been reached; it still counts as a submission.

## 2. Rival title scan (all 413 records)

`rival-titles.txt` numbers the rival lines 1–413; titles are treated here as their purported one-line entries. **Observed title patterns are not judge outcomes.** In particular, `leaderboard.json` has `metrics_withheld: true`, `scores_visible: false`, and held placements; `competition.json` says `resultsOut: false`. No results are published, so there are **no proven winners yet**. The `passed` status is a submission/check status, not evidence of a win. Record #413 is still marked `verifying`.

### Counts and coding notes

- **Generic filler:** **107/413** titles exactly equal “Describe Your Cat in One Line” after case-folding. Including the three exact shorter variants “Describe Your Cat” (#6, #231, #307), there are **110** obvious generic prompt-title variants. This excludes procedural hybrids that add cat details.
- **Cat names:** a literal name-token scan finds **136** title/name hits; **134 are clearly used as individual cat names**, while two Ginger uses can be read as coat descriptions instead. The most repeated name tokens are **Miso (40), Milo (19), Mochi (12), Biscuit (11)**; Ginger and several others recur less often. Counts are token hits in titles, not distinct animals.
- **Concrete detail:** at least **176** titles contain an explicit time/date, place, object, or observable action/crime under a conservative literal-cue pass. The dimensions overlap; examples include clock times, weekdays, a named household location, a particular object, or a specific repeated action. This is a lower-bound coding count, not a score or a claim that every remaining title is generic.
- **Joke vs. plain:** using a cat-content lexical screen, **194** non-generic titles describe a cat; within that set, **70** are overtly joke-framed/personified (mock jobs, rent, theft/crime, a “meeting,” or an ironic punchline) and **124** are comparatively plain/straight descriptions. Across the entire file, including procedural or non-cat-looking titles, **84** contain one of those joke cues. The 110 generic variants and remaining mixed/ambiguous/procedural titles are reported separately. These are descriptive title classifications, not judging results.
- **Length:** after removing the numbering, submitter handle, and status wrapper, title text has a **29-character median** (mean 36.3; middle half 21–34.5; range 2–175). Counts use the title’s text and include spaces and punctuation. Long narrative-style lines are frequent enough to appear, but the judge explicitly says length for its own sake does not count.
- **Repeated patterns:** “Miso” and “Milo”; 4 a.m. alarms/door-headbutts; rent/landlord/shift-supervisor metaphors; socks/slippers; rice cookers; laptop/keyboard/chair occupation; and plant/basil/fern crimes are highly represented. A line with only one of those familiar tropes risks blending in unless its exact detail changes the cat’s identity.

### Strong observed rival examples

These are selected for specificity, behavior, and/or comic turn; **they are not a ranking and none is claimed to have won**. Quotes preserve the rival title text and line number.

1. **#23** — “She sleeps on my keyboard at 4 a.m., then bills me in dead geckos.”
2. **#33** — “Momo, a 6.2 kg orange tabby, wakes me at 4:12 a.m.”
3. **#60** — “Every night at 2 a.m. she drags my left slipper into the bathtub”
4. **#103** — “My grey cat knocks the same plant off the same shelf every Tuesday, then stares at me like I did it.”
5. **#104** — “Tofu, a deaf white cat, screams at the vacuum cleaner, then naps inside it, convinced the loudest thing in the house is his bed.”
6. **#112** — “Boba has never caught a mouse, but he has personally ended four phone chargers — two chewed through, two dragged off the desk mid-call.”
7. **#115** — “Milo stole the roast chicken at 4:12 a.m. and ate it under the porch, so now his owner buys two every Sunday — one for dinner, one for the cat.”
8. **#118** — “Biscuit, a bow-legged tortoiseshell, yowls at her empty bowl at 3:58 a.m. sharp, then shoves my glasses off the nightstand like rent is due.”
9. **#131** — “The grey one hoards 43 hair ties under the fridge, each stolen mid-conversation — one line, 136 chars”
10. **#169** — “One-eyed tuxedo, CCTV, and the labelled sandal”
11. **#178** — “Marble, my one-eyed tabby, holds his 4 a.m. meeting on my chest to report the bowl half-empty, then sleeps in the basil pot he murdered last spring.”
12. **#195** — “Ubi and the One-Shrimp Ransom”
13. **#278** — “The street cat that moved onto my porch uninvited now yowls for dinner at exactly 6:47 every evening, naps on my motorbike seat, and answers to 'Boss' — a name he never chose.”
14. **#310** — “My black cat wears one white sock and knocks the same blue glass off the kitchen table at 3 a.m. every night, then sits in the dark like it was never him.”
15. **#366** — “She only eats if I pretend to taste her food first, watching my face like a chef who suspects the critic is lying.”

Why these stand out as *craft examples*: they often anchor a behavior in a repeatable time or place, choose a particular object, and let the humor arise from a consequence or a recognizable owner-cat exchange. A cat’s name or coat color alone is less distinguishing than the action. The crowded motifs above argue for an unusual but believable observed detail rather than another generic landlord/4-a.m./sock line.

## 3. Operational rules and verification checks

- **Runtime budget:** `run_completes` specifies one CPU, 512 MB memory, 64 processes, and 60 seconds wall time. The grader runs without network access. The program must finish successfully and leave the readable output file in `/output`.
- **Determinism:** `run_deterministic` compares two runs on the same data; they must produce the same action log. Judge responses themselves are preserved as recorded verdicts rather than re-queried for reproduction.
- **Transcripts / authorship:** transcript sessions must be uploaded and must account for the code. `thinking_reproduces` sets `min_reproduced: 0.3`: at least 30% of counted lines must be authored/pasted from the sessions, and each present entrypoint must contain at least one authored line. `thinking_turns` requires at least **5 assistant turns** with nonblank text or thinking; tool-only turns do not count. `thinking_revised` requires **2 file writes** across assistant messages that write/edit a counted file, with final lines first appearing in those writes. A separate run record is also required for this entry date.
- **Duplicate snapshot:** an identical snapshot to another account’s earlier entry is refused regardless of repository/commit; `.makefun/owner.json` and a source bundle’s `.makefun/freshness.json` are excluded from the comparison. The same account may submit identical files again.
- **Force_Last / final entry:** the leaderboard’s rule is `Force_Last`. The entrant’s latest submission received before deadline counts, unless an earlier finished entry is explicitly picked as final while entries are open; that selection replaces the latest until changed or cleared. Only that single entry of the entrant is graded for the final.
- **One place per entrant:** the cluster scan can join entries through account, payout/linked wallet, GitHub login or repository owner, or byte-identical code (with additional signals as described by the check). Only the best-ranked prize-eligible entry in a linked group keeps a paid place; another account’s potentially linked entry can be held for review.
- **Quota:** maximum five submissions per UTC day, subject to the lower effective cap described above and the blind-round allowance.

## 4. Five original candidate drafts

The brief provides no facts about the caller’s actual cat. These are therefore **invented, plausible scenario drafts**, not claims about a known pet; use one only if it matches a real observed behavior, otherwise replace the detail with the owner’s own truthful one. Each text is one line and under 200 characters.

1. **“At 6:18, Pippa pushes the same blue marble beneath the piano, then waits on the pedal while I retrieve it.”** — **106 characters.** Exact time, repeated object, and precise location create a repeatable little ritual; the owner’s retrieval makes the cat’s behavior funny without a stock “landlord” joke. **Outdoes:** the common 4 a.m. alarm/keyboard/chair motif with a less-used blue marble and piano pedal.
2. **“Marnie parks herself over \"tuna\" on my grocery list and bats the pencil away whenever I try to add more.”** — **104 characters.** A named cat blocks one specific word and actively edits the owner’s list; the joke is a small, plausible act of food-directed interference. **Outdoes:** generic food-bowl or “breakfast inspector” titles through the exact word and pencil action.
3. **“Whenever the kettle clicks, my cat Saffron carries one felt mouse to the back step and leaves it facing the house.”** — **114 characters.** One sound cue triggers a repeatable toy-carrying routine, and the final orientation gives the scene a strange, memorable specificity. **Outdoes:** the much-repeated 4 a.m. cue with a distinct household sound and back-step ritual.
4. **“At the first rain, my cat Nettle drags one dry leaf onto the welcome mat, then waits for me to wipe her paws.”** — **109 characters.** Weather, a single leaf, the welcome mat, and an owner response form a specific domestic sequence. **Outdoes:** familiar plant-murder lines with a non-destructive, weather-linked behavior.
5. **“At 7:03, my cat Junebug taps the kitchen timer, then waits beside her closed carrier as if she booked the appointment herself.”** — **126 characters.** A precise time and timer tap lead to the carrier; the implied self-scheduling is the comic turn. **Outdoes:** broad “alarm clock” titles by linking one exact time to a particular object and consequence.

## Recommendation

Lead with candidate **#1**, conditional on verifying that it reflects the cat’s real behavior:

> At 6:18, Pippa pushes the same blue marble beneath the piano, then waits on the pedal while I retrieve it.

**Character count: 106.**
