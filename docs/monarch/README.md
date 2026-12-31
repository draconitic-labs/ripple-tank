# Two wave pictures for a tactile display

The American Printing House's [Monarch](https://www.aph.org/product/monarch/) shows braille and pictures with 3,840 small pins that rise and fall, 96 across and 40 down. These two pictures are that size. They show what water does when waves pass through two openings.

Nothing here has run on a Monarch, and no blind person has felt these pictures yet. If you try one, please [tell us](https://github.com/draconitic-labs/ripple-tank/issues) what you could follow and what you couldn't.

[`crests.png`](crests.png) and [`quiet-lanes.png`](quiet-lanes.png) are plain black and white, for sending to a display. The versions below draw every pin: black dots are raised and gray dots are lowered.

## The crests

![Pins raised where the water is high. Described in the text that follows.](crests-pins.png)

A shallow tank of water seen from above, stopped at one moment. Pins are up where the water is high.

A barrier runs from top to bottom, a third of the way across from the left. It is one pin wide. It has two openings, each 4 pins tall, one in the upper half and one in the lower half.

To the left of the barrier, waves arrive as three upright bars, each 2 to 5 pins wide, about 11 pins from one to the next.

To the right of the barrier, the bars are broken into short pieces. In the middle rows, halfway between the openings, the pieces line up one behind another: 5 pins wide nearest the barrier, then 4, 4 and 4, with the next one just starting at the edge. Above and below that row there are gaps where no crest appears. Past the gaps the crests start again, a half step out of line with the middle ones.

## The quiet lanes

![Pins raised where the water barely moves. Described in the text that follows.](quiet-lanes-pins.png)

The same tank, averaged over time. Now pins are up where the water barely moves.

The barrier is in the same place. The left side is empty, because this view only marks the water past the barrier.

Right behind the solid parts of the barrier are three solid blocks: one at the top, one in the middle between the openings, and one at the bottom. Each is about 6 pins deep. They are the barrier's shadow, where little wave reaches.

Two solid lanes leave the middle block. One climbs toward the upper right corner and the other drops toward the lower right corner. They start about 3 pins thick and spread until they fill the corners. Between them is an empty wedge, where the waves are strong.

The lanes are where a crest from one opening always meets a trough from the other. A finger can follow one from end to end.

## Make them again

The water is 8 mm deep and the waves come 3 times a second. The tank runs for 2,000 steps, which is 3.7 seconds of water.

```sh
./ripple new double-slit initial.ripple.json
./ripple run initial.ripple.json 2000 evolved.ripple.json field.csv
python3 pins.py evolved.ripple.json .
```

[`pins.py`](pins.py) needs only Python. It turns every two by two square of the tank into one pin. A pin is up in the first picture when the water is higher than 45 percent of the nearby peak, and in the second when the motion is below 30 percent of the nearby peak.
