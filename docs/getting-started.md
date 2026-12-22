# Getting started

Everything is in one file, [`index.html`](../index.html). There is nothing to install and nothing to build.

## Run it

```bash
python -m http.server 8000
```

Open <http://localhost:8000>, edit `index.html`, and refresh. Opening the file directly works too.

## Where things are

The script reads from top to bottom, and a comment marks each part.

| Section | What it holds |
| --- | --- |
| Icons | `ICON` for the buttons, `SIDE` for the four car silhouettes |
| Saved progress | `SAVE`: your car, settings, best laps, ghosts and the cup, kept in this browser |
| Cars and rivals | `PAINT`, `CARS` and `WHO` |
| Tracks | `TRACKS`, one entry per track |
| Shaders | The drawing style: colour bands, ink, shadows, lamps, road, sea and sky |
| Shape kit | `Kit` collects shapes into one mesh, `loft` turns rings into a body |
| Build a car | `carGeo` and `makeCar` |
| Props | Trees, houses, crowds, cones and everything else on the island |
| Build a track and its island | `buildTrack` |
| Smoke, sparks, confetti | `emit`, and the tyre marks |
| Driving | `drive`, the feel of the car |
| Collisions | `wall`, `boxes` and `knock` |
| Sound | Engine, tyres, impacts and three songs |
| Input, screens, race rules, cameras | What you'd expect from the names |

## Three easy first changes

1. **Go faster.** Raise `top` for Pip in `CARS`. It is in metres per second, so 55.5 is about 200 km/h.
2. **Make a longer race.** Change `laps` on a track.
3. **Make it bouncier.** Raise `hump` on a track. That is the height of its jump.

## Link to one track

Add the name to the address: `#harbour`, `#lemon` or `#light`.

## Start fresh

Progress is saved under one key. To clear it, run this in the browser console and refresh:

```js
localStorage.removeItem('saltline-1')
```

## Check your change

`tools/test.py` opens the game in a real browser, runs a cup and a time trial, tries phone sizes, crashes some cars and reports errors and frame rate. `tools/test_walls.py` drives into the walls 48 times and checks that the car always gets going again. Both need Python with Playwright, and they use Direct3D, so they are set up for Windows.

```bash
pip install playwright
playwright install chromium
python tools/test.py shots
python tools/test_walls.py
```
