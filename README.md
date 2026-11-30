# Circuit Playground Twenty-One

Create a text-based version of **Twenty-One** using a Circuit Playground Express (note that this is legally distinct from Black Jack as you are *not* placing a wager). The game will run in the serial console, but all gameplay controls must use the physical **Button A** and **Button B** on the Circuit Playground Express.


## Circuit Playground Helpers

### Circuit Playground Documentation

Instead of slides for how to run the code, for libraries I find it much more helpful to link documentation and go through it together.

[Circuit Playground Documentation](https://docs.circuitpython.org/projects/circuitplayground/en/2.0.4/api.html).

### Packages to Add

Install the following packages with the PyCharm Package Manager. You will need to do this for every project.

```
circuitpython-stubs
```
```
adafruit-circuitpython-circuitplayground
```
```
adafruit-circuitpython-hid
```
```
adafruit-circuitpython-lis3dh
```
```
adafruit-circuitpython-thermistor
```
```
adafruit-circuitpython-neopixel
```

### Finding a COM Port

To find which COM port your Circuit Playground Express is plugged into, run the following command in your terminal:

```
Get-CimInstance Win32_PnPEntity | Where-Object { $_.Name -like '*USB* (COM*' } | Select-Object -ExpandProperty Name
```

## Basic Premise

Create a simplified version of Twenty One where cards are represented by random numbers from `1` to `10`.

The player will use the Circuit Playground Express buttons to decide whether to take another number or stay with their current total. After the player's turn ends, the dealer will automatically take numbers according to the game rules.

The player's score should continue between rounds.

## Rules Overview

- Both the player and dealer begin each round with a total of `0`.
- **Button A = Hit:** receive a random value from `1` to `10` and add it to the player's total.
- **Button B = Stay:** stop taking values and begin the dealer's turn.
- A total greater than `21` is a **bust** and loses the round.
- If the player reaches exactly `21`, they immediately win the round and earn **2 points**.
- The dealer automatically hits until their total is at least `17`.
- If the dealer busts, the player wins and earns **1 point**.
- Otherwise, the player and dealer totals are compared. The higher total wins.
- A normal player win earns **1 point**.
- A tie earns **0 points**.
- After the result is displayed, a new round begins while the player's score is kept.

## Basic File Structure

Your starter folder will contain:

```text
basic/
└── code.py
```

`code.py` should be copied to the Circuit Playground Express to run the game.

## Basic Requirements

* [ ] Use **Button A** to let the player hit and **Button B** to let the player stay. Keyboard input should not be required to play.
* [ ] Each hit must generate a random integer from `1` to `10`, add it to the appropriate total, and clearly display the new value and total.
* [ ] Allow the player to continue hitting until they stay, reach exactly `21`, or bust by going over `21`.
* [ ] After the player stays, automatically run the dealer's turn. The dealer must continue hitting while their total is below `17`.
* [ ] Correctly determine whether the player wins, the dealer wins, the player or dealer busts, or the round ends in a tie.
* [ ] Award **2 points** when the player reaches exactly `21`, **1 point** for any other player win, and **0 points** for a loss or tie.
* [ ] Clearly display the player's total, dealer's total, result of the round, and player's current score before beginning the next round.

> Fully completing the Basic Requirements earns **16/20 marks, or 80%**.

## Basic Assessment — 16 Marks

| Assessment Item | Criteria | Marks |
|---|---|---:|
| Circuit Playground Controls | Correctly uses Button A to hit and Button B to stay without requiring keyboard controls. | 3 |
| Player Turn | Generates random values, updates the player's total, and correctly handles hitting, staying, 21, and busting. | 3 |
| Dealer Turn | Automatically generates values for the dealer until the dealer reaches at least 17 or busts. | 3 |
| Round Results | Correctly determines wins, losses, ties, and busts. | 3 |
| Scoring | Correctly awards 2 points for exactly 21, 1 point for another win, and 0 points for a loss or tie. | 2 |
| Game Output | Clearly displays drawn values, totals, round results, and the player's ongoing score. | 2 |
|  | **Total** | **16** |

## Advanced Premise

Extend your Basic game so that it uses a **real 52-card deck** instead of generating random numbers from `1` to `10`. Your 52-card deck will be represented by a list containing 52 values that represent the cards found in a deck.

The player and dealer should "draw cards" from the same list. Once a card is "drawn", it must be removed from the list so that the same card cannot be drawn again during that round.

Keep the Circuit Playground controls and scoring system from the Basic version.

## Rules Overview

The gameplay rules remain the same as the Basic version:

- **Button A = Hit**
- **Button B = Stay**
- Going above `21` is a bust.
- The dealer hits until reaching at least `17`.
- A normal win is worth **1 point**.
- Reaching exactly `21` is worth **2 points**.
- A tie or loss is worth **0 points**.

The Advanced version changes how card values work:

| Card | Value |
|---|---:|
| `2`–`10` | Printed number |
| `J` | 10 |
| `Q` | 10 |
| `K` | 10 |
| `A` | 1 or 11 |

An Ace should use whichever value gives the hand the **highest total without unnecessarily causing a bust**.

For example:

```text
A + 8 = 19
```

but:

```text
A + 8 + 7 = 16
```

In the second example, the Ace changes from `11` to `1` so the hand does not bust.

## Advanced File Structure

Your starter folder will contain:

```text
advanced/
└── code.py
```

You can begin by copying your completed Basic program into this file.

## Advanced Requirements

* [ ] Replace the random `1–10` system with a list representing all **52 cards** in a standard deck: four copies each of `A`, `2` through `10`, `J`, `Q`, and `K`.
* [ ] Draw cards randomly from the deck and **remove each card after it is drawn** so that it cannot be drawn again during the same round.
* [ ] Correctly convert numbered cards to their numeric values and treat `J`, `Q`, and `K` as `10`.
* [ ] Correctly calculate Ace values as either `1` or `11` depending on which value produces the best valid hand total.
* [ ] Use the same deck and card-value rules for both the player and dealer while keeping the Button A/Button B controls from the Basic game.
* [ ] Clearly display each card that is drawn along with the updated player or dealer total.
* [ ] Use error handling so unexpected input or game-state problems do not cause the program to crash.

## Advanced Assessment — 4 Marks

| Assessment Item | Criteria | Marks |
|---|---|---:|
| Deck Creation and Drawing | Creates the complete 52-card deck and removes cards correctly as they are drawn. | 1 |
| Card Values | Correctly processes numbered cards and the `J`, `Q`, and `K` face cards. | 1 |
| Ace Processing | Correctly treats Aces as either 1 or 11 to produce the most beneficial valid hand total. | 1 |
| Error Handling | Prevents expected errors or invalid game states from crashing the program. | 1 |
|  | **Total** | **4** |