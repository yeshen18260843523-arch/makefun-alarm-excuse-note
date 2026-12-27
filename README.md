# makefun-alarm-excuse-note

[![make.fun](https://make.fun/badge/u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85)
[![rank](https://make.fun/badge/u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85/yeshen18260843523-arch/makefun-alarm-excuse-note/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85)
[![reward](https://make.fun/badge/u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85/yeshen18260843523-arch/makefun-alarm-excuse-note/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-alarm-clock-writes-your-excuse-8b403e85)

Every alarm clock has a breaking point. This one reached it at 6:45 in the morning, mid-ring, when its owner chose violence over punctuality — so instead of another snooze, the clock filed paperwork. The entry is written as a formal note to the manager, because if you are going to be late, somebody should at least get the story straight, and the only witness was plugged into the wall.

> Dear manager: I rang at 6:45 sharp; he unplugged me mid-scream, so he didn't oversleep — he committed alarmicide before breakfast. — His clock

The joke turns on a small courtroom twist: oversleeping sounds like an accident, but unplugging the messenger is a decision. By coining "alarmicide," the clock reframes a lazy morning as a crime scene, casts itself as the victim, and signs off with the weary dignity of an employee who has done this shift one too many times.

The program in `main.py` guards the note before delivering it: it must stay on a single line, fit within 160 characters, speak in the clock's own first-person voice, and carry the clock's sign-off. It then writes the sentence to `/output/entry.txt` with no trailing newline — fittingly, the note ends as abruptly as the ringing did — and prints it.

## Run it

```bash
python3 main.py
```
