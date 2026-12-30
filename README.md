# EarthBound arbitrary code execution

The first arbitrary code execution (ACE) in EarthBound: the SNES processor runs the buttons being held on the two controllers as its program. It starts from power-on in the unmodified US game and uses only button presses.

![Two screens reached by the same run with one button changed](images/screens.png)

Both screens are EarthBound's own hidden warnings. The run is the same 68 minutes of play each time. Changing **one button at the very end** changes the program, and so the screen:

| Pad 1 | Pad 2 | Bytes the CPU runs | Screen |
| --- | --- | --- | --- |
| Select + Left | B + Select + Right + **X** | `22 40 A1` = `JSL $00A140` | copy-protection warning |
| Select + Left | B + Select + Right + **L** | `22 20 A1` = `JSL $00A120` | "game pack is not designed" |

It runs in [SNESBreaker](https://github.com/hoodbroskillson/SNESBreaker), our SNES emulator. The same route also worked in a second one, the bsnes core in BizHawk 2.3.2, with its own input file (not included here). **It has not been tried on a real console.**

There is no ROM in this repo. Bring your own.

## Run it

You need Python 3.8 or newer and EarthBound (US), without a header, SHA-1 `d67a8ef36ef616bc39306aa1b486e1bd3047815a`.

Build SNESBreaker from its own repo, then:

```
python replay.py --rom "EarthBound.sfc" --snesbreaker path/to/snesbreaker
```

Each screen took about 20 minutes on our PC and should end with `CODE RAN`. Add `--program warning` to play only one. The final pictures go to `out/`.

## What is here

- `inputs/`: every button press from power-on. Each line is pad 1, pad 2 and a number of frames. The pads are in hexadecimal, as the SNES reads them.
- `replay.py`: plays those files from power-on, with no save states and no memory writes, and checks the final picture.
- [HOW-IT-WORKS.md](HOW-IT-WORKS.md): the glitch, step by step.

## Limits

- The input files are for SNESBreaker. Other emulators lag on slightly different frames, so they need their own version.
- The program is a single call to a routine already in the game, chosen by the buttons. Loading a bigger program through the controllers is the next step.
- The run is not optimized for speed.
- Snes9x has not been shown to work.

## Credits

- pirohiko and MUGG found the Check glitch that starts the chain ([TASVideos 3406S](https://tasvideos.org/3406S)).
- pirohiko's 2013 Mother 2 run ([TASVideos 4089S](https://tasvideos.org/4089S)) already fed controller bytes to the game's *text script* engine. What is new here is that the bytes run directly on the SNES CPU.
- Routine names and addresses come from the [ebsrc disassembly](https://github.com/Herringway/ebsrc).
- Made by [hoodbroskillson](https://github.com/hoodbroskillson) with Claude Code.

The code, text and input files are under the [MIT license](LICENSE). EarthBound belongs to Nintendo and its other rights holders; the pictures are screenshots of it. This is an unofficial fan project.
