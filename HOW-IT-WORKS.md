# How it works

Addresses are for the US version. Numbers are hexadecimal where they start with `$`.

1. **Get onto the top edge of the map.** Once the meteorite night is over, Ness buys a Skip Sandwich at the bakery. Its speed boost, with exact steps, takes him through the cliff by his house. From there he can walk to the very top of the map.

2. **Check outside the map.** Above the top row, the game looks for a door list at address `$00:0000`, which is working memory and not a list. Checking at the right spot gives the game a bad text pointer, so it starts reading memory as dialogue.

3. **Steer the text with the pads.** That memory includes the random number state and the game's copy of the controllers. Ordinary Checks beforehand put the random state in a harmless value. Then the held buttons spell the text command `0A D0 4D 40`, a jump to text at `$40:4DD0`.

4. **Start a script at address zero.** The text there ends in `1F 17 .. 7F 40`, which creates an object using movement script `$407F`. No such script exists. The lookup runs off the table and gives a script pointer of `$00:0000`.

5. **Wait for the right frame.** The script engine now reads the first bytes of memory as script. `$00` is a graphics queue position and `$02` is a frame counter, so waiting changes them. On the right frame the first five bytes are:

   ```
   A0 F0 78 00 08
   ```

   `A0` is a short command that does no harm here. `F0` counts as a "call this routine" command, and the next three bytes are the address: `$08:0078`.

6. **Run the controllers.** `$08:0078` is a mirror of `$7E:0078`, the middle of the game's copy of the two pads. The CPU starts running it:

   | Address | Holds | Value |
   | --- | --- | --- |
   | `$78` | pad 1, high byte | `22` |
   | `$79` | pad 2, low byte | `40` or `20` |
   | `$7A` | pad 2, high byte | `A1` |
   | `$7B` | the byte after the pads | `00` |

   `22 40 A1 00` is `JSL $00A140`, which leads to the copy-protection warning at `$C3:0100`. `22 20 A1 00` is `JSL $00A120`, which leads to the "game pack" screen at `$C3:0142`. Both screens loop forever.

   The game stops reading the pads shortly before the jump, so the buttons are held from a little earlier.

## Why the ending differs between emulators

Lag frames do not fall in the same places, so the version for bsnes was made by matching each time the game *reads* the pads, not each frame. The frame counter and queue position still end up different, so the final wait was found separately for each emulator.

## An older route that is not used

An earlier version jumped into sprite memory and slid through unmapped addresses to the live controller registers at `$4218`. It worked in SNESBreaker and failed in bsnes, because the emulators disagree about what unmapped addresses return. The route above needs none of that. The input files still contain a few steps that only the old route needed, such as winning a fight with a Spiteful Crow.
