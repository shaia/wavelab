---
title: "Problem set — wave packets"
short_title: 12 · Problems
---

# Problem set: wave packets

Exam-style problems. Work them with a pen before touching a computer; problems 5 and 7 are meant to
be finished numerically or with a phone video. Solutions and marking rubrics live with the
instructor material and are deliberately not on this site.

Throughout, waves follow the course convention $\psi(x, t) = \Real[A\,e^{\ii(kx - \omega t)}]$,
phase velocity is $v_p(k) = \omega(k)/k$, and group velocity is
$v_g(k) = \mathrm{d}\omega/\mathrm{d}k$.

## Problem 1 — phase and group velocity across four media

<!-- objectives: OBJ-12-1 -->

Compute $v_p(k)$ and $v_g(k)$ analytically for $k > 0$, state whether $v_g < v_p$, $v_g = v_p$, or
$v_g > v_p$, and sketch $\omega(k)$ with a chord ($v_p$) and tangent ($v_g$) at one representative
$k_0$ for each of the following dispersion relations:

(a) Nondispersive ideal string: $\omega(k) = v k$.

(b) Deep-water gravity waves: $\omega(k) = \sqrt{g k}$.

(c) Capillary ripples on water (surface tension $\gamma$, density $\rho$):
$\omega(k) = \sqrt{(\gamma/\rho)\,k^3}$. In which direction do individual crests move relative to
the envelope here — forward (born at rear, dying at front) or backward (born at front, dying at
rear)?

(d) Monatomic mass–spring lattice ([module 07](../normal-modes/07-normal-modes.md)):
$\omega(k) = \omega_{\max}\sin(ka/2)$ for $0 < k \le \pi/a$ (the first Brillouin zone). Evaluate
both $v_p$ and $v_g$ in the long-wavelength limit $ka \ll 1$ and at the band edge $k = \pi/a$.

## Problem 2 — two-wavenumber beats and narrowband packet translation

<!-- objectives: OBJ-12-2, OBJ-12-3 -->

(a) Superpose two travelling cosines of equal amplitude $A$,
$\psi(x, t) = A\cos[(k_0 + \Delta k)x - (\omega_0 + \Delta\omega)t] + A\cos[(k_0 - \Delta k)x - (\omega_0 - \Delta\omega)t]$,
and factor the sum into a slow envelope multiplying a fast carrier. Identify the speed of the
carrier crests and the speed of the envelope maxima.

(b) Starting from the continuous wave packet
$\psi(x, t) = \frac{1}{2\pi}\int_{-\infty}^{\infty} A(k)\,e^{\ii(kx - \omega(k)t)}\,\mathrm{d}k$
with $A(k)$ concentrated within $\Delta k \ll k_0$ around $k_0$, expand
$\omega(k) = \omega_0 + v_g(k - k_0) + \frac{1}{2}\omega''(k_0)(k - k_0)^2 + \cdots$ and prove that
retaining only the linear term gives $\psi(x, t) \approx e^{\ii(k_0 x - \omega_0 t)}\,F(x - v_g t)$.

(c) For a Gaussian packet of initial RMS intensity width $\sigma_0$ (RMS bandwidth
$\Delta k = 1/(2\sigma_0)$ and $1/e$ spectral amplitude half-width $\delta k = 1/\sigma_0 = 2\Delta k$),
find the characteristic time $\tau$ at which the neglected quadratic phase
$\tfrac12|\omega''(k_0)|(\delta k)^2 t$ reaches unity, and confirm $\tau = 2\sigma_0^2/|\omega''(k_0)|$.
For deep-water waves at $k_0 = 2.0\text{ rad/m}$, evaluate $\tau$ for $\sigma_0 = 5.0\text{ m}$ and
for $\sigma_0 = 10.0\text{ m}$.

## Problem 3 — plasma dispersion, waveguide cutoffs, and causality

<!-- objectives: OBJ-12-1, OBJ-12-5 -->

A radio wave in Earth's ionosphere (or an electromagnetic mode in a hollow rectangular waveguide)
obeys $\omega^2 = \omega_p^2 + c^2 k^2$ with $\omega_p = 2\pi \times 9.0\text{ MHz}$ and
$c = 3.00\times 10^8\text{ m/s}$.

(a) Derive $v_p(k)$ and $v_g(k)$ for $k > 0$, and prove the exact identity $v_p v_g = c^2$.

(b) Evaluate $v_p / c$ and $v_g / c$ for a carrier frequency of $f = 15.0\text{ MHz}$ and again
for $f = 9.5\text{ MHz}$.

(c) A pulsed radio signal at $15.0\text{ MHz}$ travels $1500\text{ km}$ through a uniform plasma of
this density. How much later does the pulse envelope arrive than a simultaneous vacuum light flash
over the same path?

(d) Explain in one clear paragraph why $v_p = 3.1\,c$ at $9.5\text{ MHz}$ does not allow faster-than-light
communication, and what happens if you try to transmit at $f = 7.0\text{ MHz} < \omega_p/(2\pi)$.

## Problem 4 — reading $v_g$ and its uncertainty from noisy centroid data

<!-- objectives: OBJ-12-4 -->

An experimenter launches a narrowband packet in an unknown dispersive tank and extracts the
envelope centroid $x_c(t_j)$ at five equally spaced times, each with measurement uncertainty
$\sigma_x = 0.08\text{ m}$:

| $t_j\text{ (s)}$ | $0.0$ | $2.0$ | $4.0$ | $6.0$ | $8.0$ |
|---|---|---|---|---|---|
| $x_c(t_j)\text{ (m)}$ | $1.04$ | $3.21$ | $5.48$ | $7.60$ | $9.85$ |

(a) Perform an ordinary least-squares linear fit $x_c(t) = x_0 + v_g t$ by hand (or check by hand
and verify with Python), reporting $v_g \pm \sigma_{v_g}$ using the known $\sigma_x = 0.08\text{ m}$
via $\sigma_{v_g} = \sigma_x / \sqrt{\sum_j (t_j - \bar{t})^2}$.

(b) Independently, a crest tracker on the same film measures $v_p = 2.21 \pm 0.02\text{ m/s}$.
Compute the ratio $v_g / v_p$ with its propagated uncertainty. Is the data consistent with
deep-water gravity waves ($v_g / v_p = 1/2$)?

(c) Explain why computing the centroid over a wide empty tank *without* windowing around the pulse
introduces a systematic bias when additive noise is present, even though the noise has zero mean.

## Problem 5 — crest tracking, lattice stalling, and the return of standing waves

<!-- objectives: OBJ-12-1, OBJ-12-3, OBJ-12-4 -->

*Computational.* Use `wavelab.waves` (`gaussian_packet`, `omega_lattice`, `propagate_dispersive`,
`envelope`, `envelope_centroid`, `track_envelope`, `track_crest`, `phase_velocity`,
`group_velocity`).

(a) Build a narrowband Gaussian packet ($k_0$, $\sigma_0 = 6.0\text{ m}$, $N = 2048$ on
$[-120, 120)\text{ m}$) and propagate it under `waves.omega_lattice` with
$\omega_{\max} = 10.0\text{ rad/s}$ and $a = 0.5\text{ m}$ at six carrier wavenumbers spanning the
first Brillouin zone: $k_0 a / \pi = 0.10, 0.30, 0.50, 0.70, 0.90, 0.99$.

(b) For each $k_0$, fit $v_g$ from `track_envelope` and $v_p$ from `track_crest`, and plot both
measured speeds as markers on top of the continuous `group_velocity` and `phase_velocity` curves
against $k_0 a / \pi$.

(c) Examine the run at $k_0 = \pi/a$ (the exact band edge). What happens to the envelope centroid?
Compare the continuous field $\Real[\psi(x, t)]$ (where carrier crests still glide rightward at
$v_p = \omega_{\max} a/\pi$ through the stationary envelope) against sampling the same wave at the
discrete lattice sites $x_j = j a$ (where $\cos(j\pi - \omega_{\max} t) = (-1)^j\cos(\omega_{\max} t)$),
and connect your observation to [module 11](11-standing-waves.md) (standing waves) and
[module 07](../normal-modes/07-normal-modes.md) (the chain's top normal mode where adjacent masses
move in exact antiphase).

(d) Repeat the $k_0 a/\pi = 0.50$ run with additive Gaussian waveform noise ($\sigma_n = 0.04$)
across 32 seeds using `wavelab.validation.seed_study`, and verify that the windowed centroid fit
recovers `group_velocity` without bias while an unwindowed centroid drifts toward $x = 0$.

## Problem 6 — stationary phase: why $x/t = v_g(k^*)$ dominates at late times

<!-- objectives: OBJ-12-3 -->

*Challenge (analytical).* Drop a pebble at $x = 0$, $t = 0$: the initial impulse is *broadband*
($A(k) \approx A_0$ roughly constant over a wide range of $k$), so our narrowband Taylor argument
about a single $k_0$ does not apply. Yet far away at large $x$ and large $t$ (with the ratio $x/t$
held fixed), an observer at $(x, t)$ sees a clean local sinusoid whose wavelength changes slowly
from place to place.

(a) Write the field as $\psi(x, t) = \frac{1}{2\pi}\int A(k)\,e^{\ii t\,\Phi(k)}\,\mathrm{d}k$,
where $\Phi(k) \equiv k(x/t) - \omega(k)$. Explain why, when $t$ is large, rapid oscillations of
$e^{\ii t \Phi(k)}$ cancel the integral everywhere except near **stationary points** $k^*$ where
$\Phi'(k^*) = 0$.

(b) Show that $\Phi'(k^*) = 0$ selects the wavenumber whose group velocity matches the observer's
ray speed:

$$
v_g(k^*) = \frac{x}{t}.
$$

(c) Expand $\Phi(k) \approx \Phi(k^*) + \tfrac12\Phi''(k^*)(k - k^*)^2$ around $k^*$ and evaluate
the resulting Gaussian Fresnel integral
$\int_{-\infty}^{\infty} e^{\ii \alpha u^2}\,\mathrm{d}u = \sqrt{\pi/|\alpha|}\,e^{\ii(\pi/4)\operatorname{sgn}\alpha}$
to show that the late-time amplitude decays as $t^{-1/2}$:

$$
\psi(x, t) \sim \frac{A(k^*)}{\sqrt{2\pi\,t\,|\omega''(k^*)|}}\,
\exp\!\left[\ii\left(k^* x - \omega(k^*) t - \frac{\pi}{4}\operatorname{sgn}\omega''(k^*)\right)\right].
$$

(d) Apply part (b) to deep-water waves ($\omega = \sqrt{g k}$): show that the local wavelength at
distance $x$ and time $t$ after a splash is $\lambda(x, t) = \frac{8\pi x^2}{g t^2}$ — longer waves
lead the ring and shorter ripples trail behind.

## Problem 7 — slow-motion pond ripples with a phone camera

<!-- objectives: OBJ-12-1, OBJ-12-4 -->

*Real-experiment counterpart.* Drop a small stone into a calm pond, pool, or wide baking tray of
deep water (depth at least half the wavelength you observe, so the deep-water formula
$\omega = \sqrt{g k}$ applies) and record a slow-motion video (120 or 240 fps) from above with a
ruler or known-length stick floating at the side for scale.

(a) Step through the video frame by frame once a clear ring of 3–5 ripples has formed. Record the
radial position $r_{\text{crest}}(t)$ of one individual crest from the moment it appears near the
inner edge of the ring until it vanishes at the outer edge, together with the radial position
$r_{\text{ring}}(t)$ of the ring's centre of brightest/tallest wave amplitude.

(b) Fit straight lines to $r_{\text{crest}}(t)$ and $r_{\text{ring}}(t)$ to obtain $v_p \pm \sigma_{v_p}$
and $v_g \pm \sigma_{v_g}$, and report the measured ratio $v_g / v_p$ with its uncertainty.

(c) Measure the wavelength $\lambda$ between two adjacent crests near the middle of the ring and
compare your measured $v_p$ against the deep-water prediction $\sqrt{g\lambda/(2\pi)}$.

(d) Name two physical effects present in your real pond ring that our 1-D narrowband model
ignores (for example, broad bandwidth from the sharp splash, capillary surface tension at short
wavelengths $\lambda \lesssim 2\text{ cm}$, finite water depth, or $1/\sqrt{r}$ cylindrical
amplitude decay) and state in which direction each one shifts your measurement.
