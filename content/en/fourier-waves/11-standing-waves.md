---
title: "Standing waves: boundaries quantize"
short_title: 11 · Standing waves
module: 11-standing-waves
objectives:
  - id: OBJ-11-1
    text: Derive the standing wave 2 A sin(k x) cos(omega t) (and 2 A sin(k x) sin(omega t)) as the superposition of two counter-propagating travelling waves and read nodes and antinodes off the pointwise phasor sum.
  - id: OBJ-11-2
    text: Impose fixed-fixed, fixed-free, and free-free boundary conditions and derive the allowed wavenumbers (k_n = n pi/L; (n - 1/2) pi/L; n pi/L) and mode shapes, explaining why boundaries make the spectrum discrete.
  - id: OBJ-11-3
    text: Decompose an arbitrary initial shape into modes via a_n = <psi0, phi_n> and predict from the pluck position which harmonics are loud and which are absent.
  - id: OBJ-11-4
    text: Evolve psi(x, t) = sum a_n phi_n(x) cos(omega_n t) and explain why each mode is an independent harmonic oscillator.
  - id: OBJ-11-5
    text: Show that a standing wave's time-averaged energy flux is zero while energy oscillates between kinetic and potential within quarter-wavelength cells.
---

# Standing waves: boundaries quantize

(11-standing-waves-puzzle)=
## The puzzle: who told the string about integers

A guitar string can be pulled aside into any shape your fingers can form — smoothly curved, sharply
kinked near the bridge, lifted anywhere along the neck. Nothing in the wave equation itself picks
out special wavelengths: on an infinite string, every wavenumber $k$ and every frequency
$\omega = v k$ is equally legal. Yet the moment you clamp the string at two frets and let go, only
one discrete ladder of pitches can ever sound: $f_1, 2f_1, 3f_1, \dots$. Touch the midpoint lightly
with a finger while plucking, and the note jumps up an exact octave to $2f_1$. Pluck near the
bridge and the tone turns bright and nasal; pluck right in the middle and it turns hollow and soft.

Nothing changed about the string's tension or density. The only thing added to [module
08](../waves/08-wave-equation.md) was two ends.

:::{important} The question
Who told the string about integers — and once a shape is released between two ends, how do those
discrete modes carry its motion and its energy?
:::

(11-standing-waves-predict)=
## Predict before you calculate

Commit to an answer for each before running anything.

1. Pluck a fixed-fixed guitar string *exactly* at its midpoint $x_p = L/2$ and release it from rest.
   Is the second harmonic (the octave, $2f_1$) present in the sound?
2. Superpose two identical sinusoidal waves travelling in opposite directions along a string. Does
   their sum travel left, travel right, or stay in place — and how much net energy does it carry
   past a point over one cycle?
3. Where along the string should you pluck for the mellowest tone (least high-harmonic content),
   and where for the brightest?
4. Twice every period, a vibrating string in a single standing mode passes through completely flat,
   $y(x, t) = 0$ everywhere. At that instant, where is the string's energy?

:::{note} Why we ask first
Two misconceptions live in questions 1 and 4. Many people expect a plucked string to vibrate at
just one frequency — its fundamental (`pluck-single-frequency`) — whereas the corner under the
finger actually excites an infinite comb of harmonics whose weights move as the finger moves. And
when the string snaps through flat, it looks momentarily empty (`flat-string-no-energy`), when in
fact every millijoule it started with is still on the string, all of it kinetic.
:::

(11-standing-waves-explore)=
## Explore the model

Two animations, both computed directly from `wavelab.waves`.

:::{figure} ../media/standing-two-waves.mp4
:width: 100%

Two counter-propagating waves making one standing mode ($n = 3$, $L = 1\text{ m}$, $v = 20\text{ m/s}$),
and what its energy does underneath. **Top:** a right-moving half-wave (orange dashed) and an
identical left-moving half-wave (green dashed) glide straight through each other; their sum (solid
blue) never travels anywhere. At the interior nodes $x = L/3$ and $2L/3$ (black dots), the orange
and green waves are exact mirror opposites at every instant and cancel cleanly. **Bottom:** kinetic
energy density $u_K$ (orange) and potential energy density $u_P$ (green) of the same run, computed
from `waves.simulate_string`. Whenever the blue string passes through flat, $u_P$ drops to zero
while $u_K$ peaks at the antinodes — not a microjoule is lost.
:::

:::{figure} ../media/standing-pluck-modes.mp4
:width: 100%

A triangular pluck at $x_p = L/3$, decomposed into modes and then released. **First half (frozen
at $t = 0$):** modes $n = 1, 2, \dots, 16$ are added one by one (solid blue) onto the dashed
triangle while their normalized weights $|a_n|/|a_1|$ light up below. Every third slot
($n = 3, 6, 9, 12, 15$, circled) stays completely empty: those modes have a node at $x_p = L/3$,
so pulling the string there cannot excite them. **Second half (released):** the string evolves for
one fundamental period via `waves.modal_synthesize` while the first two active modes ($n = 1$ in
orange, $n = 2$ in green) oscillate independently underneath, each at its own frequency
$\omega_n = n\omega_1$, and re-sum into the travelling kinks of the plucked triangle.
:::

:::{admonition} Model specification
:class: model-spec
- **System:** a uniform ideal string of length $L$, tension $T$, and linear mass density $\mu$, represented on the orthonormal eigenbasis $\{\phi_n(x)\}$ selected by its end conditions.
- **Dynamics:** the linear wave equation $\mu\,y_{tt} = T\,y_{xx}$; in modal coordinates, a ladder of independent module-01 harmonic oscillators $\ddot{q}_n + \omega_n^2 q_n = 0$ with $\omega_n = v k_n$ and $v = \sqrt{T/\mu}$.
- **Boundary:** fixed-fixed ($y(0) = y(L) = 0$), fixed-free ($y(0) = y_x(L) = 0$), or free-free ($y_x(0) = y_x(L) = 0$), each selecting its own discrete set of wavenumbers $k_n$.
- **Ensemble:** deterministic; frequency-reading noise in the laboratory's measurement cell is Gaussian, independent, and seeded.
- **Ignored:** bending stiffness (inharmonicity), air and internal damping, coupling to a soundboard, and large-amplitude nonlinearity.
- **Valid when:** slopes remain small ($|y_x| \ll 1$), ends are genuinely ideal, and the initial shape is smooth enough for the retained modal truncation $N$.
- **Failure modes:** truncation ringing near a sharp pluck corner (Gibbs in space); using one boundary condition's basis for another; mistaking stiff-string octave stretching (real physics, deferred to module 13) for numerical error.
:::

:::{admonition} Open the laboratory
:class: tip
Run it in your browser, no installation required:
[laboratory 11 — standing waves](/lite/lab/index.html?path=en/labs/11-standing-waves.ipynb).
Python takes a few seconds to start the first time.

To run it locally instead: `uv run jupyter lab notebooks/en/labs/11-standing-waves.ipynb`.
:::

Run the laboratory now, then come back. Five things are worth watching before you read on:

- Superpose two counter-propagating waves at several wavenumbers and watch where the nodes sit.
- Decompose triangular plucks at $x_p = L/2$, $L/3$, and $L/5$ and watch whole harmonic families
  vanish from the spectrum.
- Evolve a plucked string two independent ways — by `waves.modal_synthesize` and by
  `waves.simulate_string` — and measure how fast they agree as the grid refines.
- Catch a standing mode at the exact flat instant $t = T/4$ and integrate $u_K$ and $u_P$, then
  average the energy flux at stations along the string over a cycle.
- Fit the wave speed $v \pm \sigma_v$ from eight noisy mode frequencies and see why using eight
  modes beats using the fundamental alone by a factor of fourteen, not $\sqrt{8}$.

(11-standing-waves-derive)=
## Derive the result

A standing wave can be reached from two completely different directions: from travelling waves
interfering in place, and from solving the wave equation directly between two walls. We derive both
and then put them side by side — because reconciling the two pictures is the conceptual spine of
this whole part of the course.

### Picture 1: two travelling waves going nowhere together

Take two sinusoidal travelling waves of the same amplitude $A$, wavenumber $k$, and frequency
$\omega = v k$, running in opposite directions in the course's phase convention:

$$
\psi(x, t)
= \Real\!\left[A\,e^{\ii(kx - \omega t)}\right]
- \Real\!\left[A\,e^{\ii(-kx - \omega t)}\right]
= \Real\!\left[A\left(e^{\ii kx} - e^{-\ii kx}\right) e^{-\ii\omega t}\right].
$$

Because $e^{\ii kx} - e^{-\ii kx} = 2\ii\sin(kx)$, taking the real part turns the travelling phase
$kx \mp \omega t$ into a **product** of a pure function of space and a pure function of time:

$$
\psi(x, t) = 2A\sin(kx)\sin(\omega t).
$$

Adding the two waves instead of subtracting — or shifting the phase of each travelling wave by
$\pi/2$, which gives a release from rest — produces the matching cosine-in-time form,

$$
\Real\!\left[\frac{A}{\ii}\,e^{\ii(kx - \omega t)}\right]
+ \Real\!\left[\frac{A}{\ii}\,e^{\ii(-kx - \omega t)}\right]
= 2A\sin(kx)\cos(\omega t).
$$

Read this pointwise with [module 00](../foundations/00-phasors.md)'s phasors. At each position $x$,
the two counter-propagating waves contribute two arrows of length $A$ whose relative angle is
$2kx$, fixed in time. Wherever $kx = m\pi$, the two arrows point opposite ways and cancel forever:
those points are **nodes** (zero motion at every instant). Midway between them, where
$kx = (m + \tfrac12)\pi$, the arrows align and swing together to amplitude $2A$: those are
**antinodes**. Every point between two adjacent nodes moves strictly in phase; crossing a node
flips the phase by $\pi$. Nothing propagates along $x$.

### Picture 2: the eigenvalue problem — why boundaries quantize

Now forget travelling waves and ask directly what solutions of $\psi_{tt} = v^2\psi_{xx}$ have a
fixed spatial shape oscillating harmonically in time. Try the separated form
$\psi(x, t) = \phi(x)\cos(\omega t)$ (or with $\sin(\omega t)$). Substituting into the wave
equation cancels the time factor and leaves an ordinary differential equation in space:

$$
\frac{\mathrm{d}^2\phi}{\mathrm{d}x^2} + k^2\phi = 0,
\qquad
k = \frac{\omega}{v},
$$

whose general solution is $\phi(x) = C\sin(kx) + D\cos(kx)$. So far, *any* real $k > 0$ works. The
boundaries are what discard almost all of them:

1. **Fixed–fixed** ($\phi(0) = 0$, $\phi(L) = 0$ — a guitar or violin string). Setting $\phi(0) = 0$
   kills the cosine ($D = 0$). Setting $\phi(L) = C\sin(kL) = 0$ without killing the whole wave
   forces $kL = n\pi$:

   $$
   k_n = \frac{n\pi}{L},
   \qquad
   \omega_n = \frac{n\pi v}{L},
   \qquad
   \phi_n(x) = \sqrt{\frac{2}{L}}\sin(k_n x),
   \qquad n = 1, 2, 3, \dots
   $$

   The frequencies form the complete harmonic series $f_n = n f_1$ with $f_1 = v/(2L)$: an integer
   number of half-wavelengths fits between the two walls, $L = n(\lambda_n/2)$.

2. **Fixed–free** ($\phi(0) = 0$, $\phi'(L) = 0$ — a string with a ring on a rod at one end, or a
   stopped air column such as a clarinet). Again $D = 0$, and now $\phi'(L) = Ck\cos(kL) = 0$
   forces $kL = (n - \tfrac12)\pi$:

   $$
   k_n = \frac{(n - \tfrac12)\pi}{L},
   \qquad
   \omega_n = \frac{(n - \tfrac12)\pi v}{L},
   \qquad
   \phi_n(x) = \sqrt{\frac{2}{L}}\sin(k_n x),
   \qquad n = 1, 2, 3, \dots
   $$

   An odd number of quarter-wavelengths fits in $L$, giving only **odd** multiples of the
   fundamental: $f_1, 3f_1, 5f_1, \dots$ with $f_1 = v/(4L)$. Every even harmonic is missing — which
   is why a clarinet sounds hollow compared with a flute of the same length.

3. **Free–free** ($\phi'(0) = 0$, $\phi'(L) = 0$ — an open-open organ pipe or a bar suspended at
   its nodes). Zero slope at $x = 0$ kills the sine ($C = 0$), and $\phi'(L) = -Dk\sin(kL) = 0$
   allows $k_n = n\pi/L$ for $n = 0, 1, 2, \dots$:

   $$
   \phi_0(x) = \sqrt{\frac{1}{L}},
   \qquad
   \phi_n(x) = \sqrt{\frac{2}{L}}\cos(k_n x) \quad (n \ge 1).
   $$

   For $n \ge 1$, the frequency ladder is the same $f_n = n v/(2L)$ as fixed–fixed, with antinodes
   at the ends instead of nodes. The $n = 0$ mode ($k_0 = 0$, $\omega_0 = 0$) is a uniform shift of
   the whole string — rigid translation with zero stretching, unpacked in the advanced section.

:::{admonition} Boundary quantization and equivalence of the two pictures
:class: theorem
Confining a linear wave to $[0, L]$ turns its continuous dispersion line $\omega = vk$ into a
discrete ladder of eigenfunctions $\phi_n(x)$ and allowed wavenumbers:

$$
\boxed{\;
k_n =
\begin{cases}
n\pi/L & \text{fixed–fixed } (n = 1, 2, \dots) \\
(n - \tfrac12)\pi/L & \text{fixed–free } (n = 1, 2, \dots) \\
n\pi/L & \text{free–free } (n = 0, 1, 2, \dots)
\end{cases}
\;}
$$

The two derivations are the same physics seen from two angles. Each eigenmode *is* the
superposition of two counter-propagating travelling waves: the walls supply the reflected partner
with [module 10](../waves/10-impedance.md)'s reflection coefficients $r = -1$ (fixed) or $r = +1$
(free). A wave bouncing back and forth reproduces itself in phase after one round trip of length
$2L$ if and only if the round-trip phase $2kL$ plus the two end-reflection phase shifts equals an
integer multiple of $2\pi$ — which gives $2kL = 2n\pi$ for fixed–fixed (two $\pi$ flips cancel)
and free–free (no flips), and $2kL + \pi = 2n\pi$ for fixed–free (one $\pi$ flip). The boundaries,
not the string, are what know about integers.
:::

### Normalizing the basis, and decomposing an arbitrary shape

The prefactors $\sqrt{2/L}$ (and $\sqrt{1/L}$ for free–free $n = 0$) are chosen so that the
eigenfunctions are **orthonormal** on $[0, L]$:

$$
\langle \phi_m, \phi_n \rangle
\equiv \int_0^L \phi_m(x)\,\phi_n(x)\,\mathrm{d}x
= \delta_{mn}.
$$

This is [module 03](../foundations/03-fourier-series.md)'s orthogonality moved from time $[0, T]$
to space $[0, L]$, and [module 07](../normal-modes/07-normal-modes.md)'s orthonormal eigenvectors
carried to a continuum. Because the eigenfunctions are complete (a theorem of Sturm–Liouville
theory, used here without proof), *any* initial displacement $\psi_0(x)$ satisfying the boundary
conditions can be expanded uniquely as

$$
\psi_0(x) = \sum_n a_n\,\phi_n(x),
\qquad
a_n = \langle \psi_0, \phi_n \rangle = \int_0^L \psi_0(x)\,\phi_n(x)\,\mathrm{d}x.
$$

Written out for fixed–fixed ends, $\psi_0(x) = \sum_{n=1}^\infty c_n\sin(k_n x)$ with peak
amplitude $c_n = \sqrt{2/L}\,a_n = \tfrac{2}{L}\int_0^L \psi_0(x)\sin(k_n x)\,\mathrm{d}x$ — the
exact Fourier sine series of module 03. Working in the orthonormal coefficients $a_n$ (units
$\text{m}^{3/2}$, matching `wavelab.waves.modal_decompose`) removes every boundary-dependent factor
of $2/L$ from the energy formulas below.

Now apply this to a **triangular pluck** of height $h$ pulled aside at $x_p \in (0, L)$ and held at
rest. Equilibrium under tension requires $y_{xx} = 0$ everywhere except under the finger, so the
string forms two straight segments meeting at a corner at $x_p$. Integrating by parts twice turns
the corner's slope jump into a closed form:

$$
a_n = \frac{\sqrt{2}\,h\,L^{5/2}}{\pi^2 n^2\,x_p(L - x_p)}\,\sin\!\left(\frac{n\pi x_p}{L}\right).
$$

Two pieces of musical acoustics sit in one line:

- **The $1/n^2$ decay** is [module 03](../foundations/03-fourier-series.md)'s smoothness ladder
  applied in space: a continuous shape with a jump in slope (a corner) always has coefficients
  falling as $1/n^2$, so the $L^2$ truncation error of the first $N$ modes falls as $N^{-3/2}$.
- **The factor $\sin(n\pi x_p/L)$** is the value of mode $n$'s shape *at the pluck point*. Whenever
  mode $n$ has a node at $x_p$, $\sin(n\pi x_p/L) = 0$ and that harmonic is completely absent.
  Pluck at $L/2$ and every even harmonic ($2, 4, 6, \dots$) vanishes — settling prediction 1. Pluck
  at $L/3$ and every third harmonic ($3, 6, 9, \dots$) vanishes. Pluck close to the bridge
  ($x_p \ll L$) and $\sin(n\pi x_p/L)$ stays small for $n = 1$ while peaking for high $n$, tilting
  the balance toward high overtones and giving a bright, metallic timbre. A guitar pick's position
  is a graphic equalizer.

### Time evolution: infinitely many independent oscillators

Because the wave equation is linear, each mode in $\psi(x, t) = \sum_n q_n(t)\,\phi_n(x)$ satisfies
its own uncoupled equation of motion:

$$
\ddot{q}_n + \omega_n^2 q_n = 0,
\qquad
\omega_n = v k_n.
$$

For a string released from rest ($\psi(x, 0) = \psi_0(x)$, $\psi_t(x, 0) = 0$), each modal
coordinate simply runs as a [module 01](../oscillations/01-sho.md) cosine:

$$
\boxed{\;\psi(x, t) = \sum_n a_n\,\phi_n(x)\cos(\omega_n t).\;}
$$

This is [module 07](../normal-modes/07-normal-modes.md)'s normal-coordinate theorem with the finite
chain replaced by a continuum: the modes are independent harmonic oscillators and never exchange
energy with one another.

:::{admonition} Ideal flexible string
:class: model-assumption
The harmonic spacing $\omega_n = n\omega_1$ requires $v = \sqrt{T/\mu}$ to be independent of $k$.
That is true only because the model ignores bending stiffness. Real piano strings — especially thick
steel bass wires — have finite stiffness, which pushes high modes slightly sharp
($\omega_n = n\omega_1\sqrt{1 + B n^2}$). Module 13 returns to that shift as dispersion.
:::

### Energy in a standing wave: stored, not transported

Substituting $\psi(x, t) = \sum_n q_n(t)\phi_n(x)$ into [module 09](../waves/09-wave-energy.md)'s
energy integrals and using the orthonormality of both $\{\phi_n\}$ and $\{\phi_n'/k_n\}$, every
cross-term between distinct modes integrates to zero:

$$
E = \int_0^L \left(\frac{1}{2}\mu\,\psi_t^2 + \frac{1}{2}T\,\psi_x^2\right)\mathrm{d}x
  = \sum_n \left(\frac{1}{2}\mu\,\dot{q}_n^2 + \frac{1}{2}\mu\omega_n^2 q_n^2\right)
  = \sum_n E_n,
$$

where for a pluck release $E_n = \tfrac{1}{2}\mu(v k_n)^2 a_n^2$ is constant in time for each mode
separately (`wavelab.waves.modal_energies`).

Now check what happens inside a single mode $\psi(x, t) = A\sin(kx)\cos(\omega t)$. Its energy
densities and [module 09](../waves/09-wave-energy.md) flux $P = -T\,\psi_x\,\psi_t$ are

$$
u_K = \frac{1}{2}\mu\omega^2 A^2 \sin^2(kx)\sin^2(\omega t),
\qquad
u_P = \frac{1}{2}T k^2 A^2 \cos^2(kx)\cos^2(\omega t),
$$

$$
P(x, t) = \frac{1}{4}T k\omega A^2 \sin(2kx)\sin(2\omega t).
$$

:::{admonition} Zero net energy transport in a standing wave
:class: theorem
Averaged over a cycle, $\langle\sin(2\omega t)\rangle = 0$, so the time-averaged energy flux of a
standing wave is **identically zero everywhere**:

$$
\boxed{\;\langle P(x, t)\rangle_t = 0\quad \text{for every } x \in [0, L].\;}
$$

Furthermore, $P(x, t) = 0$ at *every instant* at every node ($\sin kx = 0$) and every antinode
($\cos kx = 0$). Energy never crosses a node or an antinode; it merely sloshes back and forth
inside each quarter-wavelength cell — all potential near the nodes at $t = 0$ (where the slope is
steepest), all kinetic near the antinodes at $t = T/4$ (where the string passes through flat at top
speed).
:::

That settles prediction 4 and falsifies `flat-string-no-energy`: at $t = T/4$, the string is
momentarily flat ($u_P = 0$ everywhere), and 100% of its energy sits in $u_K$, peaking at the
antinodes. A standing wave is a storage tank, not a pipeline — the exact mirror image of module
09's travelling wave, where $u_K = u_P$ pointwise and energy rides steadily at $v$.

(11-standing-waves-verify)=
## Verify computationally

Every number below is produced by `wavelab.waves` and pinned by a test in `tests/physics/`.

**1. Two pictures, machine precision.** Evaluating a two-mode fixed–fixed standing wave
($n = 1$ and $n = 3$) via `waves.modal_synthesize` and comparing it against
`waves.dalembert_solution` on the unbounded odd-periodic extension gives a maximum discrepancy
below $10^{-15}\text{ m}$ across the entire string and every sampled instant.

**2. Modal synthesis against leapfrog FDTD.** A smooth three-mode state evolved to $t = 0.7\,T_1$
by `waves.modal_synthesize` (independent cosines) and by `waves.simulate_string` (nearest-neighbour
stencil, no knowledge of sines or modes) agrees at second order in the grid spacing:

| Grid cells | $L^2$ discrepancy (m) | Factor per halving |
|---|---|---|
| 40 | $1.582\times10^{-5}$ | — |
| 80 | $3.983\times10^{-6}$ | 3.97 |
| 160 | $9.975\times10^{-7}$ | 3.99 |
| 320 | $2.495\times10^{-7}$ | 4.00 |

Fitted convergence order: $1.996$. Projecting each saved FDTD snapshot back onto the four-mode
basis shows every mode's energy $E_n(t)$ staying individually constant while the displacement
shape changes completely.

**3. Truncation rate of a pluck — smoothness in space.** For an asymmetric pluck at $x_p = 0.31\,L$
of height $10\text{ mm}$, the $L^2$ reconstruction error shrinks as $N^{-3/2}$:

| Retained modes $N$ | 4 | 8 | 16 | 32 | 64 | 128 |
|---|---|---|---|---|---|---|
| $L^2$ error (m) | $3.203\times10^{-4}$ | $1.025\times10^{-4}$ | $4.207\times10^{-5}$ | $1.493\times10^{-5}$ | $5.279\times10^{-6}$ | $1.871\times10^{-6}$ |

:::{admonition} Measured truncation slope and harmonic silencing
:class: numerical-observation
Fitting the log–log slope from $N = 8$ to $128$ yields $-1.455$ against the asymptotic $-3/2$
predicted by $a_n \propto 1/n^2$ (the same finite-$N$ approach module 03 measured for the triangle
wave in time). At $x_p = L/3$, `waves.modal_decompose` recovers every coefficient of
`waves.pluck_coefficients` to $10^{-6}$: the fundamental carries $68.39\%$ of the $0.9000\text{ mJ}$
total energy, mode 2 carries $17.10\%$, mode 3 carries $0.00\%$, mode 4 carries $4.27\%$, mode 5
carries $2.74\%$, and mode 6 carries $0.00\%$. The first 12 modes already hold $96.2\%$ of the
pluck's energy. Meanwhile, an FFT of one point's time trace shows a comb of sharp peaks at
$f_1, 2f_1, 4f_1, 5f_1, \dots$ — falsifying `pluck-single-frequency` directly.
:::

**4. The flat instant and zero mean flux.** Evolving mode $n = 2$ ($A = 5\text{ mm}$, $T = 4\text{ N}$,
$\mu = 0.01\text{ kg/m}$, $L = 1\text{ m}$) with `waves.simulate_string`:
- At $t = 0$: total energy $E_0 = 0.9869\text{ mJ}$ (100% potential, 0% kinetic).
- At the flat instant $t = T_2/4$: potential energy $E_P = 0.000000\text{ mJ}$, kinetic energy
  $E_K = 0.9869\text{ mJ}$ — identical to four figures (`flat-string-no-energy` falsified).
- Averaged over one complete period, the largest $|\langle P\rangle_t|$ at any grid point is
  $3.84\times10^{-8}$ of the peak instantaneous flux.

**5. Wave speed from noisy mode frequencies.** On a guitar-scale string ($L = 0.65\text{ m}$,
$T = 65\text{ N}$, $\mu = 1.2\text{ g/m}$, true $v = 232.737\text{ m/s}$, $f_1 = 179.03\text{ Hz}$),
corrupting the first eight mode frequencies with $1.5\text{ Hz}$ Gaussian noise and fitting the
slope of $f_n = n\,v/(2L)$ through the origin across 64 seeds gives
$v = 232.722 \pm 0.020\text{ m/s}$ (single-run scatter $0.159\text{ m/s}$). Using $f_1$ alone on
the exact same noisy data gives $232.684 \pm 0.224\text{ m/s}$ (single-run scatter
$1.793\text{ m/s}$).

:::{admonition} Why eight modes beat one by a factor of fourteen, not $\sqrt{8}$
:class: numerical-observation
Averaging eight identical measurements of $f_1$ would shrink the error bar by $\sqrt{8} = 2.83$.
Fitting the ladder $f_n = n f_1$ across $n = 1, \dots, 8$ shrinks it by
$\sqrt{\sum_{n=1}^8 n^2} = \sqrt{204} = 14.28$ — and the simulated ratio $1.793 / 0.159 = 11.3$
(exact theoretical ratio $14.28$ at large sample size) matches it. Higher harmonics act as a long
lever arm: the same $\pm 1.5\text{ Hz}$ reading jitter on $f_8 \approx 1432\text{ Hz}$ is eight
times smaller *fractionally* than on $f_1$. Measuring a whole spectrum beats refining one line.
:::

(11-standing-waves-transfer)=
## Transfer the idea

- **Back to [module 07](../normal-modes/07-normal-modes.md):** the $N$-mass chain's normal modes
  $\sin(p\pi j/(N+1))$ were already these $\phi_n(x)$, sampled on $N$ beads. Taking $N \to \infty$
  turned a finite matrix eigenvalue problem into a differential-operator eigenvalue problem — and
  nothing about orthogonality or independent modal energies changed.
- **Optical cavities (module 26) and laser resonators (module 44):** replace the string's walls
  with two mirrors separated by $L$. The exact same round-trip phase condition $2kL = 2n\pi$ picks
  out a discrete comb of longitudinal cavity modes $\Delta f = c/(2L)$ — a laser's discrete
  wavelengths are standing waves of light.
- **Guitar vs. piano:** a plucked guitar string starts with a triangular displacement and zero
  velocity ($a_n \propto \sin(n\pi x_p/L)/n^2$); a struck piano string starts flat with a localized
  hammer velocity ($b_n$ set by hammer width and contact time, evolving as $\sin(\omega_n t)$).
  Even at the same pitch, their modal recipes differ from the first millisecond.
- **Microwave-oven hot spots:** a microwave oven is a three-dimensional metal box (fixed–fixed
  walls in $x$, $y$, and $z$) supporting standing electromagnetic modes at $2.45\text{ GHz}$
  ($\lambda \approx 12.2\text{ cm}$, node-to-node spacing $\lambda/2 \approx 6.1\text{ cm}$).
  That is why food sits on a rotating turntable: without it, anything parked on a node stays cold.
- **Quantum mechanics (a preview):** a particle trapped in an infinite potential well of width $L$
  obeys the exact same equation $\phi'' + k^2\phi = 0$ with $\phi(0) = \phi(L) = 0$. Energy
  quantization in a box is boundary quantization — literally this module's $k_n = n\pi/L$.

(11-standing-waves-quiz)=
## Check your understanding

```{include} ../_generated/quiz-11-standing-waves.md
```

Exam-style problems for this module — including a guitar/phone-spectrogram measurement and a
clarinet-vs-flute derivation — are collected in [the problem set](11-standing-waves-problems.md).

(11-standing-waves-explain)=
## Explain it in your own words

Answer in a few sentences each. No formula will save you.

1. Why does an unbounded string accept every frequency, whereas a string between two clamps accepts
   only a discrete ladder? Give the explanation in *both* pictures (counter-propagating waves and
   boundary conditions).
2. A guitarist plucks an open string, then lightly touches its exact midpoint with a finger, and
   the note jumps up an octave. Explain what the finger kills, what it spares, and why pressing
   hard onto the fret does something completely different.
3. Describe where the energy of a single standing mode sits at $t = 0$, $t = T/8$, $t = T/4$, and
   $t = T/2$. Say why a wattmeter parked at any point on the string reads zero on average even
   though the string is vibrating violently.
4. Explain to a musician why plucking near the bridge sounds brighter than plucking over the sound
   hole, without using any trigonometry.

(11-standing-waves-advanced)=
## Advanced: rigid translation, struck strings, and Gibbs in space

:::{admonition} Advanced — safe to skip on a first pass
:class: advanced
Nothing later in the core course depends on this section.
:::

**The free–free $n = 0$ mode.** Most textbooks write the free–free wavenumbers as $k_n = n\pi/L$
for $n = 1, 2, \dots$ and quietly drop $n = 0$. Leaving it out makes the basis *incomplete*: every
$\cos(n\pi x/L)$ with $n \ge 1$ has zero spatial average, so no sum of them can represent a string
lifted bodily or drifting sideways as a whole. Including $\phi_0(x) = 1/\sqrt{L}$ ($k_0 = 0$,
$\omega_0 = 0$) closes the basis. Its modal equation is $\ddot{q}_0 = 0$, so
$q_0(t) = a_0 + b_0 t$: a uniform drift at the centre-of-mass velocity $v_{\text{cm}} = b_0/\sqrt{L}$,
carrying kinetic energy $E_0 = \tfrac{1}{2}\mu b_0^2 = \tfrac{1}{2}(\mu L) v_{\text{cm}}^2$ and
zero potential energy because a translated string is never stretched. `wavelab.waves` includes
$n = 0$ automatically for `"free-free"`.

**Struck strings (initial velocity).** A piano hammer hits a flat string ($\psi_0 = 0$) and imparts
a transverse velocity profile $v_0(x)$. Projecting $v_0$ onto the same orthonormal basis gives the
initial modal velocities $b_n = \langle v_0, \phi_n \rangle$, and each mode evolves as a sine
rather than a cosine:

$$
\psi(x, t) = \sum_n \left[a_n\cos(\omega_n t) + \frac{b_n}{\omega_n}\sin(\omega_n t)\right]\phi_n(x),
$$

with mode energy $E_n = \tfrac{1}{2}\mu\omega_n^2 a_n^2 + \tfrac{1}{2}\mu b_n^2$. Because
$b_n/\omega_n$ carries an extra factor of $1/n$ relative to $b_n$, a hard narrow hammer (whose
velocity profile has a sharp jump, $b_n \sim 1/n$) still gives displacement amplitudes falling as
$1/n^2$ — comparable with a pluck — whereas a soft felt hammer smooths the velocity profile and
rolls off high harmonics rapidly. `waves.modal_synthesize` and `waves.modal_energies` both accept
`b=` directly.

**Gibbs phenomenon in space.** A triangular pluck is continuous, so its modal series converges
uniformly with no overshoot at the corner — only a rounded tip that sharpens as $1/N$. Its
*slope* $\psi_x(x, 0)$, however, has a genuine jump at $x_p$: from $+h/x_p$ on the left to
$-h/(L - x_p)$ on the right. Differentiating the truncated modal series term by term therefore
reproduces [module 03](../foundations/03-fourier-series.md)'s $8.95\%$ Gibbs overshoot right at the
pluck point, in the string's tension force $-T\psi_x$ and potential energy density $u_P$, no matter
how many modes you keep. The mathematics did not care whether the variable was called $t$ or $x$.
