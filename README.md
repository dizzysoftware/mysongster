# mysongster

A browser-based practice player and tab editor. The public application ships with a short scale exercise. Personal projects, audio, tab edits and lyric drafts stay in IndexedDB for the current browser profile and site origin. There are no server-side song, analytics or account endpoints.

## Run

Use Python 3.11+ and run `python server.py`. Open http://localhost:8080. Render runs the same command and probes /healthz.

## Import and practice

Choose **Import** and select a project JSON file or a .mysong backup. The file can hold one project or an array of projects. Search by UTC date, instrument or recognized lyric, or filter by mode. The practice exercise disappears after reloading an imported library unless you edited and saved it.

- Select a part name to show its staff. Use M or S to mute or solo the synthesized parts.
- Select a note or empty space in playback mode to seek. Loop repeats the current bar. Use the speed selector or enable Click for the beat.
- Switch from Clean tabs to a recording in the bottom player to hear the source. Recorded stems retain their original pitch. The mixer, transposition and click work with the synthesized score.
- To A previews the closest transposition to A. Keep the same mode. To save that shift, open Edit / Admin first, choose To A, then apply transposition to tabs.
- Piano roll shows concert pitches for every part. The six-line practice view suggests guitar equivalents for piano and vocal notes. Values outside the fretboard are shown as pitch names. In the piano roll, the vertical range adjusts to each system.

## Edit and back up

Edit / Admin is local editing mode. Anyone using the same browser profile can edit that profile's songs. Open a note, edit its beat, length, MIDI pitch or string and fret, and apply it. Select a destination part to move it. Use the lyric field for words. Choose a blank spot to set the insertion beat. The bulk list exposes all events for the selected part. Select the instrument field before adding a new part. Settings also include tempo, beats per bar, key, mode, beat offset, chords, track audio and session notes. The beat offset is the time in seconds of beat zero.

Use Export to save the current song or Export library to back up all songs. Reimporting makes a copy. Edits are local and do not sync across devices. Clearing browser data removes local copies. Back up before deleting anything. Never commit personal exports here.

## Project format

- Required fields include title, bpm, beats (quarter notes per bar), key, mode, offset, length (seconds), chords, tracks and audio.
- Each chord is [beat, chord label]. Each track has a name, kind and events. Kinds include Guitar, Voice, Piano, Bass and Other.
- Each event is [start beat, length in beats, MIDI pitch, string number, lyric]. String 1 is the highest. Zero selects automatic positioning.
- Audio is a dictionary of labels mapped to base64 audio data URLs. Empty audio is valid.
- Export a practice study to inspect a complete example.
