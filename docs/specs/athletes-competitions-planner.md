# Athletes, competition setups and the Production Planner

**Rule prefix:** ATH

## Intent

The graphics need names, faces and the competition's look, and the night needs a plan of who is on the mic and which
court is streamed. Studio keeps those once and reuses them everywhere. An athlete's photo is theirs: it goes on the
stream or a Socials picture only once the athlete has approved it.

## Rules

### ATH-1 Every athlete PlayHQ's line-ups name is in the register
Everyone in the line-ups is in the athletes register with their team, one athlete across divisions, shown as a
silhouette for their gender until a photo is added. A gender set by hand changes the silhouette and can be cleared back
to PlayHQ's; games and positions typed in are kept and tidied, and a line without a division is refused.
- Decided: 12 October 2026 (#18, #20, #21); 16 October 2026 (#55); clearing a gender, 27 October 2026 (#317)
- Code: `athletes.ts`
- Tests: `test/athletes.test.mts::everyone in the line-ups is in the register, with their team, and no photo yet: a silhouette for their gender`, `test/athletes.test.mts::games and positions typed in are kept and tidied, and a line without a division is refused`
- Guide: [Photos](../user-guide/index.html#s8-1)

### ATH-2 A photo goes on a graphic or a Socials picture only once the athlete has approved it
A photo saved for an athlete shows on the athletes page either way, but on the team lists, positions, lower thirds and
Socials pictures only once its use is approved; taking approval away takes it off again. A player PlayHQ has renamed
keeps their approved photo, matched by PlayHQ id before name. A file that isn't a photo is refused.
- Decided: 29 October 2026 (#364, #366); renamed players, 29 October 2026 (#368)
- Code: `athletes.ts`
- Tests: `test/athletes.test.mts::a photo saved for an athlete shows on the team lists, and a new one replaces the old whatever its type`, `test/athletes.test.mts::a player PlayHQ has renamed keeps their approved photo: the line up is matched by PlayHQ id before name`, `test/socials.test.mts::photos: only those who approved their use, matched to the top shooters by name or picked for a picture`
- Guide: [Athletes in detail](../user-guide/index.html#sr-10)

### ATH-3 A competition setup is kept per competition, and travels as a template file
A competition setup holds its PlayHQ links, clubs, colours, logos, fonts, finals formats and super shots by division.
Settings are checked and tidied; setups are made, switched and deleted; a new competition starts from scratch; and a
setup goes out and comes in as a template file (every template in `templates/` and import config in `imports/` loads).
- Decided: 11 October 2026 (#1); super shots by division, 16 October 2026 (#48); templates, 19 and 20 October 2026 (#87, #104, #105)
- Code: `competitions.ts`, `server.ts`
- Tests: `test/competitions.test.mts`, `test/setup-api.test.mts`
- Guide: [Competitions setup in detail](../user-guide/index.html#sr-9)

### ATH-4 The Production Planner plans each night's court and commentators
The Planner keeps a commentator pool and, for each game night of the season, a court and the commentators per game; a
night takes the plan of the night before, and a slot keeps its commentators when PlayHQ moves its game. The plan sets
Scoreboard control's court; a court changed by hand lasts that night, and the Planner flags when the scoreboard is on
something else. The Commentators graphics read who is on the mic.
- Decided: 28 October 2026 (#349); the court each night, 1 November 2026 (#452); commentator lower thirds, 2 November 2026 (#464)
- Code: `planner.ts`
- Tests: `test/planner.test.mts::a court changed by hand lasts the night; the next night goes back to the plan, else the fallback court`, `test/journey-planner.test.mts`
- Guide: [The Production Planner](../user-guide/index.html#s3-11)
