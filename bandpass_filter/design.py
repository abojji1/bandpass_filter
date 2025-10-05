import PySpice.Logging.Logging as Logging
logger = Logging.setup_logging()
from PySpice.Spice.Netlist import Circuit
import numpy as np

"""
Core module for automatic bandpass filter design and simulation.
"""

def calculate_rlc(f0_hz, bw_hz, r_ohm=1000):
    """
    Calculate series RLC component values in a PySpice-compatible way.
    Use plain floats for R, L, C values (units in Ohm, H, F).
    """
    R = float(r_ohm)          # Ohms
    L = R / bw_hz             # Henry (H)
    C = 1 / ((2 * 3.14159265359 * f0_hz)**2 * L)  # Farads (F)
    return R, L, C

def build_circuit(f0_hz, bw_hz, r_ohm=1000):
    """
    Create PySpice Circuit object for bandpass filter.
    """
    R, L, C = calculate_rlc(f0_hz, bw_hz, r_ohm)
    circuit = Circuit('Automatic Bandpass Filter')
    circuit.SinusoidalVoltageSource('input', 'in', circuit.gnd, amplitude=1)  # Volts
    circuit.R(1, 'in', 'n1', R) #R connects node 'in' → 'n1'
    circuit.L(1, 'n1', 'n2', L) #L connects 'n1' → 'n2'
    circuit.C(1, 'n2', circuit.gnd, C) #C connects 'n2' → GND
    return circuit

def simulate_circuit(circuit, f0_hz, points=1000):
    """
    Runs an AC sweep simulation.
    Returns:
        freqs : np.array of frequencies (Hz)
        v_out : np.array of output voltage magnitudes
    """
    simulator = circuit.simulator(temperature=25, nominal_temperature=25)
    analysis = simulator.ac(start_frequency=f0_hz / 10,
                            stop_frequency=f0_hz * 10,
                            number_of_points=points,
                            variation='dec')
    freqs = np.array(analysis.frequency)
    v_out = np.abs(analysis['n2']) # node between the inductor and the capacitor
    return freqs, v_out