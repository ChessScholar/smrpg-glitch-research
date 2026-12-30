# Round 2: 15 more places the game trusts something it never checks (Dec 25 2026)
JP 1.0 unless said. Code and script reading, plus one emulator test. Nothing REAL. No repeat of the two earlier lists.
Score = payoff (1-5) x chance (1-5) / effort (1-5), given before testing; a judgement. "2" = combines two systems.

| # | 2 | Idea | Trigger | Payoff | Cheapest test that kills it | Score | Status |
|---|---|---|---|---|---|---|---|
| 1 | 2 | One-time Frog Coin shop with an empty list: Up sets the cursor to 255 (C3:3A1E) and buying reads price and item from there | open shop 3 (L212/L308) with all 5 items sold | any item at any price, wrong flags set | who opens the shop when it is sold out? | 15 | DEAD by code: event 1148 checks all 5 sold-out flags first, and buying the last item closes the shop (C3:3AD2) |
| 2 | 2 | Midas River payout 1873 pays $702A coins and marks "paid" in $7044.6, which every room change clears | talk, leave, come back, talk | repeat coins | is the NPC with event 1873 (L67) there to talk to? | 9 | Not reachable in save 006: no event 1873 from 189 spots around it |
| 3 | 2 | Yo'ster race script 465 runs in the background and writes $7024/$7028, which the cookie talks use as counts | talk about cookies during a race | wrong cookie count or winnings | do the talks check for a race first? | 9 | DEAD by code for 460, 932 and 933: they test $7044.5 first. 931 and 3600 not traced |
| 4 | | Level-up bonus cursor has a missing limit | Up or Down on the bonus screen | bonus written to the wrong stat | read the cursor code | 8 | DEAD by code: it wraps properly both ways (C2:E22D-E24C) |
| 5 | 2 | Sale price sits in scratch $7E:0947, also used for FP cost, and is worked out when the list is drawn | sell on the first frame, or right after moving | cheap item sold at a high price | is a sale blocked until the price is redrawn? | 6 | DEAD by code: $094E blocks A until the redraw, on entry too |
| 6 | | Levels past 30 read beyond the EXP table | 9999 EXP | odd stats | read the entry after the last | 5 | DEAD by code: it is 12805, and EXP stops at 9999 |
| 7 | | Reward scripts with no permanent "already given" flag | use the same box or person twice | repeat items | list them, then check how each object goes away | 4 | 28 scripts listed (noguard.py). Several remove the object instead; 1546, 1808, 1823, 2502, 2585, 3238, 3247, 3310 not traced. OPEN |
| 8 | 2 | Scripts that take a key item without checking you still have it: 1166, 1311, 1340, 3185, 3708 | sell the item first | keep the reward and the coins | can key items be sold? | 4 | DEAD by code for selling: the sell screen only loads gear and items |
| 9 | 2 | Sold-out shop flags share $704A-$704B with race and story flags | buy out the shop, then race | wrong race or story state | compare the bits | 4 | DEAD by code: shop uses bits 4-13, scripts found use 0, 1, 2 and 15 |
| 10 | 2 | Seaside beetle game (event 1169) counts in $7024-$7028, shared with many scripts including the Factory trampoline | enter with values left over | bigger payout | does it clear them all before counting? | 3 | untested |
| 11 | | Frog Coin exchange 3479 pays out in a loop from $702A, which is not cleared by it | exchange, run the river again | repeat Frog Coins | find what clears its flag $7059.1 | 3 | untested |
| 12 | | Casino script 2630 (L92) charges 1 Frog Coin; charges stop at 0 | play with 0 Frog Coins | free play | look for a balance check | 3 | not fully traced |
| 13 | | Item boxes 1546 and 1823 both use timer slot 0 for 40 frames | hit two boxes within 40 frames | a box that never finishes | hit two in one room | 2 | untested |
| 14 | | Script "equip" command: person number 7 would read the byte before the party list (C0:C2BE) | a script that uses 7 | stats written to the wrong person | list the commands that use it | 2 | DEAD by scan: no equip, HP or read-equipment command uses 7 |
| 15 | 2 | Signal Ring check 3588 reads party spots 2 and 3 whatever the party size | walk around alone after a member left | ring works when not worn | who is in those spots after a leave? | 1 | untested, tiny payoff |

## In short (as written for the log)
- DEAD (code, JP): empty one-time Frog Coin shop (shop 3, L212/L308). Its cursor would reach 255 with no items, but event 1148 refuses when all 5 are sold and buying the last one closes the shop.
  C3:3A1E, C3:3AD2, flags $704A.4 to $704B.0. Reopen if anything else can open shop 3. No save state.
- HELD (JP, save 006, FORCED position): Midas River payout event 1873 pays $702A with a "paid" flag that each room change clears, but its NPC did not respond in L67.
  189 spots around object 13, A pressed facing 4 ways: only event 3479 (the Toad) started. Reopen if that object can ever be talked to. Script: midas3.py
- DEAD (code, JP): Yo'ster race numbers mixing with cookie talks 460, 932 and 933; they check $7044.5 first. Talks 931 and 3600 not traced.
  A scan of every room for background scripts writing a number that a talk uses later for a reward, fight or warp found only L34 (race.py).
- DEAD (code, JP): bonus screen cursor (C2:E22D), selling before the price updates ($094E guard, C3:3E3C, C3:3F26), levels past 30 (EXP table), selling key items.
  Shop sold-out flags do not overlap the script flags found in $704A-$704B. Equip command value 7 is never used.
- IDEA: 28 reward scripts have no permanent "given" flag; 8 were not traced (1546, 1808, 1823, 2502, 2585, 3238, 3247, 3310).
  Kill test: read how each object is removed, then leave the room and come back. List: noguard.py

Method: following one value through the code closed 8 ideas and gave no exploit; the emulator test held 1. Whole-game script scans found the only open lead (#7).
