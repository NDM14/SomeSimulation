# test_oscillator.py
import pytest
from oscillator import HarmonicOscillator

def test_energy_conservation():
    """Energie darf bei kleiner Zeitschrittgröße fast konstant bleiben."""
    osc = HarmonicOscillator(dt=1e-4)    # sehr feiner Schritt
    E0 = osc.energy()
    for _ in range(10_000):
        osc.step()
    E_final = osc.energy()
    assert pytest.approx(E0, rel=1e-4) == E_final