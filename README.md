# Car Parts

Lets you tune more cars at TransFender. 24 cars that had few or no parts there get more, for example the Sabre, the Banshee, the Buffalo, the Infernus and the Stretch. All parts are those that TransFender already sells in the original game: spoilers, bonnet and roof scoops, exhausts, side skirts, lights and nitro.

This is one part of [my custom GTA San Andreas mod set](https://github.com/Jorl17/gtasa-mods), the way in which I play the game.

## What you need

- GTA San Andreas **1.0 US** (`gta_sa.exe`). If you have the Steam or the Rockstar version, downgrade it to 1.0 US first.
- [Mod Loader](https://github.com/thelink2012/modloader).
- [Python 3](https://www.python.org) with [Pillow](https://github.com/python-pillow/Pillow) and [NumPy](https://github.com/numpy/numpy). A script takes the car models from your own copy of the game and adds the new parts. The models belong to Rockstar Games, so they are not in this repository.

## Install

1. Install everything under "What you need", and download this repository.
2. Set the environment variable `SA_GAME` to the folder with `gta_sa.exe`.
3. Make a new folder for the results, with two empty folders `out` and `img` in it.
4. Run these two commands in the folder of this repository. The second one must report `problems: []`.

       python build.py <folder for the results>
       python list.py <folder for the results>

5. Close the game. Make a new folder in `modloader`, for example `modloader/Car Parts`, and copy everything from `out` into it.
6. Start the game and drive one of the cars into TransFender.

To remove the parts, delete the folder in `modloader`.

When another mod replaces one of these car models or `carmods.dat`, only one of the two versions is used. The scripts read the files of the original game and not those in `modloader`.

I normally install my whole game with [App Recipes](https://github.com/Jorl17/app-recipes), my personal installer. You do not need it here.

## How it works

**The list of parts.** `data/carmods.dat` contains the parts that TransFender sells for each car. `list.py` adds the new parts and writes a new file. The lists of all other cars stay the same.

**Attachment points.** A part needs a named point in the car model, such as `ug_spoiler`, `ug_bonnet` or `ug_roof`. 13 of the cars do not have all points for their new parts. `build.py` adds the missing ones to a copy of the model. There, the height and the angle of the car body are measured at that place, so that the part is on the surface. The shape of the car does not change.

**The files:**

| File | Content |
|---|---|
| `spec.py` | the cars, their new parts and the places of the new points |
| `build.py` | adds the points, writes the models to `out`, and draws pictures of all parts to `img`. With names of cars after the folder, it builds only those |
| `list.py` | writes `carmods.dat` and checks it |
| `lib.py`, `geo.py` | read the files of the game |

## Tests

There is no separate test. `build.py` stops when a model has changed in any other way than by the new points. `list.py` checks that each part is sold at TransFender, that each car has the points for its parts, and that no part is missing. The pictures in `img` show each part on its car.

## Licence

GNU General Public License, version 3, see [LICENSE](LICENSE). GTA San Andreas belongs to Rockstar Games, and the other mods belong to their authors. This project has no connection to them.
