# How it works

## Driving

The game moves in fixed steps, 90 a second, whatever the screen is doing. That keeps the cars behaving the same on a slow machine and a fast one.

A car is a position, a heading and a forward speed, plus a sideways push and a spin that fade away after a knock. Steering turns the heading as far as grip allows at that speed. Drifting lets it turn more, costs a little speed and fills the boost bar.

The road is a curve cut into short pieces, and each car remembers which piece it is on. That gives its height, slope, distance from the middle and place in the race. When the road falls away faster than gravity can follow, the car flies.

## Collisions

**Car against car.** Both cars are treated as turned boxes. The game finds the shallowest overlap, separates them, then trades momentum at the point where they touched. A hit away from the middle also spins them. A heavy car moves less than a light one.

**Car against wall.** Each corner of the car is checked on its own. A glancing touch scrapes along with sparks, and a square one bounces.

**Loose things.** About 300 cones, tyres, bales, crates and barrels sit still until something hits them. Then each gets its own speed, spin and bounce, and goes back to sleep when it settles. They stay where they land until you race again.

**Damage.** Up to six dents are kept per car. The shader pushes the panels in around each one and darkens the paint. Enough damage makes the engine smoke, but the car never gets slower. A bad corner shouldn't end your race.

**Getting going again.** After a spin or a nose-first crash, holding the throttle swings the car back towards the road. This is part of steering help, so it switches off with it.

## Rivals

Rivals drive with the same controls and physics as you. Each looks ahead along a racing line worked out when the track is built, picks a speed for the coming corner, and moves over for slower traffic.

The three levels change how close they get to a car's real limits. Rivals also ease off by up to 7% when they are far ahead, and find up to 6% when they are far behind, so the field stays together.

## Shapes

`Kit` collects boxes, cylinders and other shapes into one mesh with a colour on every corner. `loft` joins rounded rings into a skin, which is how car bodies are made. The trees, houses and grass are each built once and drawn many times.

The island is a grid of heights. Near the road it follows the road, further out it rises into hills, and at the shore it drops into the sea.

## Light, shadow and ink

Light is cut into bands with a hard step between them. For shadows, the game draws the scene once from the sun's side, just around your car, and keeps only the depth. A surface further from the sun than that depth is in shadow.

The ink is a second copy of each solid, pushed out along its surface and drawn inside out, so only the rim shows.

At night, lamps and your headlights are added in visible rings. The nearest eight lamps count at any moment.

## Sound

Nothing is recorded. The engine is a few raw waves whose pitch follows the revs, tyres and wind are filtered noise, and impacts are short bursts shaped by how hard you hit. Each track has a small song with bass, chords and drums, played a note at a time as you race.

## Keeping up

The island is split into 25 areas, so what is behind you isn't drawn. If frames stay slow for a while, the game lowers its resolution by about a fifth, up to three times.
