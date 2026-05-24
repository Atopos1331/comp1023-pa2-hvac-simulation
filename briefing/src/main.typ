#import "@preview/touying:0.7.3": *
#import themes.aqua: *
#show: aqua-theme.with(
  aspect-ratio: "16-9",
  config-info(
    title: [COMP1023 PA2 Briefing Session],
    subtitle: [PA2: HVAC Simulation and Optimization System],
    author: [WONG, Lap Ming & CHEN, Yifu],
    date: [29th April, 2026],
    institution: [COMP 1023 Introduction to Python Programming],
  ),
)

#title-slide()

#outline()

= Prelude
- This PA is designed to help you practice building a larger Python program from smaller, well-defined pieces.
- You will work with:
  - Functions & Recursion
  - Classes & OOP
  - NumPy operations
  - Matplotlib

= Before You Start

*Python version requirement*
- Use *Python 3.14*
- Other versions may cause `encrypted_solution` import errors.

*Dependencies*
```bash
pip install -r requirements.txt
# or
pip install numpy==2.4.3 matplotlib==3.10.8 pygame-ce==2.5.7
```

*macOS users*
- Need to run `python fix/macos_fix.py` once.

*Working directory*
- First unzip, then work.
- Open the folder that contains `core/`, `app.py`, `main_cli.py`, `main_gui.py`.

#pagebreak()

*Demostration*
- How to install dependencies
- How to run the fix script for MacOS
- How to debug your code written in the modules using `python -m core.xx`

= How the Map Works


The map is a plain-text grid. Each character has a meaning:

#table(
  columns: 4,
  stroke: none,
  table.header[*Symbol*][*Meaning*][*Blocks flood-fill?*][*Thermal conductivity*],
  [`#`], [Normal wall], [Yes], [0.1],
  [`@`], [Insulating wall], [Yes], [0.0],
  [`*`], [Door], [Yes], [0.1 (closed) / 1.0 (open)],
  [`.`], [Unlabeled floor], [No], [1.0],
  [`A`-`Z`], [Labeled floor], [No], [1.0],
)

#block(height: 1fr)[
  #align(center + horizon)[
    #image(
      "floormap.jpg",
      width: 100%,
      fit: "contain",
    )
  ]
]

#pagebreak()

*Connected components & flood-fill*
- Floors are connected only orthogonally (up/down/left/right).
- `#`, `@`, and `*` break connections.
- Each connected group of floor cells becomes one *room*.
- If a component contains any `A`-`Z` labels → use the alphabetically smallest label.
- Otherwise → room type `'x'`.

#block(height: 1fr)[
  #align(center + horizon)[
    #image(
      "floormap.jpg",
      width: 100%,
      fit: "contain",
    )
  ]
]

#pagebreak()

*After parsing you get:*
- `walls`, `insulating_walls`, `doors`, `floors` boolean masks
- `room_types` (resolved room labels)
- `closed_doors_mask`

#block(height: 1fr)[
  #align(center + horizon)[
    #image(
      "floormap.jpg",
      width: 100%,
      fit: "contain",
    )
  ]
]

#pagebreak()

= Task Description
- Coding tasks to implement:
  - `1.1`, `1.2.1`, `1.2.2`, `1.3`
  - `2.1`, `2.2`
  - `4.1`
  - `5.1`, `5.2`, `5.3`
- Reading / given tasks to understand:
  - `4.2`, `4.3`
  - `5.4`, `5.5`, `5.6`
  - `3`, `6`
- Optional tasks for extra practice:
  - `7.1`, `7.2`, `7.3`
  - `8.1`, `8.2`, `8.3`
- *Broadcasting tasks*:
  - `1.3`, `5.1`, `5.2`, `5.3`

#pagebreak()

Task details
- Task 1: Parse the floor map into doors, walls, room types, and conductivity data.
- Task 2: Implement the AC unit's temperature-change and energy-consumption logic.
- Task 3: Read the `State` module to understand how data is shared across modules.
- Task 4: Simulate temperature updates using AC injection and diffusion.
- Task 5: Compute comfort, uniformity, energy, and total scores from the simulation state.
- Task 6: Read the `statistics` module to understand how to analyze and visualize the  results.
- Task 7 and Task 8: Optional optimization and end-to-end integration tasks.

Explanation of subtasks: referring to the task descriptions on the *#link("https://course.cse.ust.hk/comp1023/assignments/pa2/#task-description")[webpage]*.

#pagebreak()


== `1.1` `check_doors`

`check_doors(doors: np.ndarray, height: int, width: int, walls: np.ndarray) -> bool`

- Expected input: a boolean door mask, map dimensions, and the wall mask.
- Expected output: `True` if every door is placed correctly, otherwise `False`.

#pagebreak()

== `1.2.1` `_flood_fill`

`_flood_fill(r: int, c: int, height: int, width: int, visited: np.ndarray, walls: np.ndarray, doors: np.ndarray, grid: np.ndarray, component_cells: list[tuple[int, int]], component_labels: list[str]) -> None`

- Expected input: a starting grid cell plus the shared visited mask, map masks, raw grid, and the two output lists.
- Expected output: no return value; the function fills `component_cells` and `component_labels` in place.

#pagebreak()

== `1.2.2` `_assign_room_types`

`_assign_room_types(height: int, width: int, room_types: np.ndarray, visited: np.ndarray, walls: np.ndarray, doors: np.ndarray, grid: np.ndarray) -> None`

- Expected input: map dimensions, the output room-type array, helper visited mask, wall/door masks, and the raw grid.
- Expected output: no return value; the function writes resolved room labels into `room_types` in place.

#pagebreak()

== `1.3` `get_conductivity_mask`

`get_conductivity_mask(height: int, width: int, walls: np.ndarray, insulating_walls: np.ndarray, closed_doors_mask: np.ndarray) -> np.ndarray`

- Expected input: wall masks, insulating-wall mask, closed-door mask, and map dimensions.
- Expected output: an `H x W` float array of thermal conductivity coefficients.

#pagebreak()

== `2.1` `ACUnit.get_temperature_change`

`get_temperature_change(self) -> float`

- Expected input: one `ACUnit` instance with its current mode and power level.
- Expected output: the per-minute temperature delta applied by that AC unit.

#pagebreak()

== `2.2` `ACUnit.get_energy_consumption`

`get_energy_consumption(self) -> float`

- Expected input: one `ACUnit` instance with its current mode and power level.
- Expected output: the per-minute energy cost for running that AC unit.

#pagebreak()

== `4.1` `_ac_injection`

`_ac_injection(temperature_field: np.ndarray, ac_units: list[ACUnit]) -> tuple[np.ndarray, dict[str, float]]`

- Expected input: the current temperature grid and the list of AC units.
- Expected output: a new temperature grid plus a dictionary mapping AC names to energy used.

#pagebreak()

== `5.1` `_build_weight_lookup`

`_build_weight_lookup(room_weights: dict[str, float]) -> np.ndarray`

- Expected input: a dictionary mapping room-type letters to scoring weights.
- Expected output: a 256-element lookup array indexed by ASCII code.

#pagebreak()

== `5.2` `get_room_type_weight_mask`

`get_room_type_weight_mask(floor_map: FloorMap, room_weights: dict[str, float]) -> np.ndarray`

- Expected input: a floor map with resolved room types and the room-weight dictionary.
- Expected output: an `H x W` mask whose entries are the weight of each cell's room type.

#pagebreak()

== `5.3` `compute_comfort_score`

`compute_comfort_score(floor_map: FloorMap, room_weights: dict[str, float], setpoint_temp: float, temperature_field: np.ndarray) -> float`

- Expected input: the floor map, room weights, setpoint temperature, and current temperature grid.
- Expected output: a weighted comfort score as a single float.

= Testing and Grading
How to run tests:
```bash
python test/test_1_1.py
python test/test_5_3_broadcasting.py
python test/test_all.py
python test_optional/test_optional_all.py
```

- `test/` contains required task tests
- `test_optional/` contains optional practice tests

What the infrastructure checks:
- whether the returned values are correct
- whether you have accidental modified the input arguments (unless you are told to)
- whether there are *#link("https://course.cse.ust.hk/comp1023/assignments/pa2/#appendix-detailed-broadcasting-rules")[broadcasting rule]* violations for broadcasting tasks
- whether you have imported `encrypted_solution` in your own code (not allowed)

#pagebreak()

Task isolation:
- a bug in Task 1 will not automatically block Task 4 or Task 5 tests
- but inside one task family, your own functions still need to work together

Scoring scheme:
- each passed testcase is worth `1` point
- each public required test file has `5` cases
- each hidden required test file has `10` cases
- required total: `210` points
- optional tasks carry no score

Demonstration:
- How to run test files
- Example on each of the testing details (Return values, Parameter check, Broadcasting, Isolation)

#pagebreak()

= CLI and GUI Usage
Non-sample entry points:
- `main_cli.py`
- `main_gui.py`

Sample entry points:
- `main_cli_sample.py`
- `main_gui_sample.py`

Use non-sample versions to test your own codes, and use sample versions to watch the expected behavior.

To change the default map:
- edit `map.txt` (AC units are not part of `map.txt`)
- keep all rows the same width
- use only `#`, `@`, `*`, `.`, and `A`-`Z`
- every door must still satisfy Task 1.1

#pagebreak()

Run commands:
```bash
python main_cli.py
python main_gui.py
python main_cli_sample.py
python main_gui_sample.py
```

The GUI help panel:
- press `H`
- or click `HELP (H)`

Demonstration:
- How to run & use the CLI and GUI

#pagebreak()

= Asking for Help
Asking for help:
- Post on Piazza
- Ask in lab Q&A sessions

If you find any bug / issue in the provided code, please report it on Piazza with details.

= That's All!
*Thank you!*

*Q & A session*
