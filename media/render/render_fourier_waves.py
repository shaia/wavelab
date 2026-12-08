"""Render the demonstration animations for Part IV (standing waves, wave packets, dispersion).

Animations are produced from `wavelab` itself, so what a student watches is the same model
they can read, run and test — never a hand-drawn impression of it. Every string and mode shown
here comes directly from `wavelab.waves`.

Output is MP4, written by `_common.save`; see that module for why, and for the constraints the
format brings. The animations carry no words, so the same file serves both language sites; the
caption that explains each one is ordinary translated page prose.

Run:  uv run python media/render/render_fourier_waves.py
"""

from __future__ import annotations

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.animation import FuncAnimation  # noqa: E402

from _common import DPI, save  # noqa: E402
from wavelab import waves  # noqa: E402

BLUE = "#2563eb"
ORANGE = "#ea580c"
GREEN = "#059669"
PURPLE = "#7c3aed"
GREY = "0.55"

TENSION = 4.0  # N
MU = 0.01  # kg/m
SPEED = waves.wave_speed(TENSION, MU)  # 20 m/s
LENGTH = 1.0  # m
MM = 1e3  # metres to millimetres, for display only
MJ = 1e3  # joules to millijoules, for display only


# ---------------------------------------------------------------------------
# Module 11: standing waves
# ---------------------------------------------------------------------------


def render_standing_two_waves(n_frames: int = 240) -> None:
    """Two counter-propagating waves make a standing wave, and energy sloshes without leaving.

    Top panel: a right-moving half-wave (orange dashed) and an identical left-moving half-wave
    (green dashed) on a fixed-fixed string of length L = 1 m in mode n = 3, together with their
    sum (solid blue). At the interior nodes x = L/3 and x = 2L/3 (black markers) the two
    travelling halves are always exact opposites and cancel at every instant; midway between
    them they swing in step to twice the single-wave amplitude.

    Bottom panel: kinetic energy density u_K (orange) and potential energy density u_P (green)
    of the same standing mode, computed by `waves.kinetic_density` and `waves.potential_density`
    from `waves.simulate_string`. When the string passes through flat, u_P drops to zero and u_K
    reaches its peak at the antinodes — the visual falsifier for `flat-string-no-energy`.
    """
    mode = 3
    cells = 400
    dx = LENGTH / cells
    x = np.arange(cells + 1) * dx
    k = float(waves.mode_wavenumbers(mode, LENGTH, "fixed-fixed")[-1])
    omega = SPEED * k
    period = 2.0 * np.pi / omega
    amp = 0.006  # m (peak displacement of the standing wave)

    # Evolve two full periods with the FDTD solver so the energy densities come from the same
    # discrete model the laboratory uses, rather than from analytic derivatives.
    steps_per_frame = 20
    total_steps = n_frames * steps_per_frame
    dt = (2.0 * period) / total_steps
    assert SPEED * dt / dx < 1.0

    y0 = amp * np.sin(k * x)
    run = waves.simulate_string(
        y0, np.zeros_like(y0), dx, dt, TENSION, MU, total_steps, save_every=steps_per_frame
    )
    times = run.times[:n_frames]
    y_standing = run.y[:n_frames]
    dydt = run.dydt[:n_frames]
    dydx = np.gradient(y_standing, dx, axis=1)

    u_k = waves.kinetic_density(dydt, MU) * MJ
    u_p = waves.potential_density(dydx, TENSION) * MJ
    u_max = float(max(u_k.max(), u_p.max()))

    # The exact d'Alembert travelling halves behind y(x, t) = amp sin(k x) cos(omega t):
    #   (amp / 2) sin(k (x - v t)) + (amp / 2) sin(k (x + v t)).
    right_half = 0.5 * amp * np.sin(k * (x[np.newaxis, :] - SPEED * times[:, np.newaxis])) * MM
    left_half = 0.5 * amp * np.sin(k * (x[np.newaxis, :] + SPEED * times[:, np.newaxis])) * MM

    nodes_x = np.array([m * LENGTH / mode for m in range(1, mode)])

    fig, (wave_ax, energy_ax) = plt.subplots(
        2, 1, figsize=(9.0, 4.8), dpi=DPI, sharex=True, gridspec_kw={"height_ratios": [1.35, 1.0]}
    )

    wave_ax.set_xlim(-0.04 * LENGTH, 1.04 * LENGTH)
    wave_ax.set_ylim(-amp * MM * 1.35, amp * MM * 1.35)
    wave_ax.set_ylabel("y (mm)")
    wave_ax.axhline(0.0, color="0.88", lw=0.8)
    for wall in (0.0, LENGTH):
        wave_ax.plot([wall], [0.0], marker="|", markersize=18, color="0.3", mew=3)
    (right_line,) = wave_ax.plot([], [], color=ORANGE, lw=1.2, ls="--", alpha=0.8)
    (left_line,) = wave_ax.plot([], [], color=GREEN, lw=1.2, ls="--", alpha=0.8)
    (sum_line,) = wave_ax.plot([], [], color=BLUE, lw=2.2, zorder=4)
    wave_ax.plot(nodes_x, np.zeros_like(nodes_x), "o", color="0.15", markersize=6, zorder=5)

    energy_ax.set_xlim(-0.04 * LENGTH, 1.04 * LENGTH)
    energy_ax.set_ylim(-0.05 * u_max, 1.18 * u_max)
    energy_ax.set_xlabel("x (m)")
    energy_ax.set_ylabel("u (mJ/m)")
    energy_ax.axhline(0.0, color="0.88", lw=0.8)
    for nx in nodes_x:
        energy_ax.axvline(nx, color="0.88", lw=0.9, ls=":")
    (uk_line,) = energy_ax.plot([], [], color=ORANGE, lw=1.8)
    (up_line,) = energy_ax.plot([], [], color=GREEN, lw=1.8)
    uk_fill = [energy_ax.fill_between(x, 0.0, np.zeros_like(x), color=ORANGE, alpha=0.16)]
    up_fill = [energy_ax.fill_between(x, 0.0, np.zeros_like(x), color=GREEN, alpha=0.16)]
    fig.tight_layout()

    def update(frame: int):
        right_line.set_data(x, right_half[frame])
        left_line.set_data(x, left_half[frame])
        sum_line.set_data(x, y_standing[frame] * MM)
        uk_line.set_data(x, u_k[frame])
        up_line.set_data(x, u_p[frame])
        uk_fill[0].remove()
        up_fill[0].remove()
        uk_fill[0] = energy_ax.fill_between(x, 0.0, u_k[frame], color=ORANGE, alpha=0.16)
        up_fill[0] = energy_ax.fill_between(x, 0.0, u_p[frame], color=GREEN, alpha=0.16)
        return (right_line, left_line, sum_line, uk_line, up_line)

    save(FuncAnimation(fig, update, frames=n_frames, blit=False), fig, "standing-two-waves")


def render_standing_pluck_modes(
    build_frames: int = 120, evolve_frames: int = 180
) -> None:
    """A pluck at L/3: modal buildup showing the silent multiples of 3, then modal evolution.

    Phase 1 (`build_frames`): the string is frozen at t = 0 as modes n = 1, 2, ..., 16 are added
    one by one on top of the faint triangular pluck target. In the lower bar chart, every bar
    lights up as its mode enters the sum — and slots n = 3, 6, 9, 12, 15 stay visibly empty
    because each has a node at the pluck point x_p = L/3.

    Phase 2 (`evolve_frames`): the string is released and evolves for one full fundamental period
    via `waves.modal_synthesize` (with 32 modes), while the first two active modes (n = 1 in
    orange, n = 2 in green) oscillate independently underneath and re-sum into the travelling
    corners of the plucked string.
    """
    pluck_point = LENGTH / 3.0
    height = 0.01  # m
    x = np.linspace(0.0, LENGTH, 601)
    target = waves.pluck_shape(x, LENGTH, pluck_point, height) * MM

    n_bars = 16
    n_evolve = 32
    coeffs = waves.pluck_coefficients(n_evolve, LENGTH, pluck_point, height)
    basis = np.vstack(
        [waves.mode_shape(x, n, LENGTH, "fixed-fixed") for n in range(1, n_evolve + 1)]
    )
    # Cumulative partial sums at t = 0 for k = 1 .. n_bars.
    partial_sums = np.cumsum(coeffs[:n_bars, np.newaxis] * basis[:n_bars], axis=0) * MM

    # Phase 2 evolution over one fundamental period T_1 = 2 L / v.
    period1 = 2.0 * LENGTH / SPEED
    evolve_times = np.linspace(0.0, period1, evolve_frames, endpoint=False)
    full_motion = waves.modal_synthesize(
        coeffs, x, evolve_times, LENGTH, SPEED, "fixed-fixed"
    ) * MM
    mode1_motion = (
        coeffs[0]
        * basis[0][np.newaxis, :]
        * np.cos(SPEED * (np.pi / LENGTH) * evolve_times)[:, np.newaxis]
        * MM
    )
    mode2_motion = (
        coeffs[1]
        * basis[1][np.newaxis, :]
        * np.cos(SPEED * (2.0 * np.pi / LENGTH) * evolve_times)[:, np.newaxis]
        * MM
    )

    # Normalise bar heights to |a_1| = 1 so the relative weights read cleanly with no units clutter.
    bar_n = np.arange(1, n_bars + 1)
    bar_heights = np.abs(coeffs[:n_bars]) / abs(coeffs[0])

    fig, (string_ax, bar_ax) = plt.subplots(
        2, 1, figsize=(9.0, 4.8), dpi=DPI, gridspec_kw={"height_ratios": [1.45, 1.0]}
    )

    string_ax.set_xlim(-0.04 * LENGTH, 1.04 * LENGTH)
    string_ax.set_ylim(-height * MM * 1.25, height * MM * 1.25)
    string_ax.set_xlabel("x (m)")
    string_ax.set_ylabel("y (mm)")
    string_ax.axhline(0.0, color="0.88", lw=0.8)
    string_ax.axvline(pluck_point, color="0.86", lw=0.9, ls=":")
    for wall in (0.0, LENGTH):
        string_ax.plot([wall], [0.0], marker="|", markersize=18, color="0.3", mew=3)
    (target_line,) = string_ax.plot(x, target, color="0.72", lw=1.3, ls="--")
    (mode1_line,) = string_ax.plot([], [], color=ORANGE, lw=1.1, ls="--", alpha=0.0)
    (mode2_line,) = string_ax.plot([], [], color=GREEN, lw=1.1, ls="--", alpha=0.0)
    (string_line,) = string_ax.plot([], [], color=BLUE, lw=2.1, zorder=4)

    bar_ax.set_xlim(0.3, n_bars + 0.7)
    bar_ax.set_ylim(0.0, 1.15)
    bar_ax.set_xticks(bar_n)
    bar_ax.set_xlabel("n")
    bar_ax.set_ylabel("|a_n| / |a_1|")
    bars = bar_ax.bar(bar_n, np.zeros(n_bars), width=0.58, color=BLUE)
    # Mark the missing multiples of 3 with faint hollow circles at zero.
    silent = bar_n[bar_n % 3 == 0]
    bar_ax.plot(
        silent, np.full_like(silent, 0.03, dtype=float), "o", mfc="white", mec=ORANGE, mew=1.4
    )
    fig.tight_layout()

    # Hold the final partial sum briefly at the end of phase 1 before releasing the string.
    frames_per_mode = 6  # 16 * 6 = 96 frames building, 24 frames holding = 120 build_frames
    total_frames = build_frames + evolve_frames

    def update(frame: int):
        if frame < build_frames:
            active = min(n_bars, frame // frames_per_mode + 1)
            string_line.set_data(x, partial_sums[active - 1])
            target_line.set_alpha(0.9)
            mode1_line.set_alpha(0.0)
            mode2_line.set_alpha(0.0)
            for idx, bar in enumerate(bars):
                if idx < active:
                    bar.set_height(bar_heights[idx])
                    bar.set_facecolor(ORANGE if idx == 0 else (GREEN if idx == 1 else BLUE))
                    bar.set_alpha(1.0)
                else:
                    bar.set_height(0.0)
        else:
            step = frame - build_frames
            string_line.set_data(x, full_motion[step])
            target_line.set_alpha(0.28)
            mode1_line.set_data(x, mode1_motion[step])
            mode2_line.set_data(x, mode2_motion[step])
            mode1_line.set_alpha(0.75)
            mode2_line.set_alpha(0.75)
            for idx, bar in enumerate(bars):
                bar.set_height(bar_heights[idx])
                bar.set_facecolor(ORANGE if idx == 0 else (GREEN if idx == 1 else BLUE))
                bar.set_alpha(0.85)
        return (string_line, mode1_line, mode2_line, target_line, *bars)

    save(
        FuncAnimation(fig, update, frames=total_frames, blit=False),
        fig,
        "standing-pluck-modes",
    )


# ---------------------------------------------------------------------------
# Module 12: wave packets — phase and group velocity
# ---------------------------------------------------------------------------


def _render_packet_kinematics(
    omega_of_k,
    filename: str,
    n_frames: int = 200,
    duration: float = 17.0,
) -> None:
    """Shared renderer for a narrowband packet showing crest vs. envelope-centroid motion.

    Top panel: real wave field Re[psi(x, t)] (solid blue) inside its envelope +/- |psi(x, t)|
    (dashed green), with a green dot on the envelope centroid and an orange dot riveted to one
    carrier crest tracked directly by `waves.track_crest`, trailing its path across the packet.

    Bottom panel: space-time diagram (x horizontal, t vertical) sharing the x-axis with the
    wave above, plotting the worldlines of the centroid (green) and the marked crest (orange).
    In deep water the two lines cross (v_p = 2 v_g); in a nondispersive medium they stay
    strictly parallel (v_p = v_g).
    """
    n = 2048
    domain = 200.0
    dx = domain / n
    x = (np.arange(n) - n // 2) * dx
    k0 = 2.0
    sigma = 5.0
    x0 = -20.0
    wavelength = 2.0 * np.pi / k0

    psi0 = waves.gaussian_packet(x, k0, sigma, x0=x0)
    times = np.linspace(0.0, duration, n_frames)
    history = waves.propagate_dispersive(psi0, dx, omega_of_k, times)
    real_y = np.real(history)
    env = waves.envelope(history, dx)
    xc = waves.envelope_centroid(x, history)

    crest_start = x0 - 3.0 * wavelength
    crest_x = waves.track_crest(x, history, x_start=crest_start, max_step=0.45 * wavelength)
    crest_y = np.array(
        [float(np.interp(cx, x, real_y[i])) for i, cx in enumerate(crest_x)], dtype=float
    )
    centroid_env = np.array(
        [float(np.interp(cx, x, env[i])) for i, cx in enumerate(xc)], dtype=float
    )

    x_min, x_max = -44.0, 22.0
    mask = (x >= x_min) & (x <= x_max)
    x_view = x[mask]
    real_view = real_y[:, mask]
    env_view = env[:, mask]

    fig, (wave_ax, st_ax) = plt.subplots(
        2, 1, figsize=(9.0, 5.0), dpi=DPI, sharex=True, gridspec_kw={"height_ratios": [1.35, 1.0]}
    )

    wave_ax.set_xlim(x_min, x_max)
    wave_ax.set_ylim(-1.25, 1.25)
    wave_ax.set_ylabel("y")
    wave_ax.axhline(0.0, color="0.88", lw=0.8)
    (env_pos_line,) = wave_ax.plot([], [], color=GREEN, lw=1.3, ls="--", alpha=0.85)
    (env_neg_line,) = wave_ax.plot([], [], color=GREEN, lw=1.3, ls="--", alpha=0.85)
    (wave_line,) = wave_ax.plot([], [], color=BLUE, lw=1.7, zorder=3)
    (centroid_guide,) = wave_ax.plot([], [], color=GREEN, lw=1.0, ls=":", alpha=0.75)
    (crest_trail,) = wave_ax.plot([], [], color=ORANGE, lw=1.3, alpha=0.55, zorder=4)
    (centroid_dot,) = wave_ax.plot([], [], "o", color=GREEN, markersize=7.5, zorder=5)
    (crest_dot,) = wave_ax.plot([], [], "o", color=ORANGE, markersize=8.5, zorder=6)

    st_ax.set_xlim(x_min, x_max)
    st_ax.set_ylim(0.0, duration * 1.03)
    st_ax.set_xlabel("x (m)")
    st_ax.set_ylabel("t (s)")
    # Faint reference rays showing exact group and phase speeds from the initial positions.
    vg = waves.group_velocity(omega_of_k, k0)
    vp = waves.phase_velocity(omega_of_k, k0)
    st_ax.plot(x0 + vg * times, times, color=GREEN, lw=1.0, ls=":", alpha=0.35)
    st_ax.plot(crest_start + vp * times, times, color=ORANGE, lw=1.0, ls=":", alpha=0.35)
    (st_centroid_line,) = st_ax.plot([], [], color=GREEN, lw=2.0)
    (st_crest_line,) = st_ax.plot([], [], color=ORANGE, lw=2.0)
    (st_centroid_dot,) = st_ax.plot([], [], "o", color=GREEN, markersize=6.5, zorder=5)
    (st_crest_dot,) = st_ax.plot([], [], "o", color=ORANGE, markersize=7.0, zorder=6)
    fig.tight_layout()

    def update(frame: int):
        env_pos_line.set_data(x_view, env_view[frame])
        env_neg_line.set_data(x_view, -env_view[frame])
        wave_line.set_data(x_view, real_view[frame])
        centroid_guide.set_data([xc[frame], xc[frame]], [0.0, centroid_env[frame]])
        centroid_dot.set_data([xc[frame]], [centroid_env[frame]])
        crest_dot.set_data([crest_x[frame]], [crest_y[frame]])
        start_trail = max(0, frame - 60)
        crest_trail.set_data(crest_x[start_trail : frame + 1], crest_y[start_trail : frame + 1])

        st_centroid_line.set_data(xc[: frame + 1], times[: frame + 1])
        st_crest_line.set_data(crest_x[: frame + 1], times[: frame + 1])
        st_centroid_dot.set_data([xc[frame]], [times[frame]])
        st_crest_dot.set_data([crest_x[frame]], [times[frame]])
        return (
            env_pos_line,
            env_neg_line,
            wave_line,
            centroid_guide,
            crest_trail,
            centroid_dot,
            crest_dot,
            st_centroid_line,
            st_crest_line,
            st_centroid_dot,
            st_crest_dot,
        )

    save(FuncAnimation(fig, update, frames=n_frames, blit=False), fig, filename)


def render_packet_deep_water(n_frames: int = 200) -> None:
    """Signature deep-water packet: crests born at the rear, overtaking the group at v_p = 2 v_g."""
    _render_packet_kinematics(waves.omega_deep_water, "packet-deep-water", n_frames=n_frames)


def render_packet_nondispersive(n_frames: int = 200) -> None:
    """Same packet under omega = v |k| with v = v_g(water): crest and centroid stay locked."""
    v_match = waves.group_velocity(waves.omega_deep_water, 2.0)
    _render_packet_kinematics(
        lambda k: waves.omega_nondispersive(k, v_match),
        "packet-nondispersive",
        n_frames=n_frames,
    )


if __name__ == "__main__":
    render_standing_two_waves()
    render_standing_pluck_modes()
    render_packet_deep_water()
    render_packet_nondispersive()
