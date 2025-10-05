import pytest
from bandpass_filter import design

def test_calculate_rlc():
    R, L, C = design.calculate_rlc(f0_hz=1000, bw_hz=200, r_ohm=1000)
    assert R.magnitude == 1000
    assert L.magnitude > 0
    assert C.magnitude > 0

def test_simulate_circuit():
    circuit = design.build_circuit(f0_hz=1000, bw_hz=200, r_ohm=1000)
    freqs, v_out = design.simulate_circuit(circuit, f0_hz=1000, points=100)
    assert len(freqs) == 100
    assert len(v_out) == 100
    assert all(v >= 0 for v in v_out)