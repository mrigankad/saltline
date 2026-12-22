<a href="https://mrigankad.github.io/saltline/"><img src="assets/readme/hero.webp" alt="Saltline: a red car leads the pack out of a corner on a sunny island, under strings of flags" width="100%"></a>

<p align="center">
  <a href="https://mrigankad.github.io/saltline/"><img src="https://img.shields.io/badge/play_it_live-FF4A36?style=for-the-badge" alt="Play it live"></a>
  <a href="https://threejs.org"><img src="https://img.shields.io/badge/three.js-r158-0B3440?style=for-the-badge&logo=threedotjs&logoColor=white" alt="three.js r158"></a>
  <img src="https://img.shields.io/badge/build_step-none-12A9B4?style=for-the-badge" alt="No build step">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-7A5CFF?style=for-the-badge" alt="MIT license"></a>
</p>

<p align="center">
  <b>A cel-shaded racing game that fits in one HTML file.</b><br>
  Four cars, three island tracks, five rivals and a cup to win.
</p>

<p align="center">
  <a href="#three-tracks">Tracks</a> ·
  <a href="#four-cars">Cars</a> ·
  <a href="#on-the-road">On the road</a> ·
  <a href="#controls">Controls</a> ·
  <a href="#how-it-is-drawn">How it's drawn</a> ·
  <a href="#run-it">Run it</a> ·
  <a href="#make-it-yours">Make it yours</a> ·
  <a href="#docs">Docs</a>
</p>

<img src="assets/readme/race.webp" alt="A race on Harbour Loop, from the starting lights into the first corners" width="100%">

There are no 3D models, pictures or sound files in the game. The cars, the island, the crowd and the engine note are all made by code when the page opens.

You can run a quick race, take on the three-race Island Cup, or go alone in time trial against the ghost of your best lap.

## Three tracks

Tap a card to open the game on that track.

<table>
  <tr>
    <td width="33%"><a href="https://mrigankad.github.io/saltline/#harbour"><img src="assets/readme/card-harbour.webp" alt="Harbour Loop in the morning, with a lighthouse behind the cars"></a></td>
    <td width="33%"><a href="https://mrigankad.github.io/saltline/#lemon"><img src="assets/readme/card-lemon.webp" alt="Lemon Pass in late sun, with a hill village and lemon trees"></a></td>
    <td width="33%"><a href="https://mrigankad.github.io/saltline/#light"><img src="assets/readme/card-light.webp" alt="Lighthouse Night after dark, with the lighthouse beam crossing the sky"></a></td>
  </tr>
  <tr>
    <td valign="top"><b>Morning.</b> Wide and quick, with a village around every other bend.</td>
    <td valign="top"><b>Late sun.</b> It climbs into the hills, then drops through the hairpins.</td>
    <td valign="top"><b>After dark.</b> Headlights on, flat out beside the sea.</td>
  </tr>
</table>

## Four cars

<img src="assets/readme/cars.webp" alt="The four cars on the start line: Comet, Brute, Vela and Pip" width="100%">

Each one comes in six colours. Comet stays locked until you finish the Island Cup on the podium.

## On the road

<table>
  <tr>
    <td width="50%"><img src="assets/readme/clip-drift.webp" alt="An open roadster sliding through a corner beside a yellow car"><br><b>Drift to earn boost.</b> Hold a slide through the corner and the bar fills up.</td>
    <td width="50%"><img src="assets/readme/clip-boost.webp" alt="A red car boosting past two rivals at night"><br><b>Spend it on the straights.</b> Tuck in behind a rival first and they pull you along.</td>
  </tr>
  <tr>
    <td><img src="assets/readme/clip-crash.webp" alt="Two cars hitting each other side on, with sparks and smoke"><br><b>Hit things properly.</b> Weight and angle decide who spins. Panels crumple and engines start to smoke.</td>
    <td><img src="assets/readme/clip-props.webp" alt="A car ploughing through crates of lemons at the roadside"><br><b>Leave a mess.</b> Cones, tyres, hay bales, barrels and crates of lemons all go flying.</td>
  </tr>
</table>

## Controls

| Do this | Keyboard | Gamepad |
| --- | --- | --- |
| Steer | Left and right arrows, or A and D | Left stick or D-pad |
| Accelerate, brake | Up and down arrows, or W and S | Right and left trigger |
| Drift | Space | A or right bumper |
| Boost | Shift | X or B |
| Change camera | C | |
| Back to the road | R | |
| Pause | Esc or P | Start |

On a phone, the throttle is automatic and the buttons are on screen. Steering help is on by default, and you can turn it off in the pause menu.

**For a perfect launch,** press the throttle as the lights turn green, not before.

## How it is drawn

<img src="assets/readme/stages.webp" alt="Four stages of the same view: wireframe shapes, flat colour with ink outlines, banded light with shadows, and the finished frame with smoke and grass" width="100%">

These are real captures of each stage, taken from the running game.

1. **Shapes.** A car is a few rings joined into a skin. The road is one curve, and the island rises around it.
2. **Ink.** A second copy of each solid, pushed out slightly and drawn inside out, leaves a dark line around every edge.
3. **Light.** The sun falls in hard bands rather than smooth shading, and shadows follow the car you're driving.
4. **Life.** Tyre smoke, swaying grass, a crowd that jumps and balloons overhead.

At 1280 × 720 it ran at about 60 frames per second on all three tracks, on a laptop with integrated AMD Radeon graphics. If a machine can't keep up, the game lowers its resolution a little. [How it works](docs/how-it-works.md) covers the details, including the collisions.

## Run it

Download [`index.html`](index.html) and open it. That's the whole game.

To work on it with a local server:

```bash
git clone https://github.com/mrigankad/saltline.git
cd saltline
python -m http.server 8000
```

Then open <http://localhost:8000>. You need a browser with WebGL, plus a connection the first time so three.js and the fonts can load.

## Make it yours

A track is a list of points and a palette. Move a point and the road, the hills, the walls and the rivals' racing line all follow:

```js
{id:'harbour', name:'Harbour Loop', note:'Morning. Wide and quick',
 laps:3, hill:16, village:.62, lemon:.12, cyp:.35, palm:.7,   // how high, how built up, which trees
 pts:[[-60,172,4],[60,174,4],[150,150,5], /* ... */],         // right, down the map, height
 c:{top:'#2f8fe0', mid:'#7fd0f0', road:'#6f7f8c', /* ... */}, // sky, light, grass, sea
 sun:[-.5,.78,.38], night:0}
```

[Build a track](docs/build-a-track.md) explains every field. It also shows how to add a car of your own.

## Icons included

<img src="assets/readme/icons.webp" alt="The Saltline app icon with 32 small icons and four car silhouettes" width="100%">

All 36 are in [`assets/icons`](assets/icons) as plain SVG files, under the same license. They take their colour from the text around them when you paste them into a page.

## Docs

| Read this | When you want to |
| --- | --- |
| [Getting started](docs/getting-started.md) | Find your way around the code and make a first change |
| [Build a track](docs/build-a-track.md) | Add your own track or car |
| [How it works](docs/how-it-works.md) | Understand the driving, collisions, rivals, light and sound |
| [Contributing](CONTRIBUTING.md) | Send a track, a fix or an idea |

## Credits

Made by [Mriganka Dey](https://github.com/mrigankad), who also made [The Lint Trap](https://github.com/mrigankad/the-lint-trap) and [Hanami Pass](https://github.com/mrigankad/hanami-pass). Built with [three.js](https://threejs.org), with lettering in [Anybody](https://fonts.google.com/specimen/Anybody) and [Figtree](https://fonts.google.com/specimen/Figtree).

The island, the cars and the sponsors on the walls are all made up.

Released under the [MIT License](LICENSE).
