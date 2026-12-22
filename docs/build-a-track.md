# Build a track

## The fields

Each track is one entry in `TRACKS`.

| Field | What it does |
| --- | --- |
| `id` | Short name, also used in the link: `#id` |
| `name` `note` | What the menu shows |
| `laps` | Laps in a race |
| `pts` | The road: right and down as you see it on the menu map, then height. The end joins the start by itself |
| `isle` | The island: the centre, right and down, then where its shore starts and ends |
| `hill` | How high the hills rise |
| `hump` | Height of the jump. The game places it on the straightest stretch |
| `village` | How many houses, from 0 to 1 |
| `lemon` `cyp` `palm` | How often each tree appears, from 0 to 1 |
| `ease` | Optional. Slows the rivals a little if the track is hard on them |
| `sun` | Direction the light comes from: right, up, down the map |
| `night` | From 0 to 1. Lamps and headlights come on above 0.2 |
| `c` | The palette, below |

## The palette

Colours are used exactly as written, so what you pick is what you see.

| Field | What it paints |
| --- | --- |
| `top` `mid` `low` | Sky, from high to the horizon |
| `lit` `shade` | What light and shadow do to every solid thing. They multiply its own colour |
| `fog` | What far things fade into |
| `s0` `s1` | Sea, deep and shallow |
| `g0` `g1` `g2` | Grass, dark to bright |
| `sand` `road` | Beach and tarmac |
| `cl` `cs` | Clouds, lit and shaded |
| `glow` | The light around the sun or moon |

## Add a fourth track

1. Copy the whole `harbour` entry to the end of `TRACKS`.
2. Give it a new `id`, `name` and `note`.
3. Change `pts` and the colours.
4. Refresh with `#your-id` on the address.

It joins the menu and the cup by itself, and it borrows one of the three songs. To write it a tune of its own, add a fourth entry to `SONG`: `b` is the speed, `r` the bass note, `c` the four chords and `s` the rhythm.

**Tips**

- Use about 16 to 24 points, and space them fairly evenly. Points close together make sudden corners.
- Leave at least 40 units between two stretches of road, or their walls and hills will overlap.
- The start line is at the first point and the grid sits just before it, so keep both sides straight.
- Keep the whole road inside the shore distance in `isle`.
- Give `shade` a clear hue. Blue or purple shadows are most of what makes this look drawn.

## Add a car

Copy an entry in `CARS` and change it.

| Field | What it does |
| --- | --- |
| `top` | Top speed in metres per second |
| `acc` | Pull |
| `grip` | How tightly it turns |
| `drift` | How fast drifting fills the boost bar |
| `mass` | Weight in a crash. 1 is average, and Brute is 1.3 |
| `L` | Length, used for collisions |
| `wb` `tw` `wr` | Axle distance from the middle, wheel distance from the middle, wheel size |
| `body` | Rings from tail to nose: position, half width, floor, top |
| `cab` | The same, for the glass. `null` makes an open car |
| `roof` | Where the roof panel starts and ends |
| `lock` | `true` locks it until you finish the cup on the podium |

A new car also needs two small things elsewhere, under the same `id`: a silhouette in `SIDE`, for the menu, and a line in `PAN` that places its race number. Copying the ones from a similar car is fine to start with.
