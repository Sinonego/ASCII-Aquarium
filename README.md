# ASCII Aquarium

A small interactive aquarium simulation built with Python and Tkinter.

Watch an ASCII fish swim around the aquarium, feed it by clicking inside the window, and see it chase food and produce bubbles.

## Features

- **Autonomous movement** — the fish swims around the aquarium and randomly chooses new destinations.
- **Interactive feeding** — click anywhere inside the aquarium to drop food.
- **Food tracking** — the fish automatically finds and swims towards the nearest food item.
- **Bubble generation** — bubbles appear when the fish eats and occasionally while swimming.
- **Dynamic direction** — the fish turns depending on its movement direction.


## Fish Behavior Demo

### 1. Idle State
When there is no food in the aquarium, the fish swims around randomly, choosing new destinations within the aquarium boundaries. It also occasionally releases bubbles while swimming

![Swimming](assets/fihmove.gif)

### 3. Bubble Generation
The fish periodically releases bubbles while swimming in the idle state. Additional bubbles appear whenever the fish eats food

![Bubbles](assets/fihbubbled.gif)

### 2. Feeding State
When food is added by clicking inside the aquarium, the fish detects it and starts swimming towards the nearest food item. Once it reaches the food, it eats it

![Feeding](assets/fihfeeding.gif)


## Requirements

- Python 3.10+
- Tkinter

## Installation

Clone the repository:

```bash
git clone https://github.com/Sinonego/ASCII-Aquarium
```

Navigate to the project directory:

```bash
cd fih
```

Run the application:

```bash
python main.py
```

## Controls

You can drop food into the aquarium on left mouse click

## Technologies

- Python
- Tkinter
- Random
- Math
