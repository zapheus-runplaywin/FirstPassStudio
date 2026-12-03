# Sound: music, mics and where it goes

**Rule prefix:** SND

## Intent

The stream's sound is music under the graphics, the commentators' mics and the videos' own sound, and it has to be
right without the operator riding faders: music gets out of the way when something more important plays, a mic is never
ducked when it shouldn't be, nothing plays twice, and the operator can see at a glance where each output's sound is
going and how loud. One word is used for getting the music out of the way: Duck.

## Rules

### SND-1 Music and the Mac's mics are Output 1's
The music player, playlists and the Mac's mics belong to Output 1, the production's sound. Every output plays its own
video sound, but a sequence's music plays, fades and stops with the sequence on Output 1 whatever other outputs play
it; a sequence on another output alone plays without its music; and the music makes way for a video only on Output 1.
- Decided: Matt, 3 November 2026 (#480)
- Code: `music.ts`, `mics.ts`, `sequences.ts`
- Tests: `test/output-sound.test.mts::a sequence played on another output alone plays without its music`, `test/output-sound.test.mts::the music makes way for a video with sound only on Output 1`
- Guide: [Music, playlists and mics](../user-guide/index.html#s3-8)

### SND-2 Music: playlists, fades, and a sequence's own music
The player has playlists (stop at the end, shuffle, jump), three fade times (Fade in, Fade out and Quick), a super shot
song with its own volume, and a sequence's own music, which fades out by the end of its sequence, fades when the
operator cuts away, and crossfades from a video's sound before it when set to. Songs are levelled.
- Decided: 21 October 2026 (#134, #138, #148, #153, #162); three fades, 3 November 2026 (#486); crossfades, 2 and 3 November 2026 (#470, #477)
- Code: `music.ts`, `sequences.ts`
- Tests: `test/music.test.mts`, `test/video-crossfade.test.mts`, `test/pagesound.test.mts`
- Guide: [Music, playlists and mics](../user-guide/index.html#s3-8)

### SND-3 One word, Duck, and one card for everything that ducks
Scenes, sequences, mics and the stinger all say Duck, and the status board says why the music is ducked in the same
words. The Ducking card on the Output page holds everything that takes the music and the mics down. Mics don't duck under
music unless ticked, and a mic marked as having an external mixer never ducks.
- Decided: Matt, 1 and 3 November 2026 (#448, #458, #482, #484); external mixer, 27 October 2026 (#305)
- Code: `music.ts`, `mics.ts`, `public/output/music.ts`
- Tests: `test/duck-wording.test.mts`, `test/ducking-card.test.mts`, `test/stinger-music-output.test.mts`
- Guide: [Music, playlists and mics](../user-guide/index.html#s3-8)

### SND-4 Mics on the Mac or on the switcher, and a phone as a backup headset
Mics plugged into the Mac are mixed into the stream by Output 1's own window (never a Scene View or the key output) at
their levels and mutes, and a device that isn't plugged in is said plainly. Mics on the ATEM switcher have their faders
taken as found, moved for level, mutes and ducks, and followed when moved on the switcher. A phone can be a backup
commentator headset that hears Studio's sound back without its own voice. A mic that has heard nothing for 10 seconds
says Silent.
- Decided: 27 October 2026 (#300, #303); phone mic, 9 November 2026 (#543, #544); Silent, 5 November 2026 (#533)
- Code: `mics.ts`, `phonemic.ts`, `switcher.ts`
- Tests: `test/mics.test.mts`, `test/mics-mixing.test.mts`, `test/mics-switcher.test.mts`, `test/phone-mic.test.mts`
- Guide: [Music, playlists and mics](../user-guide/index.html#s3-8)

### SND-5 Each output's sound goes where "Sound goes to" says, and the Scene View is silent
Each output has one list of where its sound plays; a destination that is one of the Mac's sound outputs (such as the
commentators' mixer) is a copy with only the mics ticked for it, which plays everything there and never on the Mac's own
speakers. The Scene View never plays sound, so nothing plays twice. The status board's Sound out tile and each output's
card say where the sound is going and how loud.
- Decided: Matt, 3 November 2026 (#483, #485, #487); commentators' mixer, 2 November 2026 (#473); no sound for an output, 4 November 2026 (#514)
- Code: `outputs.ts`, `desktop/soundcopy.ts`
- Tests: `test/outputs-sound.test.mts`, `test/sound-copy.test.mts`, `test/sound-out.test.mts`
- Guide: [The Output page in detail](../user-guide/index.html#sr-11)

### SND-6 The SDI's sound is captured without call processing
The Blackmagic output's sound is captured with none of the browser's automatic level, noise suppression or echo
cancelling, which pump and dull music.
- Decided: Matt heard it on the SDI, 3 November 2026 (#488)
- Code: `desktop/soundtap.ts`
- Tests: `test/soundtap.test.mts`
- Guide: [Video output](../user-guide/index.html#s3-9)
