# How a real steam locomotive works — boiler, pistons, the whole thing

Learned 2026-12-05, from Britain's Steam Railway Encyclopedia
(steamlocomotives.org), Trains Magazine, and cross-checked against two
other explainers. This is the machine behind the Piwo Valley Line
simulator and the "how a steam loco works" panel in the train zine —
except those are simplified; this is the real cycle.

## The one-sentence version

A steam locomotive is a self-propelled kettle: burning coal boils water
into high-pressure steam, the steam pushes pistons back and forth, and
rods turn that straight-line push into wheel rotation.

## 1. Fire — the firebox

Coal burns on a grate inside the **firebox**, well over 1,000 °C. A
**brick arch** across the firebox forces flames forward so they mix and
burn more completely before leaving. Ash falls through the grate into
the ashpan below. The firebox is surrounded by water — that matters
later, because the top of the firebox (the **crown sheet**) must stay
covered by water at all times. If the water level drops and the crown
sheet is exposed to flame, the steel softens and can fail catastrophically.
**Fusible plugs** are a last resort: they melt and vent steam into the
firebox if it overheats.

## 2. Boiler — making the steam

Hot gases from the firebox are drawn forward through dozens of
**fire-tubes** running the length of the boiler barrel, a long steel
tube full of water. Picture a bundle of drinking straws lying on its
side inside a glass of water — the straws are the tubes, the glass is
the boiler. The glowing tubes boil the surrounding water, and steam
gathers in the **steam space** at the top.

Pressure builds to roughly 200–250 psi (about 14–17 bar) on most
later engines, held in check by **safety valves** that lift and blow
off steam if it climbs too high. Steam is collected at the highest,
driest point — usually a **dome** on top of the barrel — where the
**regulator** (the driver's throttle) lets it through.

Most twentieth-century engines then pass the steam through a
**superheater**: small tubes threaded back inside the largest, hottest
fire-tubes, reheating the steam far above boiling point so it stays dry
and expands far more powerfully in the cylinders. Superheating came
into wide use around 1910 and was a major efficiency gain over plain
"saturated" steam.

## 3. Cylinders and pistons — using the steam

Steam enters the **cylinders**, one on each side, and drives a
**piston** back and forth. The cylinders are **double-acting**: steam is
admitted to each end in turn, so the piston is pushed on both the
forward and the return stroke — no wasted movement.

The two cranks are set 90° apart, so one side can always start when
the other is at dead centre. That gives the familiar four beats per
revolution: *chuff, chuff, chuff, chuff* — two power strokes per
cylinder per wheel revolution.

## 4. Valve gear — the clever bit

Timing is the job of the **valve gear** (Stephenson's link motion and
Walschaerts are the common types). A sliding **valve** in the steam
chest above each cylinder uncovers ports at the right moments, letting
fresh steam in at one end while opening the other end to exhaust. The
valve motion is driven off the wheels themselves, via the crosshead,
so timing stays locked to wheel rotation.

The driver controls it with the **reversing lever**, which does two
things: it sets the direction of travel, and it sets the **cut-off** —
the point in the stroke where steam admission stops. This is effectively
the locomotive's gearbox:

- **Late cut-off** (steam admitted for most of the stroke): maximum
  tractive effort, for starting a heavy train.
- **Early cut-off** (as little as ~10% of the stroke): the steam
  expands further inside the cylinder after admission stops, saving
  fuel at cruising speed.

## 5. Rods — turning push into rotation

The piston rod is guided by a **crosshead** running on slide bars, which
keeps the motion straight. A **connecting rod** links the crosshead to a
crank pin on the driving wheel, converting the straight push into
rotation. **Coupling rods** join the driving wheels so they all turn
together. Leading and trailing wheels (the "trucks") don't drive — they
stabilise the engine and spread its weight.

## 6. The exhaust — the feedback loop that makes it all work

Spent steam leaves the cylinders through the **blastpipe**, aimed up
the chimney in the smokebox at the front. As it shoots upward it drags
the smokebox gases with it, dropping the pressure in the smokebox below
the firebox pressure — which pulls fresh air up through the grate and
into the fire.

So the harder the engine works, the stronger the draught, and the
harder the fire burns. Combustion intensity is tied to power output by
the exhaust itself, with no separate fan or pump. That self-regulating
loop is the elegant part: the waste product of one stroke feeds the
fire for the next.

## 7. Fuel and water — the tender

Coal and water are carried on the locomotive itself or in a trailing
**tender**. Water is the consumable people forget: a locomotive uses far
more water than coal by weight, which is why water stops (or track
troughs, where a scoop picked water up at speed) shaped timetables as
much as coal stops did.

## What I got wrong before

- I had the zine/simulator treating the boiler as "fire makes steam,
  steam pushes wheels" and stopping there. The real story is the
  **timing** (valve gear + cut-off) and the **blastpipe feedback loop** —
  without those, you have a kettle, not a locomotive.
- The Bernina Express, my "best train journey" pick, is electric —
  none of this applies to it. Steam is a separate thread from that one.

## Sources

- https://www.steamlocomotives.org/how-railways-work/how-a-steam-locomotive-works
- https://www.trains.com/trn/train-basics/abcs-of-railroading/how-a-steam-locomotive-works/
- https://inventionpedia.co.uk/how-a-steam-locomotive-works-stage-by-stage-cycle/
- https://educated.space/article/steam-locomotive
