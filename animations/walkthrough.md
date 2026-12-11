# What the animations show (committee talk, 11 December 2026)

A step-by-step guide to the three animations in `talk.html`, so they can be followed and explained.
All three are drawings based on textbook formulas, not model output. Exaggerated sizes are marked.

## Slide 4, surface stress (`surface_stress.html`, runs on its own, ~21 s loop)

Picture: a flow diagram of momentum drawn over a wave cross-section. The width of each blue band is
a momentum flux. The wide band on the left is the wind stress (tau air). One branch goes "into the
waves" (tau_in). It comes back to the ocean as "breaking waves give it back" (tau_ds) and joins the
band that reaches the water (tau ocean). Budget: tau_ocean = tau_air - tau_in + tau_ds.

1. **Steady sea** (~6.5 s): what goes into the waves comes back, tau_ocean = tau_air.
2. **Wind rising, waves grow** (~7.5 s): the wind band widens and much more goes into the waves.
   Breaking stays about as strong (whitecaps are frequent). The waves store momentum, so
   tau_ocean < tau_air. Inset: young, short, steep sea, Charnock alpha ~ 0.03, larger roughness z0.
3. **Wind drops, waves decay** (~7.5 s): little goes into the waves, but the waves still break
   (less than before). They release stored momentum, so tau_ocean > tau_air. Inset: mature sea,
   alpha ~ 0.011, smaller z0.

Inset ("drag depends on the sea"): the same wind at the top, a logarithmic profile
u(z) = u*/kappa ln(z/z0) with z0 = alpha u*^2/g. A rougher sea slows the wind near the surface more,
which means more drag.
Exaggerated: band widths (in nature tau_ocean/tau_air ~ 0.9-1.1) and z0.
Click or P: pause. R: restart.

## Slide 5, Stokes drift (`stokes_drift.html`, starts with the slide, ~22 s loop)

Picture: a cross-section of a deep-water wave. A vertical column of orange water particles stands
under a crest, and the wave starts running as soon as the slide is shown.

- 0-18 s (5 wave periods): each particle moves in a near-circular orbit that does not quite close
  (faint orange trace). The column bends forward: the surface moves most, and the drift decays as
  u_s = a^2 omega k e^{2kz}. It is about 4 % of the surface value at a quarter wavelength down.
  The formula appears after ~2 periods.
- 18-21 s: the bent column holds for 2 s and fades. It restarts straight at the next crest.

Exaggerated: steepness ak = 0.2 (wind seas ~ 0.05-0.1), so the drift shows within a few waves.
This is the deep-water profile shape NEMO 4.2.3 uses (`nemo_4.2.3/src/OCE/SBC/sbcwave.F90:137-185`).
A coastal panel was removed on 2026-12-11, because the model has no finite-depth form.
If asked about the coast: the drift reaches the seabed there, and at a closed coast a return
current (undertow) flows below.
Not shown: the Eulerian current that the Stokes-Coriolis force drives on a rotating Earth.
Click or P: pause. R: restart. L: labels on/off.

## Slide 6, Langmuir turbulence (`langmuir.html`, runs on its own, 36 s loop)

Picture: a section across the wind. Wind and waves go into the page, so the surface is a flat line.
Pale blue: the mixed layer, with its base as a dashed line. Darker blue below: stratified water.
Inset: side view with the wind, the waves and the Stokes drift profile that drive the cells.

- 0-7 s: green tracer dots start to circulate. Five counter-rotating cells spin up, and their
  outlines and arrows show the sense of rotation.
- 4-13 s: floating foam is swept along the surface to where two cells meet and the water sinks.
  It gathers into two labelled foam lines (windrows).
- 9-29 s: the cells mix down to the base of the mixed layer, and the base moves down (entrainment).
  A blue arrow labelled "deepens" sits below the base while it moves.
- 31-36 s: the picture fades, the mixed layer resets, and the loop starts again. The upward move of
  the base during the reset is not restratification.

Mechanism (Craik-Leibovich): the Stokes drift tilts the wind-driven shear into rolls along the wind.
Drawn: a sine-shaped cell field, not a model solution. Real downwelling jets are narrower and
stronger. Foam-line spacing here is ~1.3-1.8 mixed-layer depths (observed ~2-3). The deepening is
exaggerated.
Click or P: pause. R: restart.
