# Hijack City

[![Hijack City • A photographer on the waterfront beneath the twin towers](docs/title.jpg)](https://zombico.github.io/hijack-city-mojulo-demo/)

**[Play in your browser](https://zombico.github.io/hijack-city-mojulo-demo/)** · [Built with Mojulo](https://github.com/zombico/mojulo)

Hijack a job for the afternoon. Pick up the bin truck, run a bus route or take a camera out to a construction site. Your work changes the district. Buses clear queues, couriers restock shops and inspection reports move construction forward. Vince’s story is there if you want it.

## Your first shift

Open the phone with **P**. Use **Q** and **E** to switch tabs, **↑** and **↓** to browse, and **Enter** to subscribe or take a job. Close the phone with **P** and follow the guide. Already behind the wheel? Jobsified puts shifts that match your vehicle first.

| Phone tab | What to try |
| --- | --- |
| Jobsified | Choose among 11 shifts, from street sweeping to emergency calls. |
| Field Notes | Inspect a building, cover the morning bus route or photograph a storefront. |
| TaskFu | Collect a passenger and drive them to their destination. |
| Placeholder Staffing | Check in at Synergetics Tower and take a desk shift. |
| CityLine 311 | Pick up a work order at City Hall and repair a neighbourhood problem. |
| Contacts | Follow messages from people you meet in the district. |

## Take a story back to the office

1. Pick the construction inspection in **Field Notes**. Walk to the site and press **C** on foot.
2. Frame the upper structure with the arrow keys and zoom with **+ / −**. Press **Enter** to take a photo. Walk around the building for a second view at least 35° from the first.
3. Press **A** in the camera to review the album. **Delete** removes a shot for a retake. **C** closes the camera.
4. Return to the office desk, attach both photos, select Construction, add a caption and approve the stage. The pictures stay in the game.

## Getting around

| Keys | Action |
| --- | --- |
| W A S D | Walk, or accelerate, steer and brake while driving |
| E | Enter a nearby vehicle or get out after stopping |
| F | Work at a stop as prompted |
| Page Up / Page Down | Scroll the open phone |
| Esc | Back out of a menu or pause |

## Run locally

Use a current desktop browser with hardware acceleration, WebGL 2 and gzip support through `DecompressionStream`. The first visit downloads the district and shared 3D assets. From this repository’s root, run

```sh
python3 -m http.server 8000
```

Open [localhost:8000](http://localhost:8000/). Use HTTP so the browser can fetch the shared figures and geometry. The game runs from static files with no CDN or backend.

## Inside the export

The [source world](source/hijack-city.json) uses seed 2 and the civilian opening in [Mojulo cbbca99](https://github.com/zombico/mojulo/tree/cbbca99497e279684bf1177a8112d28c2a6ddec1). The title and loading illustrations depict a fictional waterfront. The playable district is procedurally generated.

- `game.html` runs the menus, saves and transitions.
- `levels/` contains the district and eight interiors.
- `assets/` holds shared geometry, figures and audio.
- `recipe/` contains the [game manifest](recipe/game.json) and each level’s recipe.

To rebuild, use the linked Mojulo revision. Pass the source world to `design_game` with ref `hijack-city`, run the build and call `export_game` with ref `hijack-city-game`. To package that export for this demo, run the following from a clean checkout of this repository with Python 3.9 or newer.

```sh
python3 tools/pack.py /path/to/hijack-city-game
```

This replaces the generated pages, recipes and shared assets. The script splits large data files into compressed chunks in `assets/banks/` and keeps the existing three MP3 tracks. Serve the result over HTTP as above.
