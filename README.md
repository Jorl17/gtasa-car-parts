# Car Parts

More of TransFender's own parts for 24 cars that had few or none.

A script that builds a mod folder for GTA San Andreas. It is part of [my custom GTA San Andreas mod set](https://github.com/Jorl17/gtasa-mods), the way in which I play the game. That repository lists all the parts.

## What you need

- GTA San Andreas **1.0 US** (`gta_sa.exe`). Other versions have other addresses, and Steam and Rockstar copies must be downgraded first.
- [Mod Loader](https://github.com/thelink2012/modloader) and an [ASI loader](https://github.com/ThirteenAG/Ultimate-ASI-Loader).
- Your own copy of the game: the script takes the models from `models/gta3.img`. The models belong to Rockstar Games and are not in this repository.
- Python 3 with Pillow and NumPy.

## Install

1. Install everything under "What you need".
2. Run `build.py` as described under "Build". It writes a mod folder.
3. Put that folder into `modloader`.
4. Start the game. To remove it, delete the folder again.

I install my own setup with [App Recipes](https://github.com/Jorl17/app-recipes), my personal tool that puts a whole modded game together from a recipe. You do not need it for this add-on.

## Build

See the comment at the top of `build.py`.

## Licence

GNU General Public License, version 3, see [LICENSE](LICENSE). GTA San Andreas belongs to Rockstar Games, and the other mods to their authors. This project has no connection to them.
