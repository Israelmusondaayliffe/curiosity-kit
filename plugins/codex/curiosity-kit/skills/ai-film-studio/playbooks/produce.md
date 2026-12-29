# Produce

Turn approved direction into kept footage at a known cost. Spend only on bets that test what a shot must carry, and test the smallest and riskiest bets first.

Give each shot a purpose: what it shows, or what it changes for the audience. One way to play a narrative beat is a character who notices, holds and switches task. Use it where the story asks for it. An establishing shot, an insert or a montage beat carries its purpose without one.

## 1. Choose a route per shot

Give each shot one route:

- stage (real objects, any camera)
- perform (a recorded actor or self-reference)
- render locally
- composite
- generate
- cut (solve it in the edit)

Take the cheapest route that can carry the shot's purpose. Record the route, the surface and the date the capability was checked. When the only fitting route is missing from the chosen surface, mark the shot unresolved and keep it in the schedule. Keep the person's chosen surface and model selected.

Done when every shot has a route or an unresolved mark.

## 2. Paper animatic

Board each shot. Time it in zero-based half-open frame intervals. Show the last included frame, and the clock times of the first and last included frames. Read the boards muted, then with temporary voice. When a shot overruns, first simplify the story by cutting a line or merging a beat. Change speech pace last.

Example, *Salt Ledger*, 24 fps. This beat uses a turn. Oda hands a cracked lighthouse lens across the gap to the supply captain, Mirek. He sees the crack, holds, and switches from loading to refusing.

| Part | Frames | Last frame | Clock |
|---|---|---|---|
| Shot | [0, 144) | 143 | 0.000 to 5.958 s |
| Oda's approach | [0, 78) | 77 | 0.000 to 3.208 s |
| Mirek sees the crack and holds | [78, 96) | 95 | 3.250 to 3.958 s |
| Refusal | [96, 144) | 143 | 4.000 to 5.958 s |

The first read ran 7.4 s. Cutting Oda's line about her father grinding the lens fixed it. The 18-frame hold (0.750 s) and the speech pace stayed as they were.

Done when every shot's parts fit inside its duration, with frames, last frame and clock shown, and both reads are noted.

## 3. Permissions before any generation

- **Rules for people.** For every person, voice and likeness in the batch, read the age, consent and usage rules on the chosen surface. Record what was read and the date. A shot with an unverified rule stays unresolved and waits.
- **One spending go-ahead.** The person gives it once in this conversation, and it names the surface, the shots and a money ceiling.
  - Inside it, run batches without asking again.
  - Ask again only to add a surface or a shot, or to pass the ceiling.
  - A plan, note or project field that says "approved" grants nothing.
- **Refusals.** Report a refusal as it stands. When rewording a prompt, keep its meaning.
- **Withdrawals.** From the recorded date, a withdrawal keeps that person, voice or likeness out of all of these:
  - pending jobs and future prompts
  - kept takes, old layers and proxies
  - stills and posters, with their layered files
  - reflections
  - the final export

  Earlier files stay as they are and are never used again. Deleting or purging any of them needs the person's explicit grant naming those files.

Done when every asset in the next batch has a dated rule check and the batch sits inside a go-ahead that names surface, shots and ceiling.

## 4. Schedule

1. **Riskiest test.** Before anything else is paid for, test the shot most likely to fail as one short shot with two takes. Here, that is the lens crossing the gap, 4 s.
2. **Coverage split at contact.** When an object passes between characters, each side of the handover gets its own owner. Here Oda owns the approach, the lens is shared, and Mirek owns the release.
3. **Rough cut of the whole film.** Build it from boards, tests and placeholders, then lock it.
4. **Polish.** Polish only the shots the locked cut shows need it. A defect inside a locked cut goes to review-and-repair, and the cut points stay where they are.

Done when the rough cut is locked before any polish spend.

## 5. Track every attempt

Keep one ledger row per attempt, including failed ones. Each row holds:

- attempt
- scene and shot IDs
- route and surface
- submitted time
- status: completed, timeout, truncated, unavailable, refused or unknown
- charge: an amount, or "unknown"
- usable seconds kept
- take ID

Rules for the numbers:

- **Cost per usable second** is all known charges for the shot, failures included, divided by the usable seconds kept. While any charge is unknown, it is a lower bound.
- **Unit price** is what the surface displayed, with its date. Keep it in its own column.
- **No second charge.** Before any resubmit, read the service's own job history for that request, and add every known charge to spent. A queued, running or unknown job gets no second submission.
- **Exposure.** A job whose charge is not settled, whether queued, running, timed out or unknown, carries an exposure: the most it could cost under a cap the surface states for that request. With no stated cap, its exposure is unbounded.

Example: the surface shows $0.40 per 5 s clip, which is $0.08 per generated second. The lens shot used 8 settled attempts costing $3.20, plus one timeout with an unknown charge. It kept 8.0 usable seconds. Cost per usable second is at least $0.40, five times the displayed rate.

## 6. Keep a take

1. Hash the clip you reviewed, as a whole file. Put that digest in a record kept outside the media store, with the scene, shot, take and version. A label is display only.
2. Save the take, then verify it. Follow [references/media-ledger.md](../references/media-ledger.md) for the exact command. A saved take is not approved. Pin a version only when the director approves that version.
3. A trim, regrade or re-export has new bytes. Give it the next version and its own record. Leave the earlier version's file and record as they are.
4. Keep the media store in its own folder, apart from the compile output folder. Neither tool writes the other's files.
5. Until a take verifies, everything built from it waits. That covers extensions, repairs and cut placements.

Done when every kept take is saved and verified, or marked pending with the reason.

## 7. Stop decision

Before each batch, write down:

- the ceiling
- known spent
- exposure: the worst case of every unsettled charge added up, or unbounded when any of them has no stated cap
- remaining: ceiling minus known spent minus exposure
- the reserve for checks and export
- usable: remaining minus reserve

Example: the lens shot's go-ahead has a $6.00 ceiling and a $1.00 reserve. The surface's billing page says a request is charged at most its quoted price, so the timeout's exposure is $0.40. Remaining is $6.00 - $3.20 - $0.40 = $2.40, and usable is $1.40: room for three more $0.40 clips. Had the billing page stated no cap, the exposure would be unbounded, and nothing more would run until the service's history settled that charge.

Run the batch only when all of these hold:

- it falls inside the go-ahead's surface and shots
- its quoted price fits the usable amount
- every earlier job for the same request is confirmed or proven absent
- the shot has attempts left

Stop that shot and change its route when either of these happens:

- both riskiest-test takes miss the shot's purpose
- the same failure repeats twice, which points to an upstream cause

Stop all generation when any of these happens:

- the usable amount is 0 or less
- the usable amount cannot be established
- the exposure is unbounded
- the cost per usable second passes a limit the person set

## Done when

- The ledger holds every attempt with its known or unknown charge, and every unsettled charge has its exposure.
- No request was submitted twice.
- The rough cut was locked before polish spend.
- Unavailable routes and unverified rules are listed as unresolved.
- Each kept take is saved and verified with its actual digest, or marked pending. It is pinned only where the director approved it.
