import numpy as np

class HarmonicOscillator:
    """Einfacher Mass‑Spring‑Oscillator (Euler‑Verlet‑Integration)."""
    def __init__(self, m: float = 1.0, k: float = 1.0,
                 x0: float = 1.0, v0: float = 0.0, dt: float = 0.01):
        self.m, self.k, self.dt = m, k, dt
        self.x, self.v = x0, v0               # aktuelle Lage und Geschwindigkeit
        self.t = 0.0

    def step(self):
        """Ein Zeitschritt (Verlet):"""
        a = -self.k * self.x / self.m          # Beschleunigung
        self.x += self.v * self.dt + 0.5 * a * self.dt**2
        a_new = -self.k * self.x / self.m
        self.v += 0.5 * (a + a_new) * self.dt
        self.t += self.dt

    def energy(self) -> float:
        """Totale mechanische Energie."""
        kinetic = 0.5 * self.m * self.v**2
        potential = 0.5 * self.k * self.x**2
        return kinetic + potential