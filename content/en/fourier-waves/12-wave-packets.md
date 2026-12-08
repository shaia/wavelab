---
title: "Wave packets: phase and group velocity"
short_title: 12 · Wave packets
module: 12-wave-packets
objectives:
  - id: OBJ-12-1
    text: Compute v_p = omega/k and v_g = d omega/dk for a given omega(k) and state which observable each velocity describes.
  - id: OBJ-12-2
    text: Derive the two-wavenumber beat in space, showing that superposing k0 +/- dk gives a carrier at (k0, omega0) under an envelope moving at d omega/dk.
  - id: OBJ-12-3
    text: Construct a narrowband packet as a superposition of e^(i(kx - omega(k) t)) components and show via omega(k) ~ omega0 + v_g (k - k0) that the envelope translates rigidly at v_g.
  - id: OBJ-12-4
    text: Extract v_g from a noisy simulation by fitting the envelope centroid versus time, reporting value and uncertainty.
  - id: OBJ-12-5
    text: Explain why a phase velocity above c does not violate relativity, and identify which velocity carries information.
---

# Wave packets: phase and group velocity

(12-wave-packets-puzzle)=
## The puzzle: crests that outrun their own ring

Drop a stone into a still pond and film the expanding ring of ripples in slow motion. Keep your eyes
on one individual crest inside the ring. Something startling happens: the crest is born small at
the *rear* edge of the ring, grows as it marches forward through the middle of the group, overtakes
the whole packet, shrinks as it reaches the leading edge, and vanishes into flat water ahead —
while new crests keep rising behind it to take its place.

On the ideal string of [module 08](../waves/08-wave-equation.md), none of that ever happened: every
wavelength travelled at the same speed $v = \sqrt{T/\mu}$, so a pulse translated like a rigid
cardboard cutout. [Module 11](11-standing-waves.md) confined the wave between two walls and got a
discrete ladder of standing modes. Now we release the wave back into an unbounded medium — one
whose dispersion relation $\omega(k)$ is *not* a straight line through the origin — and a question
that never arose on an ideal string suddenly splits in two.

:::{important} The question
When a wave packet travels through a medium whose frequency $\omega(k)$ depends nonlinearly on
wavenumber, what exactly is doing the travelling — and how fast?
:::

(12-wave-packets-predict)=
## Predict before you calculate

Commit to an answer for each before running anything.

1. In a slow-motion film of a pond ring on deep water, do the individual ripple crests move faster
   than the ring as a whole, slower than the ring, or at the exact same speed?
2. In an ionized gas (a plasma) or a hollow metal waveguide, the wave crests travel *faster* than
   the speed of light in vacuum ($v_p > c$). Can you use such a medium to send a message faster than
   light?
3. Superpose two plane waves of equal amplitude with slightly different wavenumbers $k_0 + \Delta k$
   and $k_0 - \Delta k$ and corresponding frequencies $\omega_0 + \Delta\omega$ and
   $\omega_0 - \Delta\omega$. How fast does the slow beat envelope travel?
4. Suppose you halve a wave packet's spectral bandwidth $\Delta k$ (making the initial packet twice
   as wide in space). Does its envelope hold its shape together for a longer time or a shorter time?

:::{note} Why we ask first
Question 2 targets one of the most persistent misconceptions in wave physics: that a pulse travels
at the phase velocity $\omega/k$, so $v_p > c$ would break relativity (`packet-at-phase-velocity`).
An unmodulated monochromatic wave carries no message at all — it has already existed forever. To
send a signal you must *modulate* it into a packet, and the modulation travels at the group
velocity $\mathrm{d}\omega/\mathrm{d}k$, not the phase velocity. Even trying to "mark" a single
crest is itself a modulation, which immediately falls back to the group speed.
:::

(12-wave-packets-explore)=
## Explore the model

Two animations of the *exact same* initial narrowband Gaussian packet ($k_0 = 2.0\text{ rad/m}$,
$\lambda_0 = \pi \approx 3.14\text{ m}$, RMS intensity width $\sigma_0 = 5.0\text{ m}$), both
computed directly from `wavelab.waves.propagate_dispersive`, `waves.envelope_centroid`, and
`waves.track_crest`.

:::{figure} ../media/packet-deep-water.mp4
:width: 100%

A narrowband packet on deep water ($\omega(k) = \sqrt{g|k|}$, $g = 9.81\text{ m/s}^2$,
$k_0 = 2.0\text{ rad/m}$). **Top:** the real wave field $\Real[\psi(x, t)]$ (solid blue) inside its
envelope $\pm|\psi(x, t)|$ (dashed green). The green dot sits on the envelope centroid $x_c(t)$;
the orange dot is riveted to a single carrier crest tracked directly by `waves.track_crest`,
starting three wavelengths behind the peak. Over $17\text{ s}$, the orange crest rises out of the
rear, climbs straight over the green centroid at $t \approx 8.5\text{ s}$, pulls ahead, and shrinks
away at the leading edge. **Bottom:** space–time diagram ($x$ horizontal, $t$ vertical) sharing the
same $x$-axis. The orange worldline crosses the green worldline at exactly twice the speed:
$v_p = 2.21\text{ m/s}$ against $v_g = 1.11\text{ m/s}$.
:::

:::{figure} ../media/packet-nondispersive.mp4
:width: 100%

The exact same initial packet and marked crest, now propagated in a nondispersive medium
($\omega(k) = v|k|$ with $v = 1.11\text{ m/s}$, matching the deep-water group speed). **Top:** the
packet translates rigidly; the orange dot stays locked at its starting offset $3\lambda_0$ behind
the green centroid for the entire run. **Bottom:** the two worldlines are strictly parallel
($v_p = v_g = v$). Nothing is born at the rear and nothing dies at the front — the crest *is*
locked to the wave only when $\omega(k)$ is a straight line through the origin.
:::

:::{admonition} Model specification
:class: model-spec
- **System:** a narrowband wave packet — a smooth spatial envelope modulating a carrier $e^{\ii k_0 x}$ — propagating in an unbounded one-dimensional medium with a given real, even dispersion relation $\omega(k)$.
- **Dynamics:** exact linear spectral evolution $\psi(x, t) = \mathcal{F}^{-1}[A(k)\,e^{-\ii\omega(k)t}]$; each wavenumber advances its phase independently with no coupling between components.
- **Boundary:** infinite 1-D line in the physical model; approximated numerically by a wide periodic FFT domain whose edges stay many packet widths away from the pulse.
- **Ensemble:** deterministic; waveform noise in the laboratory's measurement pipeline is additive, independent, Gaussian, and seeded via `wavelab.measurement`.
- **Ignored:** absorption ($\Imag\,\omega = 0$), nonlinearity (steep waves), reflections from boundaries, and two-dimensional spreading of circular pond rings.
- **Valid when:** the spectrum is narrow around $k_0$ ($\Delta k \ll k_0$) and the propagation time is short compared with the dispersive spreading time ($t \ll \tau = 2\sigma_0^2/|\omega''(k_0)|$).
- **Failure modes:** broadband packets (no single $v_g$ applies to all components); periodic FFT wrap-around if the window is too small or the run too long; mistaking carrier crest arrival ($v_p$) for energy or message arrival ($v_g$).
:::

:::{admonition} Open the laboratory
:class: tip
Run it in your browser, no installation required:
[laboratory 12 — wave packets](/lite/lab/index.html?path=en/labs/12-wave-packets.ipynb).
Python takes a few seconds to start the first time.

To run it locally instead: `uv run jupyter lab notebooks/en/labs/12-wave-packets.ipynb`.
:::

Run the laboratory now, then come back. Four things are worth watching before you read on:

- Build a complex Gaussian packet, inspect its spectrum $|A(k)|$ with `fourier.spectrum`, and check
  that `envelope(np.real(psi), dx)` recovers $|\psi|$ without carrier ripple.
- Switch between the dispersion families (`omega_nondispersive`, `omega_deep_water`,
  `omega_lattice`, `omega_plasma`) and read $v_p$ (chord from the origin) and $v_g$ (tangent slope)
  straight off the $\omega(k)$ curve.
- Add Gaussian noise to a deep-water wave record, measure $v_g \pm \sigma_{v_g}$ from the windowed
  envelope centroid and $v_p \pm \sigma_{v_p}$ from a tracked crest, and check the ratio
  $v_g/v_p = 0.500$.
- Run the plasma family $\omega = \sqrt{\omega_p^2 + c^2 k^2}$: confirm $v_p > c$, $v_g < c$,
  $v_p v_g = c^2$, and watch the packet centroid stay strictly slower than $c$ while its crests
  outrun $c$.

(12-wave-packets-derive)=
## Derive the result

### Phase velocity: how fast a single crest moves

A monochromatic plane wave in the course convention is
$\psi(x, t) = \Real[A\,e^{\ii(kx - \omega t)}]$. Follow one point of constant phase — say a crest
where $kx - \omega t = 0$:

$$
x_{\text{crest}}(t) = \frac{\omega(k)}{k}\,t
\qquad\Longrightarrow\qquad
v_p(k) \equiv \frac{\omega(k)}{k}.
$$

Geometrically, on a plot of $\omega$ against $k$, $v_p(k)$ is the slope of the **chord** drawn from
the origin $(0, 0)$ to the point $(k, \omega(k))$. For an ideal string, $\omega(k) = vk$ is a
straight line through the origin, so every chord has the same slope $v$. The moment $\omega(k)$
curves, different wavenumbers have different phase speeds — and a single monochromatic wave extends
from $-\infty$ to $+\infty$ with uniform amplitude, carrying no start, no finish, and no
information.

### Two-wavenumber beats in space: where group velocity comes from

To localize a wave even slightly, we need at least two wavenumbers. Take two unit-amplitude
travelling waves with nearby wavenumbers $k_0 \pm \Delta k$ and frequencies $\omega(k_0 \pm \Delta k)$.
Defining their midpoint frequency $\omega_0 \equiv \tfrac12[\omega(k_0 + \Delta k) + \omega(k_0 - \Delta k)] \approx \omega(k_0)$
and half-difference $\Delta\omega \equiv \tfrac12[\omega(k_0 + \Delta k) - \omega(k_0 - \Delta k)]$,
we have $\omega(k_0 \pm \Delta k) = \omega_0 \pm \Delta\omega$ identically. Applying [module
00](../foundations/00-phasors.md)'s beats identity with $kx - \omega t$ in place of $\omega t$:

$$
\cos\!\big[(k_0 + \Delta k)x - (\omega_0 + \Delta\omega)t\big]
+ \cos\!\big[(k_0 - \Delta k)x - (\omega_0 - \Delta\omega)t\big]
= 2\cos(\Delta k\,x - \Delta\omega\,t)\,\cos(k_0 x - \omega_0 t).
$$

Two speeds stare straight out of that single line:

- The **fast carrier** $\cos(k_0 x - \omega_0 t)$ keeps constant phase along
  $x = (\omega_0 / k_0)\,t$, moving at the **phase velocity** $v_p = \omega_0/k_0$.
- The **slow envelope** $2\cos(\Delta k\,x - \Delta\omega\,t)$ — the train of lumps that actually
  carries the wave's energy — keeps constant phase along $x = (\Delta\omega / \Delta k)\,t$. In the
  narrowband limit $\Delta k \to 0$, that ratio becomes the derivative of $\omega(k)$ at $k_0$:

$$
v_g(k_0) \equiv \left.\frac{\mathrm{d}\omega}{\mathrm{d}k}\right|_{k = k_0}.
$$

Geometrically, $v_g(k_0)$ is the slope of the **tangent** to the $\omega(k)$ curve at $k_0$. That
settles prediction 3 immediately: the beat envelope moves at $\Delta\omega/\Delta k \to v_g$, not
at $\omega_0/k_0$.

### A general narrowband wave packet

Two wavenumbers give a periodic train of lumps, not one localized pulse. To make a single isolated
right-moving packet, work with a complex wave $\psi(x, t)$ whose real part $\Real[\psi(x, t)]$ is
the physical displacement, and superpose a continuous band of plane waves using [module
04](../foundations/04-fourier-transform.md)'s Fourier integral, advancing each wavenumber $k$ at its
own frequency $\omega(k)$:

$$
\psi(x, t) = \frac{1}{2\pi}\int_{-\infty}^{\infty} A(k)\,e^{\ii(kx - \omega(k) t)}\,\mathrm{d}k,
$$

where $A(k) = \int_{-\infty}^{\infty} \psi(x, 0)\,e^{-\ii kx}\,\mathrm{d}x$ is the initial spatial
spectrum. Because the spatial carrier carries $e^{+\ii k_0 x}$ (opposite in sign to module 04's
time phasor $e^{-\ii\omega_0 t}$), a right-moving complex packet has a one-sided spectrum sitting
around $+k_0$, whereas a real initial cosine $\cos(k_0 x)$ has peaks at both $+k_0$ and $-k_0$ and
would split into right- and left-moving copies. Conversely, given only a real narrowband waveform
$y(x) = \Real[\psi(x)]$, zeroing the $k < 0$ half of its FFT and doubling the $k > 0$ half rebuilds
the complex packet — the **analytic signal** — whose modulus recovers the smooth envelope without
carrier ripple (`wavelab.waves.envelope`).

For our canonical Gaussian packet
$\psi(x, 0) = \exp\!\big[-(x - x_0)^2/(4\sigma_0^2)\big]\,e^{\ii k_0(x - x_0)}$ (using $4\sigma_0^2$
in the amplitude rather than module 04's $2\sigma^2$ so that the *intensity*
$|\psi(x, 0)|^2 = \exp\!\big[-(x - x_0)^2/(2\sigma_0^2)\big]$ has exact RMS width $\sigma_0$), the
spatial spectrum is $A(k) \propto \exp\!\big[-\sigma_0^2(k - k_0)^2\big]$, so $|A(k)|^2$ is a
Gaussian centred on $+k_0$ with RMS bandwidth $\Delta k = 1/(2\sigma_0)$ — saturating module 04's
bandwidth theorem $\sigma_0 \Delta k = \tfrac12$. Its instantaneous centroid is the
intensity-weighted mean position

$$
x_c(t) = \frac{\int_{-\infty}^{\infty} x\,|\psi(x, t)|^2\,\mathrm{d}x}{\int_{-\infty}^{\infty} |\psi(x, t)|^2\,\mathrm{d}x}.
$$

Now suppose the packet is **narrowband** ($\Delta k \ll k_0$), so $A(k)$ is negligible outside a
small neighbourhood of $k_0$. Expand $\omega(k)$ in a Taylor series around $k_0$:

$$
\omega(k) = \omega_0 + v_g(k - k_0) + \frac{1}{2}\omega''(k_0)(k - k_0)^2 + \cdots,
\qquad
\omega_0 = \omega(k_0),
\quad
v_g = \omega'(k_0).
$$

:::{admonition} Linear-dispersion approximation
:class: approximation
Dropping the quadratic term $\tfrac12\omega''(k_0)(k - k_0)^2 t$ is valid while its accumulated
phase stays small across the packet's spectral support. For a Gaussian packet
$A(k) \propto \exp\!\big[-\sigma_0^2(k - k_0)^2\big]$, the $1/e$ amplitude half-width is
$\delta k = 1/\sigma_0 = 2\Delta k$; evaluating the quadratic phase there gives
$\tfrac12|\omega''(k_0)|(2\Delta k)^2\,t = t / \tau \ll 1$, where the characteristic spreading time
is $\tau \equiv 2\sigma_0^2 / |\omega''(k_0)|$. Halving the bandwidth $\Delta k$ doubles $\sigma_0$
and multiplies the envelope's rigid lifetime $\tau$ by **four** — settling prediction 4. What
happens when $t$ approaches and passes $\tau$ (pulse spreading and chirp) is the entire subject of
module 13.
:::

Substitute the linear approximation $\omega(k) \approx \omega_0 + v_g(k - k_0)$ into the Fourier
integral and write $k = k_0 + \kappa$:

$$
\begin{aligned}
\psi(x, t)
&\approx \frac{1}{2\pi}\int_{-\infty}^{\infty} A(k_0 + \kappa)\,
  e^{\ii[(k_0 + \kappa)x - (\omega_0 + v_g\kappa)t]}\,\mathrm{d}\kappa \\
&= e^{\ii(k_0 x - \omega_0 t)}
  \left[\frac{1}{2\pi}\int_{-\infty}^{\infty} A(k_0 + \kappa)\,
  e^{\ii\kappa(x - v_g t)}\,\mathrm{d}\kappa\right] \\
&= e^{\ii(k_0 x - \omega_0 t)}\,F(x - v_g t).
\end{aligned}
$$

To see the last equality, set $t = 0$: the bracket evaluates to
$\frac{1}{2\pi}\int_{-\infty}^{\infty} A(k_0 + \kappa)\,e^{\ii\kappa x}\,\mathrm{d}\kappa = \psi(x, 0)\,e^{-\ii k_0 x} \equiv F(x)$,
the initial complex envelope. At any later time $t$, $x$ inside the bracket is simply replaced by
$x - v_g t$, giving $F(x - v_g t)$.

:::{admonition} Rigid envelope transport at the group velocity
:class: theorem
Under the linear approximation $\omega(k) \approx \omega_0 + v_g(k - k_0)$, any narrowband wave
packet factors into a carrier moving at the phase velocity $v_p = \omega_0/k_0$ under an envelope
that translates rigidly without changing shape at the group velocity $v_g = \mathrm{d}\omega/\mathrm{d}k$:

$$
\boxed{\;
\psi(x, t) \approx e^{\ii(k_0 x - \omega_0 t)}\,F(x - v_g t),
\qquad
v_p = \frac{\omega(k_0)}{k_0},
\qquad
v_g = \left.\frac{\mathrm{d}\omega}{\mathrm{d}k}\right|_{k_0}.
\;}
$$

Geometrically, the components around $k_0$ interfere constructively only where their phases
$kx - \omega(k)t$ stay aligned across the band — where the rate of phase change with $k$ vanishes,
$\frac{\mathrm{d}}{\mathrm{d}k}[kx - \omega(k)t] = x - \omega'(k_0)t = 0$. The envelope sits on
that moving locus of constructive interference, while individual crests sit on the faster (or
slower) locus $k_0 x - \omega_0 t = \text{const}$.
:::

### Deep water: why pond crests march through their ring

For gravity waves on water much deeper than the wavelength, hydrodynamics gives the dispersion
relation $\omega(k) = \sqrt{g|k|}$ (`wavelab.waves.omega_deep_water`). For $k > 0$:

$$
v_p(k) = \frac{\omega}{k} = \sqrt{\frac{g}{k}},
\qquad
v_g(k) = \frac{\mathrm{d}\omega}{\mathrm{d}k} = \frac{1}{2}\sqrt{\frac{g}{k}} = \frac{1}{2}\,v_p(k).
$$

Every single crest moves at **twice** the speed of the packet — settling prediction 1. Because
$v_p = 2v_g$, a crest enters the ring at the trailing edge where $F(x - v_g t)$ is tiny, catches up
to the centre at relative speed $v_p - v_g = v_g$ (growing to full amplitude as it passes the
envelope peak), and runs out into the leading edge where $F \to 0$ and dies. The crest is not a
thing you can paint and mail across the pond: the pond water only bobs up and down, and the
constructive-interference peak of the *envelope* is what carries the stone's energy across the
surface.

### When $v_p > c$: plasma waves and relativity

Now consider a dispersion relation that appears both for radio waves in the ionosphere (a plasma
with plasma frequency $\omega_p$) and for light guided inside a hollow metal pipe (module 46, with
cutoff frequency $\omega_c$):

$$
\omega^2(k) = \omega_p^2 + c^2 k^2
\qquad\Longrightarrow\qquad
\omega(k) = \sqrt{\omega_p^2 + c^2 k^2}.
$$

Differentiating $\omega^2 = \omega_p^2 + c^2 k^2$ implicitly gives $2\omega\,\mathrm{d}\omega = 2c^2 k\,\mathrm{d}k$,
which immediately produces a remarkable identity:

$$
v_p(k) = \frac{\omega}{k} = c\sqrt{1 + \frac{\omega_p^2}{c^2 k^2}} > c,
\qquad
v_g(k) = \frac{\mathrm{d}\omega}{\mathrm{d}k} = \frac{c^2 k}{\omega}
       = \frac{c}{\sqrt{1 + \omega_p^2/(c^2 k^2)}} < c,
\qquad
\boxed{\;v_p\,v_g = c^2.\;}
$$

At every finite wavenumber, the phase velocity exceeds $c$ — and as $k \to 0$ (approaching the
cutoff $\omega \to \omega_p$), $v_p \to \infty$ while $v_g \to 0$. Below $\omega_p$,
$k^2 = (\omega^2 - \omega_p^2)/c^2 < 0$ has no real solution, so a wave cannot propagate and is
reflected (the cutoff behaviour unpacked further in the advanced section). Above $\omega_p$, nothing
physical ever beats light. A wave of crests moving at $v_p > c$ is like the intersection point of a
closing pair of scissors, or a lighthouse beam sweeping across the Moon: the point of constant phase
moves faster than $c$, while no energy or causal signal travels from one point of the wave to the
next at $v_p$. To send a bit of information you must turn the beam on, turn it off, or dent a crest
— all of which create a *modulation* whose envelope travels at $v_g < c$. That settles prediction 2
and falsifies `packet-at-phase-velocity`.

:::{admonition} Beyond group velocity: fronts, precursors, and anomalous dispersion
:class: open-question
In a lossless plasma, $v_g < c$ already protects causality. What if a medium has strong absorption
near an atomic resonance, where even $\mathrm{d}\omega/\mathrm{d}k$ can exceed $c$ or turn negative
(so-called "fast light" and "backward light")? Sommerfeld and Brillouin showed in 1914 that even
then, a genuine *front* — a sharp turn-on $\psi(0, t) = 0$ for $t < 0$ — has its high-frequency
tail governed by the refractive index $n(\omega) \to 1$ as $\omega \to \infty$, so the earliest
arriving signal (the forerunner or precursor) travels at *exactly* $c$, never faster. When $v_g > c$
occurs in an absorbing window, the medium is reshaping a smooth, already-present leading tail rather
than transmitting new information. Full front-velocity and causal-response analysis belongs to
complex dispersion (module 16) and waveguide propagation (module 46).
:::

(12-wave-packets-verify)=
## Verify computationally

Every number below is produced by `wavelab.waves` and pinned by a test in `tests/physics/`.

**1. Deep water: crest speed vs. centroid speed.** Launching our narrowband Gaussian packet
($k_0 = 2.0\text{ rad/m}$, $\sigma_0 = 5.0\text{ m}$, $x_0 = -20\text{ m}$, $N = 2048$ on
$[-100, 100)\text{ m}$) under `waves.omega_deep_water` ($g = 9.81\text{ m/s}^2$, spreading time
$\tau = 180.61\text{ s}$) for $0 \le t \le 17\text{ s}$:

| Observable | Analytic formula | Simulated fit | Relative difference |
|---|---|---|---|
| Group velocity $v_g$ | $1.1074\text{ m/s}$ | $1.1084\text{ m/s}$ | $+0.09\%$ |
| Phase velocity $v_p$ | $2.2147\text{ m/s}$ | $2.2093\text{ m/s}$ | $-0.24\%$ |
| Ratio $v_g / v_p$ | $0.5000$ | $0.5017$ | $+0.34\%$ |
| RMS width $\sigma(17\text{ s})$ | $5.0221\text{ m}$ | $5.0224\text{ m}$ | $+0.01\%$ |

Here the analytic width entry previews module 13's Gaussian spreading law
$\sigma(t) = \sigma_0\sqrt{1 + (t/\tau)^2}$ (growing by just $0.45\%$ because $t = 17\text{ s} \ll \tau$).
Why does the tracked peak of $\Real[\psi]$ run $0.24\%$ slower than $\omega_0/k_0$? Because a
local maximum of $E(x)\cos\phi$ sits where $E'\cos\phi = E k_0\sin\phi$, so the envelope's slope
pulls every crest slightly *toward* the envelope peak — forward on the trailing half, backward on
the leading half — trimming the peak's travel by $(1 - v_g/v_p)/(2 k_0^2\sigma_0^2)$, which equals
$1/(4 k_0^2\sigma_0^2) = 0.25\%$ on deep water at $k_0\sigma_0 = 10$ (and vanishes in a
nondispersive medium where $v_g = v_p$). Likewise, averaging $v_g(k) \propto k^{-1/2}$ over the
finite Gaussian band raises the exact packet centroid speed by $\tfrac38(\Delta k/k_0)^2 = +0.09\%$
(to $1.1084\text{ m/s}$). Narrowing the packet in $k$ shrinks both finite-bandwidth corrections as
$\sigma_0^{-2}$.

**2. Nondispersive limit and conservation.** Running the exact same packet under
`waves.omega_nondispersive` with $v = 1.107362\text{ m/s}$ matches the exact rigid translation
`waves.gaussian_packet(x, k0, sigma, x0 + v*t)` to a maximum error of $1.72\times 10^{-15}$, with
centroid and crest fits both returning $1.107362\text{ m/s}$. Across all dispersion families,
`waves.propagate_dispersive` conserves the spatial norm $\int|\psi|^2\,\mathrm{d}x$ to machine
precision (relative change $< 10^{-15}$) and every spectral magnitude $|A(k)|$ to
$2.0\times 10^{-16}$.

**3. Plasma branch ($v_p > c$, $v_g < c$, $v_p v_g = c^2$).** Evaluating `waves.omega_plasma` with
scaled constants $c = 2.0\text{ m/s}$ and $\omega_p = 3.0\text{ rad/s}$:

| $k_0\text{ (rad/m)}$ | $v_p / c$ | $v_g / c$ | $v_p v_g / c^2$ |
|---|---|---|---|
| $0.5$ | $3.1623$ | $0.3162$ | $1.000000$ |
| $1.0$ | $1.8028$ | $0.5547$ | $1.000000$ |
| $2.0$ | $1.2500$ | $0.8000$ | $1.000000$ |
| $4.0$ | $1.0680$ | $0.9363$ | $1.000000$ |

Propagating our narrowband packet at $k_0 = 2.0\text{ rad/m}$ for $10\text{ s}$ yields a tracked
crest speed of $v_p = 2.4970\text{ m/s} = 1.249\,c$ (exceeding $c$) while the envelope centroid
glides at $v_g = 1.5986\text{ m/s} = 0.799\,c$ (strictly below $c$) — falsifying
`packet-at-phase-velocity` directly.

**4. Measuring $v_g$ and $v_p$ from noisy wave records.** Corrupting the real deep-water wave
elevation $\Real[\psi(x, t)]$ with independent Gaussian noise ($\sigma_{\text{noise}} = 0.03$,
$N = 1024$ over $12\text{ s}$; 25 snapshots for the envelope centroid and 121 snapshots for crest
tracking), extracting the envelope via the analytic signal `waves.envelope`, and computing the
windowed centroid `waves.envelope_centroid(x, env, half_window=4*sigma)`:

:::{admonition} Windowed centroid recovery and $1/\sqrt{M}$ scaling
:class: numerical-observation
On a single seeded run (seed `2026`), fitting $x_c(t)$ and $x_{\text{crest}}(t)$ yields
$v_g = 1.1111 \pm 0.0024\text{ m/s}$ and $v_p = 2.2094 \pm 0.0012\text{ m/s}$, giving a measured
ratio $v_g / v_p = 0.5029 \pm 0.0011$. Compared against the noiseless finite-bandwidth values from
Table 1 ($v_g = 1.1084\text{ m/s}$, $v_p = 2.2093\text{ m/s}$, $v_g/v_p = 0.5017$), every estimate
agrees within $0.1\sigma$–$1.1\sigma$. Across $M = 32$ independent seeds, the ensemble mean is
$v_g = 1.1088 \pm 0.0006\text{ m/s}$ (single-run scatter $0.0036\text{ m/s}$), matching the
noiseless $1.1084\text{ m/s}$ within $0.7\sigma$ (and the $k_0$-limit $1.1074\text{ m/s}$ to
$0.13\%$), while the standard error shrinks with $M$ as $M^{-1/2}$. The window
`half_window = 4 * sigma` is essential: without it, the positive squared noise floor of the
analytic envelope ($\langle |\eta_a(x)|^2\rangle = 2\sigma_{\text{noise}}^2$) across the wide empty
domain pulls the global intensity centroid systematically toward $x = 0$ — the spatial cousin of
[module 08](../waves/08-wave-equation.md)'s photogate arrival window and [module
09](../waves/09-wave-energy.md)'s laboratory quadratic-noise bias.
:::

(12-wave-packets-transfer)=
## Transfer the idea

- **Next — module 13 (`13-dispersion`):** keeps the quadratic term $\tfrac12\omega''(k_0)(k - k_0)^2 t$
  that we dropped here, turning the rigid envelope $F(x - v_g t)$ into a broadening, chirped pulse
  whose width obeys $\sigma(t) = \sigma_0\sqrt{1 + (t/\tau)^2}$.
- **Back to [module 07](../normal-modes/07-normal-modes.md) and [module 11](11-standing-waves.md):**
  on the discrete mass–spring chain (`waves.omega_lattice`), $\omega(k) = \omega_{\max}|\sin(ka/2)|$
  has $v_g = (\omega_{\max} a / 2)\cos(ka/2)$. At the band edge $k = \pi/a$ (edge of the first
  Brillouin zone, $0 < k \le \pi/a$), the group velocity drops to *zero* while the phase velocity
  stays finite ($v_p = \omega_{\max} a/\pi$): the envelope stops moving, and evaluated on the
  discrete bead sites $x_j = ja$ — where $+k$ and $-k$ alias onto $\cos(j\pi - \omega_{\max} t) = (-1)^j\cos(\omega_{\max} t)$ —
  the packet becomes a standing wave.
- **Temporal coherence (module 27):** a real light source emits wave packets of finite duration
  $\Delta t \sim 1/\Delta\omega$; the spatial length $v_g \Delta t$ of those packets is the
  coherence length that sets whether an interferometer shows fringes.
- **Hollow waveguides (module 46) and optical fibers (module 47):** the exact plasma dispersion
  $\omega^2 = \omega_c^2 + c^2 k^2$ governs every hollow microwave waveguide, where signals ride at
  $v_g < c$ while phase fronts race ahead at $v_p > c$; in fiber links, the bandwidth needed for
  high bit rates fights against how fast $\mathrm{d}v_g/\mathrm{d}k$ tears pulses apart.
- **Quantum mechanics (unpacked below):** a free nonrelativistic electron is a wave packet with
  $\omega(k) = \hbar k^2 / (2m)$. Its group velocity $v_g = \hbar k / m = p/m$ equals the classical
  particle speed — twice its phase velocity, the exact mirror image of deep-water waves.

(12-wave-packets-quiz)=
## Check your understanding

```{include} ../_generated/quiz-12-wave-packets.md
```

Exam-style problems for this module — including the four dispersion families, lattice band-edge
stalling, stationary-phase asymptotics, and a slow-motion pond-ripple measurement — are collected in
[the problem set](12-wave-packets-problems.md).

(12-wave-packets-explain)=
## Explain it in your own words

Answer in a few sentences each. No formula will save you.

1. Narrate the slow-motion movie of a deep-water pond ring to someone who has never heard of a
   dispersion relation: where do individual crests appear, what do they do as they cross the ring,
   and why does the ring as a whole lag behind them?
2. Why is "how fast does the wave travel?" actually *two* different questions in a dispersive medium,
   and why did those two questions collapse into one on module 08's ideal string?
3. Suppose a colleague tries to beat the speed of light in a plasma ($v_p > c$) by sticking a tiny
   notch onto one crest so they can watch that notch arrive at $v_p$. Explain physically why their
   plan fails the instant they cut the notch.
4. Explain geometrically on a sketch of $\omega(k)$ vs. $k$ how to tell at a glance whether a
   medium's crests overtake its envelope ($v_p > v_g$) or lag behind its envelope ($v_p < v_g$).

(12-wave-packets-advanced)=
## Advanced: plasma cutoffs and free-particle quantum packets

:::{admonition} Advanced — safe to skip on a first pass
:class: advanced
Nothing later in the core course depends on this section.
:::

**The plasma hyperbola and the waveguide cutoff.** The curve $\omega^2 = \omega_p^2 + c^2 k^2$ is
the upper branch of a hyperbola asymptotic to the vacuum light line $\omega = c|k|$. At high
frequency ($\omega \gg \omega_p$), the curve hugs the light line, so both $v_p$ and $v_g$ approach
$c$: optical light sails straight through Earth's ionosphere almost undisturbed. Lower the
frequency toward $\omega_p$ (AM radio bands, a few megahertz) and the tangent flattens toward
horizontal while the chord from the origin grows steep: $v_g \to 0$ and $v_p \to \infty$, with
their product pinned to $v_p v_g = c^2$. Below $\omega_p$, $k^2 = (\omega^2 - \omega_p^2)/c^2 < 0$
becomes negative — $k$ turns purely imaginary, the wave cannot propagate, and the ionosphere
reflects AM radio back to the ground. Module 19 meets imaginary $k$ as evanescence, and module 46
derives the identical hyperbola for a hollow metal waveguide with $\omega_p$ replaced by the
geometric cutoff $\omega_c$.

**Matter waves: the mirror image of deep water.** For a free nonrelativistic quantum particle of
mass $m$, de Broglie's $p = \hbar k$ and Planck–Einstein's $E = \hbar\omega$ turn the kinetic
energy $E = p^2/(2m)$ directly into a quadratic dispersion relation:

$$
\omega(k) = \frac{\hbar k^2}{2m}.
$$

Its phase and group velocities are

$$
v_p(k) = \frac{\omega}{k} = \frac{\hbar k}{2m} = \frac{p}{2m},
\qquad
v_g(k) = \frac{\mathrm{d}\omega}{\mathrm{d}k} = \frac{\hbar k}{m} = \frac{p}{m} = 2\,v_p(k).
$$

Notice the exact reversal from deep water: where deep water had $\omega \propto k^{1/2}$ and
$v_g = \tfrac12 v_p$, the Schrödinger packet has $\omega \propto k^2$ and $v_g = 2 v_p$. Inside a
travelling matter-wave packet, probability-amplitude crests are born at the *leading* edge, march
backward through the packet, and vanish at the rear — while the probability envelope $|\psi|^2$
moves forward at the classical particle velocity $p/m$. Because $\omega''(k) = \hbar/m$ is a
non-zero constant everywhere, the quadratic Taylor expansion is exact at all times — and module 13's
Gaussian spreading law $\sigma(t) = \sigma_0\sqrt{1 + (t/\tau)^2}$ with
$\tau = 2m\sigma_0^2/\hbar$ becomes the exact free-particle Schrödinger spreading formula without
changing a single line of mathematics.
