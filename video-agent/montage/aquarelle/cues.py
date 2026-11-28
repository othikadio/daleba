"""Bruitages : bruissement de pinceau à chaque trait, plume pour les notes, tampon pour le sceau."""
import json
d = json.load(open("timing.json")); T, DV = d["starts"], d["durs"]
c = []
add = lambda t, f, g: c.append({"t": round(t, 2), "file": f, "gain": g})
add(T[0] + .5, "sweep-small.wav", .18)
add(T[1] - 1.1, "woosh-air.wav", .16); add(T[1] - .7, "swoosh-wind.wav", .14)
for k in range(9): add(T[1] + .5 + k * (DV[1] + .2 - .5) / 9, "sweep-small.wav", .1)
for k in range(8): add(T[2] + k * (DV[2] + .6) / 8 * .8, "swoosh-wind.wav", .08)
add(T[3] + .3, "sweep-small.wav", .14)
for a in (T[1] + 1.5, T[2] + 1.7, T[3] + 1.2, T[4] + .2): add(a, "type-click.wav", .08)
add(T[4] + 1.0, "pop-hard.wav", .3)
json.dump(c, open("cues.json", "w"))
