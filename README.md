# Bandpass Filter Package

This example designs, simulates, and plots a **series RLC bandpass filter** using PySpice.

## Features
- Automatic calculation of L and C based on target frequency and bandwidth.
- AC sweep simulation with PySpice.
- Frequency response plotting.
- Unit tests included.

## Installation
```bash
git clone https://github.com/abojji1/bandpass_filter.git
```

## Usage
```python
from bandpass_filter import design, plot

circuit = design.build_circuit(f0_hz=1000, bw_hz=200)
freqs, v_out = design.simulate_circuit(circuit, f0_hz=1000)
plot.plot_frequency_response(freqs, v_out, f0_target=1000)
```

## Testing
```bash
pytest tests
```