# PID Inverted Pendulum Simulation

A cart-pole (inverted pendulum) simulation with a PID controller written from scratch. The pole starts at a random angle and the controller pushes the cart to bring it upright and keep it there.

![Stable run](pid_pendulum/examples/stable_run.png)

## Features

- Nonlinear cart-pole dynamics with RK4 or Euler integration
- PID controller with output clamping, integral clamping, back-calculation anti-windup, and a first-order derivative filter
- Real-time Pygame animation and live Matplotlib plots (angle, angular rate, control output, error)
- Sliders to tune Kp, Ki, Kd while the simulation is running
- Force-impulse disturbance mid-run, with recovery time, overshoot, and steady-state error computed automatically
- CSV logs and JSON metrics saved for every run

## Running It

```bash
cd pid_pendulum
pip install -r requirements.txt
python main.py                                  # stable tuning
python main.py --config config_unstable.json    # bad tuning, pole falls
python main.py --headless --save-plot out.png   # no GUI, save summary plot
```

Other options: `--duration`, `--seed`, `--no-realtime`. All physics and controller parameters live in `config.json`.

## Project Layout

```text
pid_pendulum/
├── main.py                # simulation loop and CLI
├── physics.py             # cart-pole dynamics, RK4/Euler
├── pid.py                 # PID controller
├── visualizer.py          # Pygame rendering
├── plotter.py             # live plots and gain sliders
├── logger.py              # CSV logging and step-response metrics
├── config.json            # stable tuning
└── config_unstable.json   # degraded tuning for comparison
```

## Control Loop

Each time step:

1. Read the state `(x, x_dot, theta, theta_dot)`
2. Compute the PID force from the angle error
3. Apply the disturbance impulse if it's scheduled
4. Integrate the dynamics forward
5. Update the animation and plots, and log the step

## Results

Stable configuration, after a mid-run disturbance:

| Metric | Value |
|---|---|
| Recovery time | 0.14 s |
| Overshoot | 16.64% |
| Steady-state error | 0.0028° |

With the degraded tuning in `config_unstable.json` the controller can't recover and the pole falls:

![Unstable run](pid_pendulum/examples/unstable_run.png)

Each run writes `logs/run_<timestamp>.csv` and `logs/run_<timestamp>_metrics.json`.
