# Inclined Plane Simulation

An interactive Python simulation of an inclined plane with mass, demonstrating physics concepts through an interactive Dash web application.

## Features

- Interactive visualization of an inclined plane with a mass object
- Real-time parameter adjustment using sliders and text inputs:
  - Mass of the object (kg)
  - Inclination angle (degrees)
  - Plane length (meters)
  - External forces (Newtons)
- Physics calculations including:
  - Gravitational force components
  - Normal force
  - Friction force
  - Net acceleration
  - Motion simulation

## Installation

1. Clone this repository
2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Run the application locally:
```bash
python app.py
```

Then open your web browser and navigate to `http://localhost:8050`

## Project Structure

```
inclinedPlaneSimulation/
├── app.py                 # Main Dash application
├── src/
│   ├── physics.py        # Physics calculations
│   ├── visualization.py  # Plotting functions
│   └── layout.py         # UI layout components
├── assets/
│   └── style.css         # Custom CSS styles
├── tests/
│   └── test_physics.py   # Unit tests
├── requirements.txt      # Dependencies
└── README.md            # This file
```

## Physics Model

The simulation models the following physics:
- Gravitational force: F_g = mg
- Component parallel to plane: F_parallel = mg sin(θ)
- Component perpendicular to plane: F_perpendicular = mg cos(θ)
- Normal force: N = mg cos(θ) + F_external_perpendicular
- Acceleration down the plane: a = (mg sin(θ) + F_external_parallel) / m

## License

MIT License
