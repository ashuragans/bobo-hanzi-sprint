# 波波中文 · Bobo Hanzi Sprint

A game for learning Traditional Chinese: 時代華語 1, Lessons 1–12, the teacher's TOCFL vocabulary table (804 words),
writing practice, listening, and teacher-style tests, with an adaptive Smart review that notices what you still mix up.

**Tests** (考試 tab): the Lessons 11–12 test in the format of the Lessons 9–10 test (listening with pictures, a picture with
three spoken sentences, word banks on the book's dialogues, passages with sentence parts), a redo of the real Lessons 9–10
test, and a **TOCFL A2** mock (the course goal) with the conjunction and preposition drills from the class sheets.

**Sync and app:** 我的 Me → 存檔 Save → **Turn on sync** gives a code; type it on your other device (I have a sync code) and
your progress follows you everywhere. On iPhone, Safari → Share → **Add to Home Screen** makes Bobo an app that works offline
(on Android, Chrome offers **Install app**). Sync needs a free Upstash Redis database connected once in Vercel (Storage →
Upstash for Redis → Connect → Redeploy); the Save tab shows the steps until it is there.

**Voice:** Settings ⚙️ → Chinese voice lists the voices on your device, best first, with a ▶ sample. On an iPhone, get the
natural 美佳 voice: Settings → Accessibility → Spoken Content → Voices → Chinese (Taiwan) → Meijia (Enhanced or Premium).

**打字 Type the pinyin** (its own tab): flashcards where you type each word's pinyin with its tones (`ma3` turns into `mǎ`,
or tap a tone key), from the characters, the sound or the meaning. New words are copied once, mistakes are typed again
and come back until they stick, and every card shows the word in tone colours with a memory story, a sound clue and an example.
Everything about typing can be changed under ⚙️ (on the page or on any card): type tones, tones optional or no tones at all,
tone numbers or marks, tone keys, u for ü, forgiving one-letter slips, hints, retyping after a mistake, sound, auto-next,
a time limit per card, hearts, and how many cards and new words a session has.

It runs in any browser on a phone or a computer. Progress is saved in the browser. To move it to another device, use
**我的 Me → 存檔 Save → Copy backup code**, then **Restore** on the other device.

## Run it

The site is plain static files in `public/`. To preview it on your computer:

```bash
python -m http.server -d public 8765
# open http://localhost:8765
```

## Deploy (free)

1. Put this folder in a GitHub repository.
2. On vercel.com (Hobby plan), choose **Add New → Project**, import the repository and click **Deploy**.
   `vercel.json` already tells Vercel to serve `public/` with no build step.
3. From then on, every push to `main` updates the live site. Other branches get preview links.

## Change it

Open the repository in Claude Code (claude.ai/code) and describe the change. `CLAUDE.md` explains to Claude how the
project is built and tested, and which rules keep your saved progress safe.

To work on it yourself:

```bash
pip install -r scripts/requirements.txt
python scripts/build.py        # after editing content/
python scripts/assemble.py     # after editing src/
python tests/run_all.py --quick
```

## Credits

- Stroke data: [Hanzi Writer](https://hanziwriter.org) / hanzi-writer-data (Make Me a Hanzi; Arphic Public License).
- Pinyin: [pypinyin](https://github.com/mozillazg/python-pinyin).
- Course content follows 時代華語 1 and the class materials, for personal study.
