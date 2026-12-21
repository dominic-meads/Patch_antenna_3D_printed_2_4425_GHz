"""
Plot five patch antenna S11 Touchstone files on one graph.

Put this script and the five .s1p files in the same directory.
Install dependencies once with:
    python -m pip install matplotlib numpy scikit-rf

Then run:
    python plot_s11.py
"""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import skrf as rf


# Edit these filenames if your files have different names.
FILES = {
    "simulation": "simulation.s1p",
    "1": "1_S1P.s1p",
    "2": "2_S1P.s1p",
    "3": "3_S1P.s1p",
    "4": "4_S1P.s1p",
}


def main():
    folder = Path(__file__).resolve().parent

    fig, ax = plt.subplots(figsize=(10, 6), facecolor="white")
    ax.set_facecolor("white")

    for label, filename in FILES.items():
        path = folder / filename

        if not path.exists():
            raise FileNotFoundError(
                f"Missing file: {path}\n"
                "Place all five .s1p files in the same folder as this script, "
                "or edit the FILES dictionary."
            )

        network = rf.Network(str(path))

        # Convert complex S11 to magnitude in dB.
        s11 = network.s[:, 0, 0]
        s11_db = 20 * np.log10(np.maximum(np.abs(s11), 1e-15))
        frequency_ghz = network.f / 1e9

        ax.plot(
            frequency_ghz,
            s11_db,
            label=label,
            linestyle="--" if label == "simulation" else "-",
            linewidth=1.8,
        )

    ax.set_xlim(2.2, 2.6)
    ax.set_ylim(-70, 10)
    ax.set_xlabel("Frequency (GHz)")
    ax.set_ylabel("S11 (dB)")
    ax.set_title("Patch Antenna S11 Comparison")
    ax.grid(True, linestyle=":", linewidth=0.7, alpha=0.7)
    ax.legend()
    fig.tight_layout()

    output = folder / "s11_comparison.png"
    fig.savefig(output, dpi=300, facecolor="white")
    print(f"Graph saved to: {output}")

    plt.show()


if __name__ == "__main__":
    main()
