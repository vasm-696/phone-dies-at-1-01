[![make.fun · u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29](https://make.fun/badge/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29)
[![rank](https://make.fun/badge/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29/vasm-696/phone-dies-at-1-01/rank.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29)
[![reward](https://make.fun/badge/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29/vasm-696/phone-dies-at-1-01/reward.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-pika-28-9142-phone-dies-at-1-one-line-joke-30a06b29)

# Phone Dies at 1%

An entry for make.fun's "Phone Dies at 1%: One-Line Joke Contest"
bounty: one funny line, at most 140 characters, about the moment a
phone hits 1% battery and dies.

> At 1%, my phone's last words are 'Storage almost full.'

## The idea

"Last words" sets up a deathbed farewell — something tender,
profound, or at least useful. The phone instead spends its final
moment on the notification everyone already knows by heart and
nobody has ever wanted: storage is almost full. The turn is the
phone's priorities, not the owner's panic, which keeps the joke
warm and self-recognising: we have all been nagged by a device
that was in no position to nag. The quoted warning is the last
thing in the line, so the punchline lands at the very end with no
tag explaining it.

## Candidate selection

Twelve candidates were drafted and compared on the published
judge criteria, in order: on-topic at 1%, instantly recognisable
moment, unexpected turn, warm rather than mocking, tight enough
for one breath. Abridged notes:

1. **Last words are 'Storage almost full.'** — specific lived-in
   detail, turn from farewell to nagging, shortest of the set.
   **Chosen.**
2. Texts turn into Victorian telegrams ending SEND CHARGER —
   strong rhythm, but the telegram format is a familiar meme.
3. Wallet, keys, map and dignity in one dying rectangle — fresh
   angle, slightly more observation than joke.
4. Charger held at one magic angle, defusing a bomb built by
   procrastination — vivid, but the magic-angle image is well worn.
5. Boarding pass, hotel key and ride home die in one red
   rectangle — relatable, narrower travel scene.
6. No punctuation, capitals or feelings; every character a
   lifeboat — clever, more abstract than lived-in.
7. Bargaining: skip the update, spare the photos, take the
   weather app — fun list, slower to land.
8. Low Power Mode turns the phone yellow, politely asking for a
   priest — good visual, weaker recognition.
9. Memorizing one number like a spy, forgetting it before the
   screen blacks out — warm, two beats instead of one turn.
10. Every login demands a code from the phone about to abandon
    me — modern and true, reads as complaint more than joke.
11. Brightness lowered until the phone whispers to itself —
    gentle image, no real punchline.
12. Asking a stranger for directions like it is 1997 — charming,
    but the joke leaves the phone behind.

Polish pass on the winner: an earlier draft ("my phone uses its
last breath to warn me: ...") was cut to "my phone's last words
are ..." so the setup is five words shorter, the rhythm is one
breath, and the quoted notification sits exactly at the end.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` creates `/output` if needed and writes the single line
(55 characters, no trailing newline) to `/output/entry.txt` as
UTF-8, inside the 1–140 character gate.
