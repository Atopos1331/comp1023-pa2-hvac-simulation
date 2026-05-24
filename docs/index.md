# Honor Code

We value academic integrity very highly. Please read the [Honor Code](https://course.cse.ust.hk/comp1023/#honorcode) section on our course webpage to ensure you understand what plagiarism is and the penalties. The following are some of the highlights:

Do NOT try your luck. We use sophisticated plagiarism detection software to detect plagiarism. We also manually review the code for potential cases.

The penalty, for both the copier and the person copied, is not just receiving a zero on the assignment. Please read the Honor Code thoroughly.

Serious offenders will be removed from the course immediately, and the department and university may take additional disciplinary action, up to and including expulsion.

# Objectives and Intended Learning Outcomes

The purpose of this programming assignment is not only to let you "make something run". It is meant to help you practice how a larger Python program is built from smaller parts.

After completing this assignment, you should be more confident with the following:

1. Breaking a larger problem into functions, classes, and modules.
2. Reading an existing code base and finding where a change should be made.
3. Passing data explicitly instead of hiding logic inside one large method.
4. Using classes to model real objects such as maps, simulation states, and AC units.
5. Using NumPy arrays for data processing instead of writing slow Python loops for every cell.
6. Understanding how simulation, scoring, statistics, and optimization can work together in one system.
7. Debugging with targeted test files instead of guessing.
8. Preserving data correctly with copying, especially when testing many possible solutions.

# Review

This section is a gentle review of ideas that will appear again and again in the assignment. If some parts feel unfamiliar, it is worth revisiting your lecture notes first.

## 1. Functions

In Python, a function is a named block of reusable code. You give it some inputs, it does one clear job, and it may return a result.

```python
def add(x: int, y: int) -> int:
    return x + y

result = add(3, 4)
print(result)  # 7
```

Good functions in this assignment usually have one main responsibility. For example:

- one function parses a map
- one function computes one score
- one function performs one simulation step

That is much easier to test than putting everything into one huge function.

## 2. Classes and Objects

Classes are useful when many pieces of data belong together. For example, one AC unit has a name, a position, a mode, and a power level. It is much more natural to store those values in one object than in several separate variables.

```python
class ACUnit:
    def __init__(self, name: str, row: int, col: int):
        self.name = name
        self.row = row
        self.col = col
```

In this assignment:

- `FloorMap` represents the building layout.
- `ACUnit` represents one air conditioner.
- `State` represents the full simulation snapshot at one moment.
- `Simulator`, `Scoring`, `Statistics`, and `Optimizer` each provide one family of operations on that data.

When you see `self.something`, it means "use the data that belongs to this object".

## 3. NumPy and Broadcasting

The project uses NumPy because many tasks work on full 2D grids of numbers. NumPy lets you update many cells at once.

```python
import numpy as np

temp = np.array([[25.0, 26.0], [27.0, 28.0]])
new_temp = temp + 1.5
```

That single expression updates all four cells.

In this handout, using NumPy usually involves broadcasting, masking, indexing, and reduction functions instead of Python loops that touch one cell at a time.

Common NumPy ideas you will use:

- boolean masks
- broadcasting
- array indexing

## 4. Copying Data Correctly

Many beginners accidentally modify the original object when they only meant to test an idea. This assignment checks for that.

```python
state2 = state1.copy()
```

If you optimize or simulate using the same object again and again without copying it when needed, you can destroy the original data and make later results wrong.

## 5. Reading Module Structure

This project is split across many files. That is normal for larger Python programs.

- A package is a folder, such as `core/` or `gui/`.
- A module is a file such as `core/simulation.py`.
- An import, such as `from core import Simulator`, lets one module use code from another module.

A very important survival skill in this PA is learning to ask:

- Which file owns this data?
- Which file computes this value?
- Which layer am I supposed to edit?

# Introduction

![Introduction overview](assets/images/intro.jpg){ .hero-image }

Have you ever walked out of a freezing room into a sweltering hallway and wondered if the building's air conditioning was set up completely wrong? Imagine you are managing a building and want to figure out the smartest way to keep the space comfortable without wasting money on electricity.

This programming assignment guides you through building a software program that does exactly that. Step by step, you will create a system that takes a simple text drawing of a floor plan and turns it into a living, breathing thermal simulation.

To build this system, we will answer six practical questions. Each question corresponds to a core piece of the software you are going to write:

- Mapping: How do we teach a computer to "read" a floor plan—recognizing solid walls, open doors, and the difference between a busy hallway and a VIP room?
- AC Configuration: How do we digitally model air conditioners so we can place them in a room and tell them to blow hot or cold air?
- Simulation: When an AC is turned on, how does that chill actually spread through the air and leak through open doors minute by minute?
- Scoring: How do we mathematically judge if a setup is "good," balancing human comfort against the energy bill?
- Statistics: How can we translate thousands of invisible temperature changes into clear visual charts and summaries?
- Optimization: Instead of a human manually guessing the best AC settings, can the program automatically search for the smartest layout on its own?

In everyday language, this system will read a map, track the heat, let you control the ACs, and evaluate how well you did. It will also show you the same underlying model through both a text-based command-line interface (CLI) and a visual, click-and-drag graphical user interface (GUI).

If you are seeing this PA for the first time, the GUI demos below are the quickest way to build your intuition. They are not separate tasks you have to code from scratch; rather, they are visual examples of the exact same Python system that you will be implementing.

## A Guided Tour of the System

### 1. Start with the map

Everything begins with the floor map. The system reads a text-based layout and turns it into a structured building model: which cells are walkable, where the walls are, which doors connect rooms, and how the whole space is partitioned.

This is also where you first get a feel for interaction. Opening or closing a door is not just a visual change—it changes the physical connectivity, which later dictates how temperature can spread.

**Demo: door interaction and map display**

<video class="pa-video" controls preload="metadata"><source src="assets/images/map.mp4" type="video/mp4">Door interaction and floor-map overview</video>

### 2. Add AC units and configure them

Once the map exists, the next question is straightforward: where should the AC units go, and how should they behave? In the GUI, you can place units into the building and adjust their settings. Under the hood, that means the system now has concrete objects with positions, modes, and power levels.

This is the first moment where the project starts to feel like a real control system. The map provides the environment, and the AC units become the actions we can take inside that environment.

**Demo: placing an AC and adjusting AC settings**

<video class="pa-video" controls preload="metadata"><source src="assets/images/ac.mp4" type="video/mp4">AC placement and setting adjustment</video>

### 3. Run the simulation and watch the heat move

After that, the core simulation takes over. Given the current building layout, the door states, and the active AC configuration, the simulator advances the world step by step. Temperatures do not jump magically to the final answer. They evolve over time, which is why the system can model both short-term changes and longer runs.

This is one of the most important ideas in the whole PA: the state at one moment leads to the next state, and a full run is built from many small updates.

**Demo: simulating AC temperature treatment and diffusion over multiple steps**

<video class="pa-video" controls preload="metadata"><source src="assets/images/simulation.mp4" type="video/mp4">Simulation timeline and temperature diffusion</video>

### 4. Evaluate the result with scoring

Once a simulation has produced a result, the system needs a way to judge it. A configuration that cools aggressively may improve comfort but waste energy. A configuration that saves power may leave key rooms too warm. The scoring module is where those tradeoffs become measurable.

The GUI score display gives you a quick summary of the current outcome. It is useful for intuition, even though the actual scoring logic is implemented in the core layer rather than explained visually in the interface.

**Demo: score display in the GUI**

<video class="pa-video" controls preload="metadata"><source src="assets/images/scoring.mp4" type="video/mp4">GUI score display</video>

### 5. Inspect the data through statistics

A single final score is useful, but it is not the whole story. Sometimes you want to know how temperatures are distributed, how a room behaves over time, or whether one configuration is consistently better than another. That is the role of the statistics component.

In other words, scoring answers "how good is this result?", while statistics helps answer "what exactly happened?".

**Demo: statistics features**

<video class="pa-video" controls preload="metadata"><source src="assets/images/statistics.mp4" type="video/mp4">Statistics view and data summary</video>

### 6. Let the system search for better solutions

Once simulation, scoring, and statistics are in place, optimization becomes meaningful. Instead of manually trying one AC layout after another, the optimizer can explore candidate configurations and look for stronger ones according to the scoring rules.

This is where the project becomes especially interesting: the program is no longer only simulating a building state. It is using the simulation as part of a search process to make better decisions.

**Demo: optimization workflow**

<video class="pa-video" controls preload="metadata"><source src="assets/images/optimization.mp4" type="video/mp4">Optimization demo</video>

## What the Whole Project Is Really Doing

Seen from end to end, the workflow is simple and coherent:

1. Read and understand a map.
2. Build an initial simulation state.
3. Let the simulator evolve that state over time.
4. Measure the outcome with scoring.
5. Summarize the behavior with statistics.
6. Optionally search for better AC placements and settings with optimization.
7. Expose the same core logic through both CLI and GUI interfaces.

So, although the assignment is split into many files and tasks, it is really telling one story from beginning to end. You are building the pieces of a system that can understand a building, simulate its thermal behavior, and support better control decisions.

Even if you mainly work through the code and tests, the GUI is still valuable because it makes the system easier to see. When a door opens, a temperature field changes, or a score updates, you can immediately connect the code you wrote to a visible effect on the screen.

# Before You Start

!!! danger "Read This Section Carefully"
    This section is **very important**. Please read it carefully before you start working on the PA.


This project should be run with **Python 3.14** and a few third-party libraries.

!!! warning "Python Version Requirement"
    Please use **Python 3.14** for this assignment. The encrypted reference implementation in `encrypted_solution/` is tied to the distributed runtime files, and using a different Python version may cause import errors such as `DLL load failed while importing pyarmor_runtime`.


Current dependency versions in `requirements.txt`:

```text
numpy==2.4.3
matplotlib==3.10.8
pygame-ce==2.5.7
```

You are strongly encouraged to use a virtual environment.

```bash
python -m venv .venv
```

You should install the dependencies inside the terminal before starting. You can install everything listed in `requirements.txt`:

```bash
pip install -r requirements.txt
```

Alternatively, you can type the requirements manually:

```bash
pip install numpy==2.4.3 matplotlib==3.10.8 pygame-ce==2.5.7
```

Important notes:

- **Only the GUI layer depends on `pygame-ce`.**
- **If `pygame-ce` fails to install on your machine, you can still complete almost all of the assignment by working on `core`, `app.py`, and the test files.**
- **The sample programs depend on `encrypted_solution`, which will be introduced later.**

!!! warning "macOS Users"
    If you are using macOS, run `python fix/macos_fix.py` in `pa2_skeleton/` so that the `encrypted_solution` module can load correctly.


## About `encrypted_solution`

The folder `encrypted_solution/` contains an encrypted and obfuscated reference implementation of the core system. It exists to power:

- `main_cli_sample.py`
- `main_gui_sample.py`
- sample behavior comparisons inside tests

Think of `encrypted_solution` as a **locked answer key** that the testing system uses to check your work. You cannot view its code, import it into your own solution, or delegate tasks to it. You should only treat it as a **black-box example library**, not as a shortcut.

Important warning:

- **Do not import `encrypted_solution.core` inside your own solution.**
- **Do not try to delegate your tasks to the sample library.**
- **Do not try to reverse-engineer or depend on the encrypted files.**

## Recommended Working Directory

Open the project root folder in VS Code. In other words, the folder you open should be the folder that directly contains:

```text
core/
bridge/
gui/
app.py
main_cli.py
main_gui.py
```

For this project, that folder is `pa2_skeleton/`.

This avoids many path and import problems.

## Running Core Modules Directly

Some files in `core/` use package-relative imports such as `from .state import ...`. Because of that, if you add your own temporary `if __name__ == "__main__":` debug code inside a core module, you should run it with the `-m` style from the project root.

Correct:

```bash
python -m core.simulation
python -m core.scoring
python -m core.state.floor_map
```

This will raise import errors in this project:

```bash
python core/simulation.py
```

## Test Isolation

Before you start coding, it is useful to know one testing design choice in this PA: many tests isolate one task family at a time, so a bug in one part does not automatically block every later test. A more detailed explanation appears later in [Task Isolation in Testing](#task-isolation-in-testing).

## Broadcasting Rules

Some tasks have separate broadcasting tests, such as `test_5_1_broadcasting.py`, `test_5_2_broadcasting.py`, and `test_5_3_broadcasting.py`.

Those tests do more than check numerical correctness. They also check whether you used the intended NumPy style and whether your implementation is reasonably efficient. The full rules are collected in [Appendix: Detailed Broadcasting Rules](#appendix-detailed-broadcasting-rules).

## Input Mutation Rule

The test runner compares the input arguments before and after a function call. Unless a task clearly says that a function should modify an input object, you should assume that unexpected input mutation is a mistake.

Typical safe habits:

- use `.copy()` when you need a new NumPy array
- use `state.copy()` when testing possibilities
- do not modify lists or dictionaries that were passed in unless the task explicitly says to do so

# Task Description

**Coding tasks to implement:** `1.1`, `1.2.1`, `1.2.2`, `1.3`, `2.1`, `2.2`, `4.1`, `5.1`, `5.2`, `5.3`

**Reading / given tasks that you should study alongside the coding tasks:** `3`, `4.2`, `4.3`, `5.4`, `5.5`, `5.6`, `6`

The reading tasks are not just extra background. They explain data flow and the provided logic that your coding tasks need to work with. If you want the broader architecture and map background later, see [Appendix: How the Map Works](#appendix-how-the-map-works) and [Appendix: Architecture and Background](#appendix-architecture-and-background).

## Task 1: Floor Map Parsing and Spatial Metadata

Task module: `core/state/floor_map.py`

This module reads the raw text map and turns it into the spatial metadata that the whole PA depends on: raw character grid, masks for walls / floors / doors, resolved `room_types`, `closed_doors_mask`, and later the conductivity mask used by simulation. This is also where connected components and flood fill first appear, so Task 1 is the foundation for simulation, scoring, statistics, optimization, CLI, and GUI.

Coding tasks in this section: `1.1`, `1.2.1`, `1.2.2`, `1.3`

The work is done in module-level functions, while the `FloorMap` methods are wrappers that pass in the relevant `self` data.

!!! warning "Read This Before Task 1"
    Before you start Task 1, please read [Appendix: How the Map Works](#appendix-how-the-map-works) first. That appendix explains the map symbols, connected components, flood fill, resolved room labels, and the internal arrays built by `FloorMap`.


### Task 1.1 - `check_doors(...)`

!!! note "Coding Task"
    This is a **coding task**. You need to implement the required logic yourself.


???+ info "🧩 Task 1.1 Details (Coding Task — click to collapse)"

    Wrapper method: `FloorMap.check_doors()`

    Validate that every door cell satisfies the placement rule: it must have walls or other doors on exactly two opposite sides.

    Conceptual algorithm:

    ```text
    For each grid cell (r, c) where doors[r, c] is True:
        check the four orthogonal neighbours
        count how many in-bounds neighbours are blocked
        if the count is not exactly 2 -> invalid
        if the two blocked sides are not opposite -> invalid
    If every door passes, return True
    ```

    A valid door must have one of these blocked patterns:

    - up and down blocked
    - left and right blocked

    Invalid examples:

    - only one blocked side
    - three blocked sides
    - four blocked sides
    - two blocked sides that form an L-shape, such as up + left

    Example:

    ```text
    # # #
    # A *
    # # #
    ```

    For the door at `(1, 2)`:

    - up = `#` -> blocked
    - down = `#` -> blocked
    - left = `A` -> not blocked
    - right = out of bounds -> ignored

    This door is valid because the blocked pair is up + down, which is opposite.

    Important details:

    - out-of-bounds neighbours are skipped, not automatically treated as blocked
    - a neighbouring cell counts as blocked if it is a wall in `walls` or a door in `doors`
    - the function returns one final boolean for the whole map

    Args:

    - `doors`: H x W boolean array, where `doors[r, c]` is `True` exactly when `(r, c)` is a door cell
    - `height`, `width`: map dimensions
    - `walls`: H x W boolean array for structural wall cells, including insulating walls



### Task 1.2.1 - `_flood_fill(...)`

!!! note "Coding Task"
    This is a **coding task**. You need to implement the required logic yourself.


???+ info "🧩 Task 1.2.1 Details (Coding Task — click to collapse)"

    Wrapper method: `FloorMap._flood_fill()`

    Recursively explore all floor cells reachable from `(r, c)` and collect their coordinates and any `A`-`Z` labels into the caller-provided lists.

    Conceptual algorithm:

    ```text
    If (r, c) is out of bounds, already visited, or blocked: return.
    Mark (r, c) as visited; append to component_cells.
    If grid[r, c] is 'A'..'Z': append to component_labels.
    Recurse on the four orthogonal neighbours.
    ```

    Both open and closed doors count as blocked and are never added to a component.

    Example:

    ```text
    grid:
        # # # # # #
        # A . # B #
        # # # # # #
    ```

    Calling `_flood_fill(1, 1, ...)` works like this:

    - `(1,1)` is in bounds, unvisited, and not blocked
    - mark `(1,1)` visited
    - append `(1,1)` to `component_cells`
    - `grid[1,1] == 'A'`, so append `'A'` to `component_labels`

    Then recurse:

    - up `(0,1)` -> blocked -> return
    - down `(2,1)` -> blocked -> return
    - left `(1,0)` -> blocked -> return
    - right `(1,2)` -> floor -> recurse

    At `(1,2)`:

    - append `(1,2)` to `component_cells`
    - `grid[1,2] == '.'`, so no label is appended

    Final result:

    - `component_cells = [(1,1), (1,2)]`
    - `component_labels = ['A']`

    Important contract:

    - this function only explores one component
    - it does not decide the final room type
    - it only gathers cells and labels for the caller
    - a cell is treated as blocked when it is a wall in `walls` or a door in `doors`

    Args:

    - `r`, `c`: starting grid coordinates
    - `height`, `width`: map dimensions
    - `visited`: H x W boolean array tracking explored cells
    - `walls`: H x W boolean array for structural wall cells
    - `doors`: H x W boolean array for door cells
    - `grid`: raw character grid
    - `component_cells`: accumulates `(r, c)` of reachable cells
    - `component_labels`: accumulates `A`-`Z` labels found in the component



### Task 1.2.2 - `_assign_room_types(...)`

!!! note "Coding Task"
    This is a **coding task**. You need to implement the required logic yourself.


???+ info "🧩 Task 1.2.2 Details (Coding Task — click to collapse)"

    Wrapper method: `FloorMap._assign_room_types()`

    Assign a room type label to every non-wall, non-door cell by flood-filling each connected floor component.

    Conceptual algorithm:

    ```text
    For each unvisited, non-blocked cell (r, c):
        call _flood_fill to collect all cells and labels in that component
        room_type = min(labels) if labels exist, else 'x'
        assign room_type to every cell in the component
    ```

    Walls and doors are never entered and permanently keep room type `x`.

    Unlabelled floor components also resolve to `x`; the separate `visited` array is necessary because:

    - unprocessed cells initially look like `x`
    - processed unlabeled floor cells also end up as `x`

    So `visited` tells you whether a cell has already been handled.

    Example:

    ```text
    grid:
        # # # # # #
        # A B # C #
        # # # # # #
        # . . . . #
        # # # # # #
    ```

    This gives three components:

    - Component 1: cells `[(1,1),(1,2)]`, labels `['A', 'B']` -> room type `A`
    - Component 2: cells `[(1,4)]`, labels `['C']` -> room type `C`
    - Component 3: cells `[(3,1),(3,2),(3,3),(3,4)]`, labels `[]` -> room type `x`

    Args:

    - `height`, `width`: map dimensions
    - `room_types`: output H x W array to fill
    - `visited`: H x W boolean helper array
    - `walls`: H x W boolean array for structural wall cells
    - `doors`: H x W boolean array for door cells
    - `grid`: raw character grid



### Task 1.3 - `get_conductivity_mask(...)`

!!! note "Coding Task"
    This is a **coding task**. You need to implement the required logic yourself.


???+ info "🧩 Task 1.3 Details (Coding Task — click to collapse)"

    Wrapper method: `FloorMap.get_conductivity_mask()`

    Build the thermal conductivity array used by the diffusion step.
    Broadcasting needed to get full marks.

    Each cell gets a conductivity coefficient:

    - floor -> `1.0`
    - normal wall -> `0.1`
    - insulating wall -> `0.0`
    - closed door -> `0.1`
    - open door -> `1.0`

    Conceptual algorithm:

    ```text
    Start with all cells equal to 1.0.
    Set walls to 0.1.
    Set insulating walls to 0.0.
    Set all currently closed door cells to 0.1.
    ```

    Example:

    ```text
    # # @
    # A *
    # # @
    ```

    If the door is closed, the row behaves like:

    ```text
    0.1 0.1 0.0
    0.1 1.0 0.1
    0.1 0.1 0.0
    ```

    If the door is open:

    ```text
    0.1 0.1 0.0
    0.1 1.0 1.0
    0.1 0.1 0.0
    ```

    That change is what later lets heat flow more easily through an open doorway.

    Args:

    - `height`, `width`: map dimensions
    - `walls`: boolean mask of all wall cells
    - `insulating_walls`: boolean mask of `@` cells only
    - `closed_doors_mask`: boolean mask of currently closed door cells

    Returns:

    - H x W float array of conductivity coefficients



## Task 2: AC Unit Logic

Status: **coding task**

Task module: `core/state/ac.py`

This module defines the `ACUnit` data model itself. It stores one AC's identity, grid position, operating mode, power level, and the helper logic for converting those settings into temperature change and energy use.

Coding tasks in this section: `2.1`, `2.2`

Task 2 is the one coding task that stays inside the class itself. `ACUnit` does not use the wrapper pattern.

### Task 2.1 - `ACUnit.get_temperature_change`

!!! note "Coding Task"
    This is a **coding task**. You need to implement the required logic yourself.


???+ info "🧩 Task 2.1 Details (Coding Task — click to collapse)"

    Calculate the temperature change applied at the AC's own grid cell for one simulated minute.

    Conceptual algorithm:

    ```text
    If mode is MODE_OFF or power_level == 0: return 0.0
    delta = power_level * TEMP_CHANGE_PER_LEVEL
    If mode is MODE_COOL: return -delta
    If mode is MODE_HEAT: return +delta
    ```

    Examples:

    - cool, power 2 -> `-2.0`
    - heat, power 3 -> `+3.0`
    - off -> `0.0`



### Task 2.2 - `ACUnit.get_energy_consumption`

!!! note "Coding Task"
    This is a **coding task**. You need to implement the required logic yourself.


???+ info "🧩 Task 2.2 Details (Coding Task — click to collapse)"

    Calculate the energy consumed by this AC unit for one simulated minute.

    Conceptual algorithm:

    ```text
    If mode is MODE_OFF or power_level == 0: return 0.0
    Return power_level * ENERGY_COST_PER_LEVEL
    ```



## Task 3: Read and Understand `core.state.state`

Status: **reading task**

Task module: `core/state/state.py`

!!! info "Reading Task"
    This is a **reading task**. This module stores one complete simulation snapshot, and almost every later module passes `State` objects around. Understanding it early will make Tasks 4, 5, 7, and 8 much easier.


??? info "📖 Task 3 Details (Reading Task — click to expand)"

    What `State` stores:

    - `floor_map`: the parsed building layout
    - `temperature_field`: current temperature at every cell
    - `ac_units`: list of AC objects and their settings
    - `outdoor_temp`: outdoor boundary temperature
    - `setpoint_temp`: target comfort temperature
    - `room_weights`: importance weight of each room type
    - `energy_dict`: per-minute energy usage per AC
    - `score`: `(total, comfort, uniformity, energy)`

    ### `State.copy()` 

    Optimization and testing often need to:

    - try one candidate configuration
    - simulate it
    - inspect the score
    - then try another candidate from the same starting state

    If you mutate the original state directly, later evaluations will start from the wrong data.

    That is why `State.copy()`:

    - shares the `floor_map` reference
    - copies the NumPy temperature array
    - copies each AC with `ac.copy()`
    - copies dictionaries such as `room_weights` and `energy_dict`
    - copies the score tuple

    Why is `floor_map` shared but the others copied?

    - `floor_map` is treated as static layout data
    - the temperature field, AC settings, energy usage, and scores all change over time



## Task 4: Simulation Engine

Status: **partly coding task, partly given**

Task module: `core/simulation.py`

This module updates the temperature field over time. It combines direct AC effects, conductivity-aware diffusion, and the full minute-by-minute simulation step, so it is where the physical behavior of the system starts to become visible.

Coding tasks in this section: `4.1`

### Task 4.1 - `_ac_injection(...)`

!!! note "Coding Task"
    This is a **coding task**. You need to implement the required logic yourself.


???+ info "🧩 Task 4.1 Details (Coding Task — click to collapse)"

    Wrapper method: `Simulator._ac_injection()`

    Status: **coding task**

    Goal: apply all AC effects for one minute before diffusion begins.

    Conceptual algorithm:

    ```text
    For every AC unit `ac` in `ac_units`:
        temperature_field[ac.row, ac.col] += ac.get_temperature_change()
        energy_dict[ac.name] = ac.get_energy_consumption()
    ```

    Mini example:

    ```python
    temperature_field = np.array([
        [20.0, 20.0],
        [20.0, 20.0],
    ])
    ac_units = [
        ACUnit(name='AC1', row=0, col=0, mode=MODE_COOL, power_level=2),
        ACUnit(name='AC2', row=1, col=1, mode=MODE_HEAT, power_level=1),
    ]
    ```

    Then:

    ```python
    AC1 at (0,0): get_temperature_change() = -2.0
                  get_energy_consumption() = 20.0
    AC2 at (1,1): get_temperature_change() = +1.0
                  get_energy_consumption() = 10.0

    # updated field
    np.array([
        [18.0, 20.0],
        [20.0, 21.0],
    ])

    # energy_dict
    {'AC1': 20.0, 'AC2': 10.0}
    ```

    Important detail:

    - the input `temperature_field` should not be modified in-place



### Task 4.2 - `Simulator._diffusion_step`

!!! success "Given Task"
    This is a **given task**. This function is provided, but you should still read it carefully because it defines the actual diffusion model.


??? info "📗 Task 4.2 Details (Given — click to expand)"

    Status: **given**

    Conceptual algorithm:

    1. For each direction in `{up, down, left, right}`, calculate the neighbour coordinate.
       If the neighbour is inside the grid, read its temperature.
       Otherwise, use `outdoor_temp`.
    2. For each neighbour, compute the effective conductivity using the harmonic-mean style formula.
       If both sides have conductivity `0`, then the effective conductivity is `0`.
    3. Compute the net heat flux into the current cell by summing the four weighted temperature differences and dividing by `4.0`.
    4. Update the current cell using `temp[r, c] + diffusion_rate * flux`.

    Mini example:

    ```python
    temperature_field = np.array([
        [20.0, 30.0, 10.0],
        [10.0, 10.0, 0.0],
    ])
    conductivity_mask = np.array([
        [0.1, 0.1, 1.0],
        [0.0, 0.0, 0.1],
    ])
    outdoor_temp = 10.0
    diffusion_rate = 0.3
    ```

    For cell `(0, 0)`:

    - current temperature is `20.0`
    - self conductivity is `0.1`
    - up neighbour is outside
      so neighbour temperature is `10.0` and neighbour conductivity is `1.0`
    - down neighbour is `(1, 0)`
      so neighbour temperature is `10.0` and neighbour conductivity is `0.0`
    - left neighbour is outside
      so neighbour temperature is `10.0` and neighbour conductivity is `1.0`
    - right neighbour is `(0, 1)`
      so neighbour temperature is `30.0` and neighbour conductivity is `0.1`
    - effective conductivities are:
      - up: `2 * 0.1 * 1.0 / (0.1 + 1.0) = 0.1818`
      - down: `2 * 0.1 * 0.0 / (0.1 + 0.0) = 0.0`
      - left: `2 * 0.1 * 1.0 / (0.1 + 1.0) = 0.1818`
      - right: `2 * 0.1 * 0.1 / (0.1 + 0.1) = 0.1`
    - flux is:
      `(0.1818 * (10.0 - 20.0) + 0.0 * (10.0 - 20.0) + 0.1818 * (10.0 - 20.0) + 0.1 * (30.0 - 20.0)) / 4`
      which is approximately `-0.659`
    - updated temperature is `20.0 + 0.3 * (-0.659) = 19.802`

    For cell `(1, 1)`:

    - current temperature is `10.0`
    - self conductivity is `0.0`
    - neighbour temperatures are `[30.0, 10.0, 10.0, 0.0]` for `(up, down, left, right)`
    - neighbour conductivities are `[0.1, 1.0, 0.0, 0.1]`
    - all effective conductivities are `0.0`
      because `c_self = 0.0`, and for the left side both conductivities are zero
    - flux is `0.0`
    - updated temperature stays `10.0`

    Important ideas to notice:

    - boundary cells exchange heat with the outdoor temperature
    - conductivity depends on both the current cell and the neighbour cell
    - the implementation uses broadcasting-style NumPy operations, not Python loops over every cell
    - this function is a good model for broadcasting-style thinking with shifted arrays



### Task 4.3 - `Simulator.step`

!!! success "Given Task"
    This is a **given task**. This function is provided. It combines all lower-level simulation pieces into one simulated minute.


??? info "📗 Task 4.3 Details (Given — click to expand)"

    Status: **given**

    Conceptual algorithm:

    ```text
    Copy the current temperature field.
    Apply AC injection once.
    Build the conductivity mask once.
    Repeat _diffusion_step diffusion_steps times.
    Write the final temperature field and energy_dict back to state.
    ```

    Important points:

    - AC injection happens once per minute
    - diffusion then runs several sub-steps within that minute
    - `state.temperature_field` and `state.energy_dict` are overwritten in-place



## Task 5: Scoring System

Status: **partly coding task, partly given**

Task module: `core/scoring.py`

This module measures how good the current state is. It turns the simulated temperature field and energy usage into comfort, uniformity, energy, and total scores, which are later used by tests, the GUI, and optional optimization.

Coding tasks in this section: `5.1`, `5.2`, `5.3`

### Task 5.1 - `_build_weight_lookup(...)`

!!! note "Coding Task"
    This is a **coding task**. You need to implement the required logic yourself.


???+ info "🧩 Task 5.1 Details (Coding Task — click to collapse)"

    Wrapper method: `Scoring._build_weight_lookup()`

    Status: **coding task**

    Broadcasting needed to get full marks.

    Goal: create a fast ASCII-code-to-weight lookup table.

    Why it exists:

    - room type characters such as `A` and `B` are awkward to use directly in broadcasting code
    - a 256-element lookup array lets you convert room types to weights quickly

    Conceptual algorithm:

    ```text
    Create a length-256 float array filled with 0.0.
    For each (room_type, weight) in room_weights:
        ascii_index = ord(room_type)
        lookup[ascii_index] = weight
    Return lookup
    ```

    Example:

    ```python
    room_weights = {'A': 2.0, 'B': 1.5}
    lookup = _build_weight_lookup(room_weights)

    lookup[65]   # -> 2.0, because ord('A') == 65
    lookup[66]   # -> 1.5, because ord('B') == 66
    lookup[120]  # -> 0.0, because ord('x') == 120
    ```

    What to remember:

    - `ord('A') == 65`
    - `ord('x') == 120`
    - if a room type is not present in `room_weights`, its lookup value should stay `0.0`

    That is why this helper is so useful: once the lookup exists, later broadcasting code can map all room types to weights in one indexing step.

    Args:

    - `room_weights`: dict mapping room type letter to float weight

    Returns:

    - length-256 float lookup array indexed by ASCII code

    Hints:

    - The other functions in this module might be useful.



### Task 5.2 - `get_room_type_weight_mask(...)`

!!! note "Coding Task"
    This is a **coding task**. You need to implement the required logic yourself.


???+ info "🧩 Task 5.2 Details (Coding Task — click to collapse)"

    Wrapper method: `Scoring.get_room_type_weight_mask()`

    Status: **coding task**

    Broadcasting needed to get full marks.

    Goal: create a 2D array whose shape matches the map and whose values are the room weights of each cell.

    This is the second broadcasting step:

    - convert room types to ASCII
    - index into the lookup table
    - get the whole mask in one array expression

    Conceptual algorithm:

    ```text
    For every cell (r, c):
        room_char = floor_map.room_types[r, c]
        weight_mask[r, c] = room_weights.get(room_char, 0.0)
    ```

    Mini example:

    ```python
    floor_map.room_types = np.array([
        ['x', 'x', 'x'],
        ['x', 'A', 'x'],
        ['x', 'B', 'x'],
    ], dtype=object)

    room_weights = {'A': 2.0, 'B': 1.0}
    ```

    Then the expected weight mask is:

    ```python
    np.array([
        [0.0, 0.0, 0.0],
        [0.0, 2.0, 0.0],
        [0.0, 1.0, 0.0],
    ])
    ```

    Args:

    - `floor_map`: object with a `room_types` array
    - `room_weights`: dict mapping room type letter to float weight

    Returns:

    - H x W float array whose entries are the per-cell room weights

    Hints:

    - The function you implemented in previous tasks might be useful.



### Task 5.3 - `compute_comfort_score(...)`

!!! note "Coding Task"
    This is a **coding task**. You need to implement the required logic yourself.


???+ info "🧩 Task 5.3 Details (Coding Task — click to collapse)"

    Wrapper method: `Scoring.compute_comfort_score()`

    Status: **coding task**

    Broadcasting needed to get full marks.

    This function computes a weighted comfort score measuring how close every room cell is to the target setpoint temperature.

    Conceptual algorithm:

    ```text
    weight[r, c] = room_weights.get(room_type[r, c], 0.0)
    weighted_sq_error =
        sum over all cells of [weight[r,c] * (T[r,c] - setpoint)^2]
    total_weight =
        sum over all cells of [weight[r,c]]
    mean_sq_error = weighted_sq_error / total_weight
    comfort_score = 100.0 - 10.0 * mean_sq_error
    ```

    Interpretation:

    - cells in more important rooms contribute more
    - cells with room type `x` get a weight of `0.0`, so walls and doors do not affect the score
    - large temperature deviations reduce the score quadratically

    Mini example:

    ```python
    room_types = np.array([
        ['A', 'A', 'x'],
        ['x', 'x', 'x'],
        ['B', 'B', 'x'],
    ], dtype=object)

    room_weights = {'A': 1.0, 'B': 2.0}
    setpoint_temp = 22.0
    temperature_field = np.array([
        [20.0, 24.0, 30.0],
        [30.0, 30.0, 30.0],
        [21.0, 25.0, 30.0],
    ])

    weight_mask = np.array([
        [1.0, 1.0, 0.0],
        [0.0, 0.0, 0.0],
        [2.0, 2.0, 0.0],
    ])

    weighted_sq_error = (
        1.0 * (20 - 22) ** 2
        + 1.0 * (24 - 22) ** 2
        + 2.0 * (21 - 22) ** 2
        + 2.0 * (25 - 22) ** 2
    )  # = 28.0

    total_weight = 1.0 + 1.0 + 2.0 + 2.0  # = 6.0
    mean_sq_error = 28.0 / 6.0  # = 4.666...
    comfort_score = 100.0 - 10.0 * 4.666...  # = 53.333...
    ```

    Hints:

    - The function you implemented in previous tasks might be useful.



### Task 5.4 - `Scoring.compute_uniformity_score`

!!! success "Given Task"
    This is a **given task**. This function is provided. It is a good reference for grouped NumPy computation with `np.bincount`.


??? info "📗 Task 5.4 Details (Given — click to expand)"

    Status: **given**

    Conceptual algorithm:

    1. Flatten temperatures and room-type arrays.
    2. Convert room types to ASCII codes.
    3. Use `np.bincount` to compute, per room type:
       - cell count
       - sum of temperatures
       - sum of squared temperatures
    4. Compute per-room variance.
    5. Weight those variances by room importance.
    6. Convert the weighted average variance into a score.

    Interpretation:

    - low within-room variance means that room type is thermally uniform
    - high variance means temperatures inside that room type are uneven
    - the score decreases when weighted variance increases

    Mini example:

    ```python
    room_types = np.array([
        ['A', 'A', 'A'],
        ['x', 'x', 'x'],
        ['B', 'B', 'B'],
    ], dtype=object)

    room_weights = {'A': 1.0, 'B': 2.0, 'C': 3.0}
    temperature_field = np.array([
        [20.0, 24.0, 22.0],
        [30.0, 30.0, 30.0],
        [21.0, 25.0, 30.0],
    ])

    weight_mask = np.array([
        [1.0, 1.0, 1.0],
        [0.0, 0.0, 0.0],
        [2.0, 2.0, 2.0],
    ])

    For room type A:
        cells_A = [(0,0), (0,1), (0,2)]
        mean_A = (20 + 24 + 22) / 3 = 22
        var_A = ((20-22)^2 + (24-22)^2 + (22-22)^2) / 3 = 2.667

    For room type B:
        cells_B = [(2,0), (2,1), (2,2)]
        mean_B = (21 + 25 + 30) / 3 = 25.333
        var_B = ((21-25.333)^2 + (25-25.333)^2 + (30-25.333)^2) / 3 = 13.556

    weighted_var = 1.0*2.667 + 2.0*13.556 + 3.0*0.0  # = 29.778
    total_weight = 1.0 + 2.0  # = 3.0
    uniformity_score = 100 - 12 * (29.778 / 3.0)  # = -19.111
    ```



### Task 5.5 - `Scoring.compute_energy_score`

!!! success "Given Task"
    This is a **given task**. This function is provided. It is short, but still important.


??? info "📗 Task 5.5 Details (Given — click to expand)"

    Status: **given**

    Conceptual algorithm:

    ```text
    If energy_dict is empty:
        return 100.0
    Else:
        mean_energy = average(energy_dict.values())
        return 100 - 2 * mean_energy
    ```

    Mini example:

    ```python
    energy_dict = {'AC1': 50.0, 'AC2': 30.0}
    mean_energy = 40.0
    energy_score = 20.0
    ```

    Interpretation:

    - lower energy use is better
    - if nothing is running, the energy score is maximized
    - this score depends on AC usage, not directly on the 2D temperature field



### Task 5.6 - `Scoring.compute_total_score`

!!! success "Given Task"
    This is a **given task**. This function is provided. You should still understand why `state.score` stores all four numbers together.


??? info "📗 Task 5.6 Details (Given — click to expand)"

    Status: **given**

    Conceptual algorithm:

    ```text
    comfort = compute_comfort_score(...)
    uniformity = compute_uniformity_score(...)
    energy = compute_energy_score(...)
    total = comfort_weight * comfort
          + uniformity_weight * uniformity
          + energy_weight * energy
    state.score = (total, comfort, uniformity, energy)
    ```

    This is useful because later code can inspect both:

    - the final total score
    - the three component scores



## Task 6: Read and Understand `core.statistics`

Status: **reading task**

Task module: `core/statistics.py`

!!! info "Reading Task"
    This is a **reading task**. This module summarizes and visualizes state data after the simulation has run. It gives you tools to inspect rooms, time series, and plotted outputs when debugging or comparing behaviors.


??? info "📖 Task 6 Details (Reading Task — click to expand)"

    Useful interfaces:

    - `compute_room_statistics(state)`
    - `compute_time_series_statistics(state_history)`
    - `plot_temperature_heatmap(state)`
    - `plot_time_series(state_history)`
    - `plot_room_comparison(state)`

    ### `compute_room_statistics(state)`

    This function groups cells by room type and computes:

    - mean
    - standard deviation
    - min
    - max
    - count
    - median
    - range

    Important detail:

    - room type `x` is excluded

    ### `compute_time_series_statistics(state_history)`

    This function summarizes a whole simulation history over time.

    It computes:

    - mean and standard deviation of room temperatures over time
    - total / mean / std of energy usage per AC
    - mean and std of total, comfort, uniformity, and energy scores

    This is useful for Task 8 because optimization is not only about one final minute. Often you also want to know whether performance stayed good over time.

    ### Plotting helpers

    The plotting functions are especially useful for debugging:

    - `plot_temperature_heatmap` shows the spatial temperature distribution
    - `plot_time_series` shows how temperature, energy, and scores evolve over time
    - `plot_room_comparison` helps compare rooms side by side

    So even though Task 6 is "reading only", it gives you tools to debug Tasks 4, 5, 7, and 8.



# Optional Task Descriptions

Status: **optional**

!!! success "Optional Task"
    This is an **optional task section**. These tasks are for optional testing and experimentation. They are not required for the main grading flow, but they are still valuable practice.


!!! note "Why You Should Still Try These Tasks"
    Although these tasks are optional, ungraded, and carry no bonus marks, you are highly encouraged to try them. They are not only engaging but will also provide valuable inspiration for your programming journey. They offer a brief introduction to algorithmic thinking, while Task 8 will teach you how to apply everything you have built from a macro-level perspective.


## Task 7: Optional Optimization Extension

Task module: `core/optimization.py`

This module searches for strong AC placements and schedules by repeatedly calling the simulator and scoring system on copied states. It sits on top of the earlier core modules, so by the time you reach it, the whole pipeline is working together.

!!! success "Optional Task"
    This is an **optional task**. Task 7 focuses on optimization logic built on top of simulation and scoring.


??? info "⭐ Task 7 Details (Optional — click to expand)"

    ### Task 7.1 - `Optimizer._evaluate`

    Evaluate the total score obtained by running a simulation from a copy of `base_state` with `ac_units` appended to the existing fixed AC units.

    Conceptual algorithm:

    ```text
    Combine base_state.ac_units (fixed) with ac_units (new) as the full AC list.
    Run simulator.step(state) for simulation_steps minutes.
    Call scoring.compute_total_score(state) to populate state.score.
    Return state.score[0].
    ```

    Implementation hints:

    - **Do not modify `base_state` directly; work on a deep copy.**
    - **Copy both the state object and the AC unit lists so later evaluations are not affected.**

    ### Task 7.2 - `Optimizer.optimize_greedy`

    Greedily place each new AC unit one at a time, choosing the candidate position that maximizes the score when evaluating the prefix of placed ACs so far.

    For the distributed optional tests, any existing fixed-AC positions are guaranteed not to appear in `candidate_position_list`.

    Conceptual algorithm:

    ```text
    Deep copy new_ac_list so you do not mutate the input ACUnit objects.
    For each AC i in new_ac_list (in order):
        1. Try every unoccupied candidate position for AC i.
        2. Evaluate using the prefix new_ac_list[0:i] + [AC_i at the candidate position]
           together with base_state.ac_units.
        3. Lock AC i at the best-scoring position and mark it as occupied.
    ```

    Example:

    ```text
    new_ac_list = [AC_a, AC_b]  (two ACs to place)
    candidate_position_list = [(0,0), (0,1), (1,0)]

    i=0: try place AC_a (0,0), (0,1), (1,0) with prefix [] -> best is (0,1), score=72
         lock AC_a at (0,1)
    i=1: try place AC_b (0,0), (1,0) (skip occupied (0,1)) with prefix [AC_a@(0,1)] -> best is (1,0)
         lock AC_b at (1,0)

    -> return [AC_a@(0,1), AC_b@(1,0)]
    ```

    This is a locally greedy decision, so it is not guaranteed to be globally optimal.

    ### Task 7.3 - `Optimizer.optimize_schedule_greedy`

    Greedily tune the mode and power level of each AC unit already placed in `base_state`, one unit at a time, using the same prefix-evaluation strategy as `optimize_greedy`.

    Conceptual algorithm:

    ```text
    Let tuned_acs = deep copy of base_state.ac_units.
    For each AC i in tuned_acs (in order):
        1. Try every (mode, power_level) combination:
               mode        ∈ {MODE_HEAT, MODE_COOL, MODE_OFF}
               power_level ∈ {1, 2, 3, 4, 5}  (power_level = 0 when MODE_OFF)
        2. Evaluate using the prefix tuned_acs[0:i] + [AC_i with candidate (mode, power_level)]
           together with base_state.ac_units.
        3. Lock AC i at the best-scoring (mode, power_level).
    ```

    Implementation hints:

    - **Do not modify the AC units in `base_state` directly; work on copies.**

    Example:

    ```text
    base_state.ac_units = [AC1, AC2]  (positions already fixed)

    i=0: try AC1 with (MODE_HEAT,1), (MODE_HEAT,2), ..., (MODE_COOL,5), (MODE_OFF,0)
             with prefix [] only
         best is (MODE_HEAT, 3), score=65
         lock AC1 at MODE_HEAT, power_level=3
    i=1: try all (mode, power_level) combinations for AC2
             with prefix [AC1(HEAT,3)]
         best is (MODE_COOL, 2), score=71
         lock AC2 at MODE_COOL, power_level=2

    -> return [AC1(HEAT,3), AC2(COOL,2)]
    ```

    This is a locally greedy decision, so it is not guaranteed to be globally optimal.



## Task 8: Optional Application-Level Integration

Status: **optional**

Task module: `app.py`

This section is the application-level integration layer. It combines parsing, state construction, simulation, scoring, statistics, and optimization into complete workflows that feel closer to how the CLI and GUI use the system end to end.

This is the end-to-end integration section after the main core tasks. Like Task 7, it is optional and intended for your own testing and exploration.

!!! success "Optional Task"
    This is an **optional task**. Task 8 focuses on end-to-end workflows that combine the components you built earlier.


??? info "⭐ Task 8 Details (Optional — click to expand)"

    ### Task 8.1 - `init_test_state`

    Initialize a fresh `State` from raw map text and environment settings.

    Conceptual algorithm:

    ```text
    floor_map = FloorMap(map_text)
    state = State(
        floor_map=floor_map,
        outdoor_temp=outdoor_temp,
        setpoint_temp=setpoint_temp,
        room_weights=room_weights,
    )
    return state
    ```

    The returned state has:

    - a parsed `FloorMap`
    - a temperature field initialized uniformly to `outdoor_temp`
    - no AC units yet
    - default empty `energy_dict`
    - default zero score tuple

    ### Task 8.2 - `optimization_test`

    Run a complete optimization workflow and return the full simulation history.

    Phase 1 - placement:

    - randomly sample `candidate_count` placeable positions
    - build `ac_count` new AC templates
    - place them using `Optimizer.optimize_greedy`
    - in the distributed optional tests, those sampled candidate positions will not include cells already occupied by fixed AC units

    Phase 2 - repeated schedule tuning:

    For each of `test_steps` cycles:

    1. call `Optimizer.optimize_schedule_greedy`
    2. simulate forward for `simulation_steps` minutes
    3. after each minute:
       - call `simulator.step(state)`
       - call `scoring.compute_total_score(state)`
       - append `state.copy()` to the history

    State history contract:

    - **each element must be a deep copy**
    - **each element represents the end of one minute**
    - **the history must be chronological**
    - **final length must be `test_steps * simulation_steps`**

    This task is important because it integrates placement, schedule tuning, simulation, result checking, and copying in one workflow.

    ### Task 8.3 - `optimize_given`

    This is the full challenge task.

    You are given a fixed building map and fixed environment settings.

    Your goal is to write a script that generates a 120-minute simulation history where the final score stays consistently high. You can modify your AC placement and schedule along the timeline, but you cannot change the map or the environment settings.

    The tester will replay your AC placements and verify that they actually produce the score values recorded in your returned history.

    Fixed parameters that must not be changed:

    - `map_text`
    - `outdoor_temp = 30.0`
    - `setpoint_temp = 26.0`
    - the provided `room_weights`

    Testing windows checked by the tester:

    1. score above `80.0` in minutes 115-120
    2. score above `85.0` in minutes 110-120
    3. score above `90.0` in minutes 100-120
    4. score above `95.0` in minutes 80-120
    5. score above `97.0` in minutes 60-120

    Integrity contract:

    - **`len(state_history)` must be exactly `120`**
    - **every element must be a `State`**
    - **every element must be a deep copy of a real simulated minute**
    - **each state must contain at most 20 AC units**

    Important warning:

    - **you cannot fabricate score or temperature values**
    - **the tester replays your returned history using the AC settings**
    - **if the replayed state does not match your returned state data, the task fails**

    You may reuse `optimization_test(...)` or write your own workflow.



# Testing & Grading Scheme

## How to Run the Existing Tests

The distributed package now separates main and optional tests:

- `test/`: task tests
- `test_optional/`: optional practice tests

Given-task test files are no longer distributed, because those functions are already provided.

Examples for the main tasks:

```bash
python test/test_1_1.py
python test/test_1_3_broadcasting.py
python test/test_5_3_broadcasting.py
```

Examples for optional tasks:

```bash
python test_optional/test_7_2.py
python test_optional/test_8_3.py
```

Most single-test files are interactive. When they start, they ask which case to run.

- enter `0` to run all cases
- enter `1`, `2`, `3`, and so on to run one specific case

You can also run the bundled test runner to execute all public tests and get a summary.

```bash
python test/test_all.py
```

You can separately run all optional practice tests with:

```bash
python test_optional/test_optional_all.py
```

The test summary reports only the public test result.

Also, there are hidden tests that will be used in testing but are not visible to students.

For each of the required tasks, the point rule is simple:

- passing each testcase is worth **`1 point`**
- each distributed public required test file contains **`5` cases**, so its public total is **`5 points`**
- each hidden required test file contains **`10` cases**, so its hidden total is **`10 points`**

## What the Test Infrastructure Checks

The helper code in `test_support/` checks more than just final return values.

It also checks:

- whether your function returns the same result as the sample implementation
- whether you accidentally modified input parameters that should stay unchanged
- whether broadcasting rules are violated, with the rules stated in [Appendix: Detailed Broadcasting Rules](#appendix-detailed-broadcasting-rules).

## Task Isolation in Testing

Both the local tests and the online tests are designed to isolate different major task families from each other. For a given test file, only the class or module that belongs to the current task family is imported from your `core` package, while the other supporting classes are imported from the sample implementation.

Examples:

- when a Task 5 scoring test is run, the scoring class being tested comes from your `core`, but unrelated earlier classes like `FloorMap` can be provided by the sample core
- when an optional optimization practice test is run, the optimizer being checked comes from your `core`, while unrelated lower-level support can still be isolated away from earlier mistakes

Inside the same task family, however, your own functions still need to work with each other.

## Score Distribution

Score distribution:

| Task | broadcasting check | Public cases | Hidden cases | Score per passed testcase | Total Pts |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Task 1.1 |  | 5 | 10 | 1 | 15 |
| Task 1.2.1 |  | 5 | 10 | 1 | 15 |
| Task 1.2.2 |  | 5 | 10 | 1 | 15 |
| Task 1.3 |  | 5 | 10 | 1 | 15 |
| Task 1.3 broadcasting | yes | 5 | 10 | 1 | 15 |
| Task 2.1 |  | 5 | 10 | 1 | 15 |
| Task 2.2 |  | 5 | 10 | 1 | 15 |
| Task 4.1 |  | 5 | 10 | 1 | 15 |
| Task 5.1 |  | 5 | 10 | 1 | 15 |
| Task 5.1 broadcasting | yes | 5 | 10 | 1 | 15 |
| Task 5.2 |  | 5 | 10 | 1 | 15 |
| Task 5.2 broadcasting | yes | 5 | 10 | 1 | 15 |
| Task 5.3 |  | 5 | 10 | 1 | 15 |
| Task 5.3 broadcasting | yes | 5 | 10 | 1 | 15 |
| Total |  | 70 | 140 |  | 70 | 140 | 210 |

Passing a testcase in a task earns 1 point. Therefore, you can still receive partial marks for a task even if you fail to pass all of its testcases.

Optional tasks are provided as extra practice and exploration. They do not carry a score.

## Practical Testing Advice

- run the matching single-task test right after finishing that function
- do not wait until the end to run `test_all.py`
- if a task mutates inputs accidentally, fix that before moving on
- for the broadcasting tasks, test both correctness and the matching `*_broadcasting.py` file that checks broadcasting-style NumPy code

# CLI & GUI Usage

## Non-sample vs Sample Versions

There are two families of entry points in this project:

- non-sample version: `main_cli.py` and `main_gui.py`, which use your own `core/` implementation
- sample version: `main_cli_sample.py` and `main_gui_sample.py`, which use the encrypted reference implementation in `encrypted_solution/`

Use the non-sample version when you want to test your own progress. Use the sample version when you want to compare behavior, outputs, or interaction flow.

## Changing `map.txt`

If you want to change which map the default CLI and GUI use, **edit the raw map text in `map.txt`**.

For the default entry points, `map.txt` is the map file they read when building `FloorMap`.

When editing `map.txt`, ensure the map still satisfies these constraints:

- **Every row must have the same width.**
- **Use only valid map characters:** `#`, `@`, `*`, `.`, and `A`-`Z`.
- **Every door must satisfy the Task 1.1 `check_doors(...)` rule.**
- **`map.txt` should contain only the building layout and room labels; AC units are not part of the map file.**

If you want a refresher on how the text map is interpreted, see [Appendix: How the Map Works](#appendix-how-the-map-works), and the door checking rules in [Task 1.1 - `check_doors(...)`](#task-11-check_doors).

## Running the CLI

From the project root folder, run:

```bash
python main_cli.py
```

To compare with the encrypted reference implementation, run:

```bash
python main_cli_sample.py
```

The CLI is useful for:

- adding or removing AC units quickly
- stepping through the simulation minute by minute
- checking score values directly
- plotting statistics with less GUI overhead

## Running the GUI

From the project root folder, run:

```bash
python main_gui.py
```

To compare with the encrypted reference implementation, run:

```bash
python main_gui_sample.py
```

The GUI is useful when you want to see:

- room layout and door positions visually
- temperature changes over space
- how AC placement choices affect the map

## Using the Help Menu

The GUI includes a built-in help panel. You can open it by pressing `H` or by clicking the `HELP (H)` button in the toolbar.

The help panel is a compact reference for the full control scheme:

- General Controls
  - Movement: `W/A/S/D` or Arrow Keys
  - First Action: `F` or Left Mouse Button
  - Second Action: `R` or Right Mouse Button
- When not in Edit Mode
  - When nothing is in the selected cell:
    - First Action: place an AC here
    - Second Action: mark this cell as a candidate position for optimization
  - When an AC is in the selected cell:
    - First Action: adjust the AC settings
    - Second Action: remove the AC from the map
  - When the selected cell is a candidate position:
    - First Action: place an AC here and unmark this cell as a candidate position
    - Second Action: unmark this cell as a candidate position
- When in Edit Mode
  - First Action: set the temperature at the selected cell
  - Second Action: set the room weight for the selected cell's room
- View & Tools
  - X-Ray Mode: `X`, draw a temperature heatmap overlay
  - Free Select Mode: `M`, set the selection box to follow the mouse or follow the player
  - Edit Mode: `E`, switch the function of the first/second action
  - Simulation: `Space`
  - Set outdoor temperature: `C`
  - Set target temperature: `T`
  - View statistics: `J`
  - Do optimization: `K`

The help panel is scrollable. If the content is longer than one screen, use the mouse wheel to read the remaining lines. You can close it with `F`, `R`, `Esc`, or the on-screen close button.

## Using Edit Mode

Edit mode is for directly changing simulation inputs while the GUI is running. You can toggle it with `E` or by clicking the `EDIT (E)` toolbar button.

When edit mode is on:

- first action (`F` or left click) opens the temperature editor for the selected cell
- second action (`R` or right click) opens the room-weight editor for the selected cell's room type

This is useful for quick experiments. For example, you can manually change the temperature of one cell, or increase the weight of room type `A`, and then immediately rerun the simulation or inspect how the score changes.

**Demo: edit mode for changing cell temperature and room weight**

<video class="pa-video" controls preload="metadata"><source src="assets/images/edit_mode.mp4" type="video/mp4">Edit mode: changing a cell temperature and a room weight</video>

The room-weight editor changes the weight of the selected cell's **resolved room type**, not just that one single cell. So if the selected cell belongs to room type `A`, the updated weight affects **all cells resolved to `A`** in scoring.

# Resources

Skeleton code: [pa2_skeleton.zip](assets/pa2_skeleton.zip)

!!! danger "Updated Skeleton"
    This skeleton is updated on `30/04/2026`. Please use the updated version. Only testers are affected. If you have already done some parts, there is no need to rewrite your code; just update your `test/` and `test_support/` directories.


Testing files: included in the skeleton above, in folders `test/` and `test_optional/`. You can refer to the [Testing & Grading Scheme](#testing-grading-scheme) section.

CLI / GUI: `main_cli.py`, `main_gui.py`. You can refer to the [CLI & GUI Usage](#cli-gui-usage) section.

Demo CLI / GUI: `main_cli_sample.py`, `main_gui_sample.py`.

Online Resources:
- [NumPy documentation](https://numpy.org/doc/stable/user/absolute_beginners.html).
- [Matplotlib documentation](https://matplotlib.org/stable/tutorials/pyplot.html).
- [pygame documentation](https://www.pygame.org/docs/) (only if you are curious about the GUI).
- Your [lecture notes](https://course.cse.ust.hk/comp1023/#lectures).

# Submission & Deadline

## Deadline

The programming assignment is due on <strong style="color: red;">Monday, 11th May 2026, 23:59:00 HKT</strong>.

## Submission

We will use the online grading system [ZINC](https://zinc.cse.ust.hk/) to grade your assignment work. For this project, you need to submit all the following non-optional task files:

- `ac.py` (Found in `core/state/`)
- `floor_map.py` (Found in `core/state/`)
- `simulation.py` (Found in `core/`)
- `scoring.py` (Found in `core/`)

## Good Submission Habits

- submit early
- keep a backup copy of your work
- rerun the relevant public tests before your final upload
- ensure the uploaded files are the files you actually edited
- avoid leaving syntax errors or broken placeholder code in unfinished tasks
- passing all public test cases does **not** mean all hidden/private test cases will pass

## Runtime Requirement

It is required that your submission, or the relevant functions when unit tests are run, can execute successfully on the online autograder ZINC without runtime errors during testing.

Therefore, if there are parts that you cannot finish in time, it is still better to leave a dummy implementation so that the whole project, or at least the tested functions, can still run on ZINC and the finished parts can still be tested.

Example fallback implementations:

```python
def SomeFunctionICannotFinishRightNow() -> int:
    return 0


def SomeFunctionICannotFinishRightNowButIWantOtherPartsGraded() -> None:
    pass
```

In other words, a partially correct but runnable submission is usually much better than one that crashes immediately and prevents finished parts from being tested.

## Reminders

Please double-check that you uploaded the correct version of each file. Only the latest uploaded file will be tested.

There have been real cases in the past where students accidentally uploaded an empty file or the wrong file, and the result was zero.

## Late Submission Policy

There will be a penalty of **-1 point** out of a maximum normalized `100` points for **every minute** you are late.

For example, if the deadline is `23:59:00` on **May 9th, 2026**, and your submission is uploaded at `01:00:00` on **May 10th, 2026**, then the late penalty is **-61 points** out of a maximum normalized `100` points.

In any event, the lowest score for the assignment is `0`. If the score becomes negative after late penalties and any other penalties, it will be reset to `0`.

# Frequently Asked Questions

### Q: My code does not work. Here it is. Can you help me fix it?

A: This is a major course assessment. The teaching team can help explain concepts, contracts, and debugging approaches, but should not finish the tasks for you.

### Q: Am I allowed to import additional packages?

A: No.

### Q: Am I allowed to import `encrypted_solution` in my own files?

A: No. The encrypted reference modules are only there for comparison through the sample programs and the testing infrastructure.

### Q: The sample program works, but my version does not. What should I do?

A: Compare one task at a time. Run the matching public test first, then use the CLI or GUI to inspect the same behavior in a smaller scenario.

### Q: The GUI does not start on my computer. Can I still finish the PA?

A: Yes. Almost all graded work can be completed through `core/`, `app.py`, the CLI, and the public tests.

### Q: I am using macOS and `encrypted_solution` does not load. What should I do?

A: Run `python fix/macos_fix.py` from `pa2_skeleton/`, then try `main_cli_sample.py` or `main_gui_sample.py` again.

### Q: I get `DLL load failed while importing pyarmor_runtime` or `Module not found` when running tests. What should I do?

A: First check your Python version. Please use **Python 3.14** for this assignment. The `encrypted_solution` package depends on the distributed runtime files, and using a different Python version may cause this import error. Installing `pyarmor` yourself is not the fix.

### Q: If I pass the public tests, does that guarantee full marks?

A: No. There are hidden tests, and some tasks also have broadcasting and performance requirements. Passing the public tests is a strong checkpoint, but not a guarantee of full credit.

### Q: Can I submit a partially finished solution?

A: Yes. A clean partial submission is usually much better than a broken submission that prevents finished parts from being graded.

# Briefing Session

We held an online assignment briefing session at `21:00 on 28th April, 2026`.

You can find the Zoom recording [here](https://hkust.zoom.us/rec/share/xqMI2O60iRDxfYRbex47Ldujg-f4Usk_rbJZLNOBujZIJLI2eeMJLII_m_Da9lhk.Isu_wyPc8Jmbhpyh) and the slides used [here](assets/pa2-briefing.pdf).

# Appendix: How the Map Works

This appendix focuses specifically on how the floor-map text is interpreted and transformed into `FloorMap` data structures. It is especially important before Task 1.

## Step 1: The Map Starts as Plain Text

At the beginning, the floor map is just a multi-line string. Each character represents one grid cell.

For example, the default `pa2_skeleton/map.txt` is:

```text
@@@@@@@@@@@@@
#A.#B.#C....#
#..#..#.....#
#*##*##.....#
#..........D#
#######*#####
```

![GUI rendering of the sample map](assets/images/sample_map.jpg)

You can read this one character at a time:

- `@` is an insulating wall
- `#` is a normal wall
- `*` is a door
- `A`, `B`, `C`, and `D` are labeled floor cells
- `.` is an unlabeled floor cell

During room-type assignment, a label such as `A` spreads through all connected unlabeled floor cells `.` in the same component. This process is called **flood fill**, and you will need to implement it yourself later in the PA. It stops only when the flood-fill reaches a blocking tile such as `#`, `@`, or `*`.

After room types are resolved, floors with different room types are rendered with different colors and visual styles in the GUI, so you can see which connected region was assigned to `A`, `B`, `C`, and so on.

The map file only describes the building layout and room labels. AC units are handled later by the simulation state and related tasks, so they do not appear inside the map file itself.

So before NumPy arrays, masks, conductivity, or room types appear, the whole building is simply a grid of characters.

## Step 2: Separate Structural Cells from Floor Cells

The easiest way to understand the map is to split the symbols into groups.

### Structural cells

These symbols block room flood-fill:

- `#` = normal wall
- `@` = insulating wall
- `*` = door

For room parsing, all three behave as blocked cells.

Later in heat simulation, however, they behave differently:

- `#` has conductivity `0.1`
- `@` has conductivity `0.0`
- `*` has conductivity `0.1` when closed and `1.0` when open

### Floor cells

These symbols are floor:

- `.` = unlabeled floor
- `A` to `Z` = labeled floor

Both can belong to a connected room component. The difference is that `A` to `Z` already contribute room labels, while `.` does not.

### What a Connected Component Means

A **connected component** is one maximal region of floor cells that are connected through up, down, left, and right moves without crossing a blocking tile.

In this PA:

- floor cells connect only orthogonally, not diagonally
- `#`, `@`, and `*` break connectivity
- if two floor cells can be reached from one another by moving only through floor cells, they belong to the same connected component
- if a wall or door cuts the path, they belong to different connected components

Example:

```text
#######
#A..#B#
#...#.#
#######
```

In this map:

- the `A` cell and the nearby `.` cells on the left form one connected component
- the `B` cell on the right forms a different connected component
- the `#` wall between them prevents flood-fill from crossing from one side to the other

So when room-type assignment runs, the label from `A` can spread only inside the left component, and it cannot cross the wall to reach `B`.

## Step 3: What `A` to `Z` Mean

The letters `A` to `Z` are room labels. They are a labeling system for room categories chosen by the map.

For example, a map may use labels such as:

- `A` for bedroom
- `B` for kitchen
- `C` for bathroom

but the code treats them generically as room-type identifiers rather than hard-coding special meanings for specific letters.

Important facts:

- a map may use only a few letters, such as `A`, `B`, and `C`
- the same letter may appear on many cells
- one connected component may contain more than one label
- if that happens, the whole component resolves to the alphabetically smallest label

Example:

```text
#######
#AB...#
#######
```

The `A` and `B` cells are in the same connected floor component, so after room-type assignment, that whole component resolves to room type `A`.

Those resolved room types are later used by scoring. For example:

```python
room_weights = {'A': 2.0, 'B': 1.0}
```

means room type `A` is more important than room type `B`.

## Step 4: Character Legend Summary

| Symbol | Meaning | Flood-fill blocked? | Thermal notes |
| :--- | :--- | :---: | :--- |
| `#` | normal wall | yes | conductivity `0.1` |
| `@` | insulating wall | yes | conductivity `0.0` |
| `*` | door | yes | conductivity `0.1` when closed, `1.0` when open |
| `.` | unlabeled floor | no | may later inherit a resolved room type |
| `A`-`Z` | labeled floor | no | contributes room labels for room-type resolution |

## Step 5: From Text Map to CLI and GUI

Both the CLI and the GUI start from the same floor-map text file: `map.txt`.

- In `pa2_skeleton/main_cli.py`, the default entry point loads `map.txt`, reads its text, and builds `FloorMap(map_text)`.
- In `pa2_skeleton/main_gui.py`, `run_game()` also uses `map.txt` by default and passes that text layout into the GUI level.
- So when you edit `map.txt`, the default CLI and default GUI are both reading the same underlying map data.

That means the text map is the **source of truth**. The GUI is only a rendered view of what `FloorMap` parsed from the text.

![Floor map text and GUI rendering side by side](assets/images/floormap.jpg)

You can read the GUI together with the text map like this:

- brown wall tiles correspond to `#`
- pink wall tiles correspond to `@`
- door tiles correspond to `*`
- floor tiles with different colors correspond to different resolved room types such as `A`, `B`, `C`, and so on
- unlabeled floor cells `.` may still appear as part of a colored room region after `FloorMap` resolves connectivity and assigns room types

So if you see one connected region rendered in one floor color in the GUI, that usually means those cells were resolved to the same room type in `room_types`.

## Step 6: What `FloorMap` Builds Internally

`FloorMap` does not keep the map only as raw text. It builds several arrays and dictionaries so later tasks can run efficiently.

### Raw grid data

| Member | Type | What it stores |
| :--- | :--- | :--- |
| `height`, `width` | `int` | map dimensions |
| `grid` | `np.ndarray` | raw character grid |

### Structural masks

| Member | Type | What it stores |
| :--- | :--- | :--- |
| `walls` | 2D `np.ndarray[bool]` | whether each grid position is a structural wall, including insulating walls |
| `insulating_walls` | 2D `np.ndarray[bool]` | whether each grid position is an `@` cell |
| `floors` | 2D `np.ndarray[bool]` | whether each grid position is a walkable floor cell, including `.` and `A`-`Z` |
| `doors` | 2D `np.ndarray[bool]` | whether each grid position is a `*` cell |

These masks let later code ask questions like:

- which cells are walls?
- which cells are doors?
- which cells are floor?

without scanning the original characters every time.

### Door data

| Member | Type | What it stores |
| :--- | :--- | :--- |
| `closed_doors_mask` | 2D `np.ndarray[bool]` | whether the door at each grid position is currently closed |

### Room-resolution helpers

| Member | Type | What it stores |
| :--- | :--- | :--- |
| `room_types` | 2D `np.ndarray[str]` | the resolved room type at each grid position; non-room cells stay `x` |
| `visited` | 2D `np.ndarray[bool]` | whether each grid position has already been visited during flood-fill |

`room_types` is especially important because it is not just the raw text letters. It is the **resolved** room label after connectivity has been analyzed.

So a `.` cell may later become room type `A` if it belongs to a component connected to an `A` label.

## Step 7: Resolution Pipeline

You can think of `FloorMap` as running this pipeline:

1. Read the text map into `grid`.
2. Build boolean masks such as `walls`, `floors`, and `doors`.
3. Validate every door with `check_doors`.
4. Flood-fill each connected floor component.
5. Resolve one room type for that component.
6. Build a conductivity mask later when the simulator needs it.

This is why Task 1 matters so much. Every later layer depends on it:

- simulation depends on the conductivity mask
- scoring depends on resolved room types
- statistics depend on room layout
- optimization depends on simulation and scoring
- the GUI becomes harder to interpret if parsing is wrong

# Appendix: Detailed Broadcasting Rules

This appendix collects the full rules for the broadcasting-tested tasks. Read it whenever you are working on a task whose test filename includes `_broadcasting.py`.

Several tasks have separate broadcasting tests. The corresponding testing filenames are named with the pattern `*_broadcasting.py` because the checker is really looking for clean NumPy-style array code built with broadcasting, masking, indexing, and reductions, specifically `test_5_1_broadcasting.py`, `test_5_2_broadcasting.py`, and `test_5_3_broadcasting.py`.

The checker in `test_support/broadcast.py` enforces both a static rule check and a runtime timing check.

## Static rule check

The checker rejects code using these patterns inside the tested function:

- `for` loops
- `while` loops
- list comprehensions
- set comprehensions
- dictionary comprehensions
- generator expressions
- recursion

The checker also rejects built-ins that hide element-by-element iteration:

- `map`
- `filter`
- `iter`
- `next`
- `eval`
- `exec`
- `open`
- `__import__`

It also rejects NumPy features that look array-based but still call Python code repeatedly:

- `np.apply_along_axis`
- `np.apply_over_axes`
- `np.vectorize`
- `np.frompyfunc`
- `np.nditer`
- `np.ndindex`
- `np.ndenumerate`
- `np.Arrayterator`
- `np.fromiter`
- `np.fromfunction`
- `.flat`
- `.flatiter`

## Import restriction

For these broadcasting-tested modules, only these imports are allowed:

- `numpy`
- `math`
- imports from `core`

## Timing rule

After passing the static rule check and correctness check, the test reruns the case several times and compares your average runtime with the sample implementation.

The public runner uses this timing rule:

- run 7 times in total
- drop the fastest and slowest run
- average the remaining 5 runs
- your code may be at most 6.0 times slower than the sample implementation

So a function can still be marked as an array-operation failure even if its numerical output is correct.

# Appendix: Architecture and Background

This appendix collects the broader project background that is useful for orientation, but not necessary before you begin the first coding task. The main coding path is earlier in the document; come back here when you want the larger structural picture.

## Big Picture: Three-Layer Architecture

The project is organized into three main layers:

- `core/`: the algorithm layer. It contains the actual simulation logic, scoring logic, statistics logic, and optimization logic.
- `bridge/`: the adapter layer. It wraps the core objects into a stable, UI-friendly engine API.
- `gui/`: the interactive application layer built with `pygame`.

The intended dependency direction is:

```text
core  <-  bridge  <-  gui
```

That means:

- `core` should not depend on GUI code.
- `bridge` depends on `core`.
- `gui` depends on `bridge`.

## Project Directory Structure

```text
pa2_skeleton/
|- app.py
|- main_cli.py
|- main_cli_sample.py
|- main_gui.py
|- main_gui_sample.py
|- map.txt
|- requirements.txt
|- fix/
|  `- macos_fix.py
|- core/
|  |- __init__.py
|  |- simulation.py
|  |- scoring.py
|  |- statistics.py
|  |- optimization.py
|  `- state/
|     |- __init__.py
|     |- ac.py
|     |- floor_map.py
|     `- state.py
|- bridge/
|- gui/
|- encrypted_solution/
|- test/
|- test_optional/
`- test_support/
```

| Path | Purpose |
| :--- | :--- |
| `pa2_skeleton/` | project root |
| `app.py` | top-level task wrapper and integration entry |
| `main_cli.py` | CLI for your implementation |
| `main_cli_sample.py` | CLI using the encrypted sample implementation |
| `main_gui.py` | GUI for your implementation |
| `main_gui_sample.py` | GUI using the encrypted sample implementation |
| `map.txt` | default floor-map input |
| `requirements.txt` | third-party dependency versions |
| `fix/` | platform-specific helper scripts |
| `fix/macos_fix.py` | fixes macOS loading/signing issues for `encrypted_solution` |
| `core/` | main algorithm layer you will mostly work on |
| `core/__init__.py` | re-exports core classes and helpers |
| `core/simulation.py` | temperature update logic |
| `core/scoring.py` | comfort, uniformity, energy, and total scoring |
| `core/statistics.py` | statistics and plotting helpers |
| `core/optimization.py` | optional search for better AC choices |
| `core/state/` | data models for map, AC units, and full state |
| `core/state/__init__.py` | re-exports state-layer classes |
| `core/state/ac.py` | `ACUnit` definition and AC-related methods |
| `core/state/floor_map.py` | map parsing and spatial metadata |
| `core/state/state.py` | complete simulation snapshot |
| `bridge/` | adapter layer between `core` and GUI |
| `gui/` | `pygame`-based interactive frontend |
| `encrypted_solution/` | encrypted reference implementation for sample programs |
| `test/` | public tests |
| `test_optional/` | optional practice tests with combined public and former hidden optional cases |
| `test_support/` | shared testing helpers and utilities |

## Bridge Layer Overview

The bridge layer exists so that the GUI does not need to know every detail of the core implementation.

Important files:

- `bridge/engine_base.py`: shared implementation of the engine facade and its internal services
- `bridge/engine.py`: real engine using your `core`
- `bridge/engine_sample.py`: sample engine using `encrypted_solution.core` (encrypted sample implementation)

You can read the bridge for understanding, but you should not need to modify it for GUI correctness.

## GUI Layer Overview

The GUI layer is an interactive front end built on top of the bridge. It lets you:

- walk around the map
- inspect temperatures
- place and remove AC units
- open and close doors
- run simulation and scoring
- visualize results

You do not need to treat the GUI as the main coding target for this PA. It is mainly a debugging and demonstration tool.

# Changelog

- 30-04-2026 - 01:00
  - Fixed a tester issue in the broadcasting testers for Task 5.2 and Task 5.3, and testers for Task 1. In the affected version, Student's Task 1's function will be accidentally called in Task 5.2 and 5.3 broadcasting tester, and functions in Task 1 may be accidentally called in the tester in the initializing progress, so task isolation is broken and the broadcasting result may be judged incorrectly. This issue have been fixed in the updated skeleton.
  - Update the broadcasting runner timing-rule and the broadcasting tester, the tester now will run your function 7 times, then **drop** the slowest and fastest run, and averge over the remaining 5 running times to calculate your running time.
!!! danger "Updated Skeleton"
    This skeleton is updated. Please use the updated version. Only testers are affected. If you have already done some parts, there is no need to rewrite your code; just update your `test/` and `test_support/` directories.


- 20-04-2026 - 01:00
  - Added a Python 3.14 version requirement warning because using a different Python version may cause `encrypted_solution` / `pyarmor_runtime` import errors.
