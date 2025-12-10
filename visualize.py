import matplotlib.pyplot as plt
import matplotlib.animation as animation
from oscillator import HarmonicOscillator

def run_animation(duration: float = 10.0):
    osc = HarmonicOscillator(dt=0.02)
    frames = int(duration / osc.dt)

    fig, ax = plt.subplots()
    ax.set_xlim(-2, 2)
    ax.set_ylim(-1, 1)
    line, = ax.plot([], [], 'o-', lw=2)

    def init():
        line.set_data([], [])
        return line,

    def update(frame):
        osc.step()
        line.set_data([osc.x, 0], [0, 0])  # einfache 1‑D‑Darstellung
        return line,

    ani = animation.FuncAnimation(fig, update, frames=frames,
                                  init_func=init, blit=True, interval=20)
    plt.title("Harmonischer Oszillator")
    plt.show()

if __name__ == "__main__":
    run_animation()