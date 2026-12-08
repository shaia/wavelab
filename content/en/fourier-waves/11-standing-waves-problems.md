---
title: "Problem set — standing waves"
short_title: 11 · Problems
---

# Problem set: standing waves

Exam-style problems. Work them with a pen before touching a computer; problems 5, 6, and 7 are meant
to be finished numerically or with a phone recording. Solutions and marking rubrics live with the
instructor material and are deliberately not on this site.

Throughout, a uniform ideal string of length $L$, tension $T$, and linear mass density $\mu$ has
wave speed $v = \sqrt{T/\mu}$ and $L^2$-orthonormal eigenfunctions $\phi_n(x)$ satisfying
$\int_0^L \phi_m(x)\phi_n(x)\,\mathrm{d}x = \delta_{mn}$.

## Problem 1 — two travelling waves, one standing mode

<!-- objectives: OBJ-11-1 -->

(a) Superpose two counter-propagating waves in the course convention,
$\psi(x, t) = \Real[A\,e^{\ii(kx - \omega t)}] - \Real[A\,e^{\ii(-kx - \omega t)}]$, and reduce the
sum to $2A\sin(kx)\sin(\omega t)$.

(b) Fix a position $x$ and draw the two complex phasors $A e^{\ii kx}$ and $-A e^{-\ii kx}$ in the
complex plane at $t = 0$ for $kx = 0$, $\pi/4$, $\pi/2$, and $\pi$. Read off the local oscillation
amplitude $|2A\sin(kx)|$ at each point directly from your sketches.

(c) Locate all nodes and antinodes on $[0, L]$ for the $n = 4$ fixed–fixed mode. State the distance
between adjacent nodes and between a node and the nearest antinode in terms of the wavelength
$\lambda_4$.

(d) Explain, in two sentences, why the relative phase between two points on opposite sides of a
node is $\pi$ at every instant, whereas on a travelling wave the relative phase between two points
varies continuously with their separation.

## Problem 2 — three boundary conditions and the clarinet's missing harmonics

<!-- objectives: OBJ-11-2 -->

(a) Starting from $\phi''(x) + k^2\phi(x) = 0$, derive the allowed wavenumbers $k_n$, normalized
eigenfunctions $\phi_n(x)$, and frequencies $f_n$ for all three boundary families: fixed–fixed,
fixed–free, and free–free. Be explicit about whether $n = 0$ is allowed in each case.

(b) Derive the same three wavenumber ladders from the round-trip phase condition using [module
10](../waves/10-impedance.md)'s reflection coefficients $r = -1$ (fixed end) and $r = +1$ (free
end). Verify that the two derivations give identical ladders.

(c) Model a flute as an open–open (free–free) air column and a clarinet as a closed–open
(fixed–free) air column, both of length $L = 0.66\text{ m}$ with sound speed $c = 343\text{ m/s}$.
Compute the lowest four sounding frequencies of each instrument.

(d) Why does the clarinet play roughly an octave lower than a flute of the same length, and why
does it lack every even harmonic? State one physical feature of a real clarinet (bell flare, tone
holes, reed stiffness) that our 1-D model ignores.

## Problem 3 — the triangular pluck and Parseval's check

<!-- objectives: OBJ-11-3, OBJ-11-4 -->

A fixed–fixed string of length $L$ is pulled aside to height $h$ at $x_p \in (0, L)$ and released
from rest.

(a) Compute the orthonormal modal coefficients $a_n = \int_0^L \psi_0(x)\phi_n(x)\,\mathrm{d}x$ by
integrating by parts twice, and show that

$$
a_n = \frac{\sqrt{2}\,h\,L^{5/2}}{\pi^2 n^2\,x_p(L - x_p)}\,\sin\!\left(\frac{n\pi x_p}{L}\right).
$$

(b) For $x_p = L/2$, write the ratio of the first four non-zero modal amplitudes to $a_1$, and list
which harmonics are completely absent. Repeat for $x_p = L/4$.

(c) Compute the initial potential energy $E_{\text{pluck}}$ directly in space from
$u_P = \tfrac{1}{2}T(\psi_0')^2$ on the two straight segments, and show that
$E_{\text{pluck}} = \frac{T h^2 L}{2 x_p(L - x_p)}$.

(d) Using $E_n = \tfrac{1}{2}\mu(v k_n)^2 a_n^2$, write out $\sum_{n=1}^\infty E_n$ and verify that
Parseval's identity $\sum_{n=1}^\infty E_n = E_{\text{pluck}}$ is equivalent to the series identity
$\sum_{n=1}^\infty \frac{\sin^2(n\pi u)}{n^2} = \frac{\pi^2}{2}u(1 - u)$ for $u = x_p/L$.

(e) Evaluate what fraction of the total pluck energy lives in the fundamental mode $n = 1$ when
plucked at $x_p = L/2$, $x_p = L/3$, and $x_p = L/10$. Comment on what a listener hears in each case.

## Problem 4 — energy bookkeeping in a standing wave

<!-- objectives: OBJ-11-5 -->

Consider a single fixed–fixed mode $\psi(x, t) = A\sin(k_n x)\cos(\omega_n t)$ on $[0, L]$.

(a) Compute the kinetic energy density $u_K(x, t)$, the potential energy density $u_P(x, t)$, and
the energy flux $P(x, t) = -T\,\psi_x\,\psi_t$. Verify directly that they obey the local continuity
equation $\partial_t(u_K + u_P) + \partial_x P = 0$.

(b) Integrate $u_K$ and $u_P$ over $[0, L]$ to find the total kinetic energy $E_K(t)$ and total
potential energy $E_P(t)$. Show that $E_K(t) + E_P(t)$ is independent of time, and evaluate both at
$t = 0$ and at the flat instant $t = T_n/4$.

(c) Identify every point on $[0, L]$ where $P(x, t) = 0$ at *all* times, and describe the regions
between which energy sloshes during each quarter-cycle.

(d) Show that $\langle P(x, t)\rangle_t = 0$ everywhere, and contrast the pointwise behaviour of
$u_K$ and $u_P$ here with [module 09](../waves/09-wave-energy.md)'s travelling wave, where
$u_K(x, t) = u_P(x, t)$ at every point and instant.

## Problem 5 — designing a pluck and watching harmonics decay

<!-- objectives: OBJ-11-3, OBJ-11-4 -->

*Computational.* Use `wavelab.waves` (`pluck_shape`, `modal_decompose`, `pluck_coefficients`,
`modal_synthesize`, `modal_energies`).

(a) On a guitar string ($L = 0.65\text{ m}$, $T = 65\text{ N}$, $\mu = 1.2\text{ g/m}$), design a
pluck position $x_p$ that silences the 7th harmonic completely while keeping the fundamental as
loud as possible. Verify numerically with `modal_decompose` that $|a_7|/|a_1| < 10^{-5}$. (Piano
makers famously strike strings near $L/7$ to suppress the dissonant 7th harmonic.)

(b) Real strings lose energy faster at high frequencies: model modal damping by multiplying each
mode's oscillation by $e^{-\gamma_n t}$ with $\gamma_n = \gamma_1 n^2$ (take
$\gamma_1 = 0.25\text{ s}^{-1}$). Synthesize the displacement at a pickup located at $x_r = 0.12\text{ m}$
for $0 \le t \le 2\text{ s}$ after plucking at $x_p = 0.10\text{ m}$ (near the bridge).

(c) Compute the spectrum of the pickup signal in three $0.25\text{ s}$ windows — immediately after
the pluck, at $t = 0.5\text{ s}$, and at $t = 1.5\text{ s}$ — using `wavelab.fourier.spectrum`.
Describe how the tone evolves over two seconds, and explain physically why a plucked string
sounds bright at the attack and nearly sinusoidal as it fades.

## Problem 6 — struck vs. plucked: piano against guitar

<!-- objectives: OBJ-11-3, OBJ-11-4 -->

*Challenge (analytical + computational).* Compare two ways of putting the *same total energy*
$E_0 = 1.0\text{ mJ}$ into a fixed–fixed string ($L = 1.0\text{ m}$, $T = 4.0\text{ N}$,
$\mu = 0.01\text{ kg/m}$) at $x_0 = 0.20\,L$:

- **Guitar pluck:** triangular displacement `waves.pluck_shape` at $x_0$, zero initial velocity.
- **Piano strike:** zero initial displacement, Gaussian initial velocity
  $v_0(x) = V_0 \exp[-(x - x_0)^2/(2 w^2)]$ of width $w = 0.03\,L$ (a soft hammer) and then
  $w = 0.005\,L$ (a hard hammer).

(a) Scale $h$ and $V_0$ so all three starts have the exact same total energy $E_0 = 1.0\text{ mJ}$
(verify with `waves.total_energy`).

(b) Decompose each start into 32 modes using `waves.modal_decompose` (passing `v0` for the strikes
to obtain `b`), and plot the per-mode energy fractions $E_n/E_0$ on a log scale against $n$ for all
three cases on one figure.

(c) Compare the asymptotic decay rate of $E_n$ at large $n$ for the pluck against the two hammers.
Explain why a soft felt hammer rolls off exponentially past $n \sim L/(\pi w)$, whereas a sharp
pluck has a power-law tail $E_n \propto 1/n^2$ that extends to arbitrarily high harmonics.

(d) Evolve the pluck and the soft strike for one fundamental period with `waves.modal_synthesize`
(passing `b=` for the strike) and verify both against `waves.simulate_string`.

## Problem 7 — a guitar string and a phone spectrogram

<!-- objectives: OBJ-11-2, OBJ-11-3 -->

*Real-experiment counterpart.* Use a guitar (or a taut rubber band stretched over a ruler between
two supports) and record three 3-second WAV clips with a phone:

1. Pluck near the midpoint ($x_p \approx L/2$).
2. Pluck near one end ($x_p \approx L/6$).
3. Pluck near one end while touching a finger lightly at the exact midpoint (natural harmonic),
   lifting the finger immediately after the pluck.

(a) Load each clip into Python (`scipy.io.wavfile.read`), compute its spectrum via
`wavelab.fourier.spectrum`, and locate the frequencies $f_n$ of the first six visible peaks.

(b) From clip 2, fit $f_n = n f_1$ through the origin and report $f_1 \pm \sigma_{f_1}$. Using the
measured string length $L$, deduce the wave speed $v = 2 L f_1$ with its propagated uncertainty.

(c) Compare the ratio $|A_2|/|A_1|$ between clip 1 and clip 2, and compare the ratio $|A_2|/|A_1|$
between clip 2 and clip 3. Explain why clip 1 suppresses the even harmonics while clip 3 suppresses
the *odd* harmonics.

(d) Check whether your measured $f_n / (n f_1)$ drifts slightly above 1 at high $n$. If it does,
state which assumption in the module's model specification is breaking down.
