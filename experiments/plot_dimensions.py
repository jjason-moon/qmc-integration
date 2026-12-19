"""Redraw the smooth integral comparison from the 44 existing measurements.

Run python -m experiments.plot_dimensions from the project root.
This step reads the existing CSV without rerunning the simulation.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def run(output_dir="results"):
    """Redraw all four panels with common logarithmic axes."""
    output_dir = Path(output_dir)
    data = np.loadtxt(output_dir / "smooth_dimensions.csv", delimiter=",", skiprows=1)
    target = output_dir / "smooth_dimensions_loglog.pdf"

    # Each panel explicitly uses the same limits. Set scales on each axis.
    fig, axes = plt.subplots(2, 2, figsize=(9.8, 7.4))
    fig.subplots_adjust(left=.092, right=.975, bottom=.104, top=.817,
                        wspace=.19, hspace=.47)
    for ax, d in zip(axes.flat, [2, 5, 10, 20]):
        rows = data[data[:, 0] == d]
        n, mc, halton, theory = rows[rows[:, 1].argsort(), 1:].T
        if not np.array_equal(n, 2**np.arange(5, 16)):
            raise ValueError(f"Expected N = 2^5 through 2^15 for d = {d}")
        if not np.all(np.isfinite(rows) & (rows > 0)):
            raise ValueError(f"Missing or nonpositive value for d = {d}")

        slope = np.polyfit(np.log(n), np.log(halton), 1)[0]
        ax.plot(n, mc, "o-", lw=1.9, ms=5.2, color="#2B62A4", label="MC (30 runs)")
        ax.plot(n, halton, "s-", lw=2.1, ms=5.2, color="#008064", label="Halton")
        ax.plot(n, theory, ls=(0, (4, 3)), lw=1.7, color="#BF5018", label="MC theory")

        # Plot the untransformed measurements. Matplotlib applies both logs.
        ax.set_xscale("log", base=2)
        ax.set_yscale("log", base=10)
        ax.set_xlim(2**4.55, 2**15.45)
        ax.set_ylim(3e-5, 1.20)
        powers = np.arange(5, 16, 2)
        ax.set_xticks(2**powers, [rf"$2^{{{k}}}$" for k in powers])
        ax.set_yticks([1, .1, .01, .001, .0001])
        ax.minorticks_off()
        ax.tick_params(labelsize=10, colors="#36485B", length=0, pad=6)
        ax.grid(which="major", lw=.75, color="#DAE2E9")
        ax.set_axisbelow(True)
        ax.spines[["top", "right"]].set_visible(False)
        ax.spines[["bottom", "left"]].set_color("#93A3AD")
        ax.set_title(f"$d = {d}$", loc="left", color="#152D43", fontsize=14, pad=9)
        ax.set_title(f"Halton slope  {slope:.3f}".replace("-", "−"), loc="right",
                     color="#006F58", fontsize=10.5, pad=9)
        print(f"d={d:2d}   x={ax.get_xscale()}   y={ax.get_yscale()}   slope={slope:.4f}")

    fig.suptitle("Integration error across dimensions", y=.983, fontsize=17,
                 fontweight="semibold", color="#152D43")
    handles, labels = axes[0, 0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="upper center", bbox_to_anchor=(.5, .94),
               ncol=3, frameon=False, fontsize=11, handlelength=2.6, columnspacing=2.5)
    fig.supxlabel("Points per estimate, $N$", y=.019, fontsize=12, color="#152D43")
    fig.supylabel("Relative RMSE", x=.010, y=.46, fontsize=12, color="#152D43")

    # Sanity check on the rendered coordinates before writing a vector PDF.
    fig.canvas.draw()
    for ax in axes.flat:
        sample = np.column_stack((2.**np.arange(5, 16), np.full(11, .01)))
        steps = np.diff(ax.transData.transform(sample)[:, 0])
        if not np.allclose(steps, steps[0]) or ax.get_yscale() != "log":
            raise RuntimeError("Logarithmic axes could not be verified.")
    with plt.rc_context({"pdf.fonttype": 42}):
        fig.savefig(target, metadata={"CreationDate": None, "ModDate": None})
    plt.close(fig)
    return target


if __name__ == "__main__":
    print("Saved", run().resolve())
