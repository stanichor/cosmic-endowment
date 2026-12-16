# All Time and Space as Well

Calculations for [the essay](https://stanichor.net/cosmic-endowment/). How much ordinary matter lies within reach if we start expanding today? How much lies close enough for a round trip?

## Reproduce

Run in this directory with Python 3 (tested with CPython 3.10.11). Only the standard library is needed. No downloads or random draws are involved.

```sh
python3 calculate.py
python3 calculate.py --check
```

The first command prints the full calculation as JSON. The second recomputes it and compares every number with [results.json](results.json) to a relative tolerance of 1e-10 for floating-point differences. The script also checks that increasing the midpoint integration from 10,000 to 100,000 subdivisions changes the horizon by less than one part in a billion. The physical inputs have substantially lower precision.

| Limiting case | Present radius (billion light-years) | Ordinary mass-energy (J) | Earth-histories per person | Solar masses per person |
| --- | ---: | ---: | ---: | ---: |
| One way | 16.69 | 6.23 × 10⁶⁸ | 1.146 × 10¹⁷ | 3.485 × 10¹¹ |
| Round trip, light-speed limit | 8.35 | 7.79 × 10⁶⁷ | 1.433 × 10¹⁶ | 4.357 × 10¹⁰ |
| 0.9c out, 0.1c back | 1.502 | 4.54 × 10⁶⁵ | 8.356 × 10¹³ | 254,082,815 |
| 0.9c out, 0.01c back | 0.165 | 6.03 × 10⁶² | 1.109 × 10¹¹ | 337,172 |

## What counts as reachable?

Following [Ord, The Edges of Our Universe](https://arxiv.org/abs/2104.01191), measure distances in comoving coordinates with the present scale factor set to one. Assume flat ΛCDM, neglect radiation for the future expansion, and take the [Planck 2018 VI](https://arxiv.org/abs/1807.06209) Plik TT,TE,EE+lowE+lensing central estimates H₀ = 67.36 km/s/Mpc, Ωₘ = 0.3153 and Ωᵦh² = 0.02237. Use ΩΛ = 1 − Ωₘ and count all nonbaryonic matter in Ωₘ as dark matter.

Substituting x = 1/a into the future light travel integral gives

    R = c ∫ dt/a(t) = (c/H₀) ∫₀¹ dx / √(Ωₘ x³ + ΩΛ).

## Bringing matter home

A traveler maintaining local speed βc relative to the Hubble flow covers β times the comoving distance of light over the same interval. Reaching comoving radius r uses r/β_out of the remaining light travel distance R. Returning to the starting point uses another r/β_back. With immediate turnaround, the limiting radius fraction is

    f = r/R = 1 / (1/β_out + 1/β_back).

For equal speeds this reduces to β/2. The light-speed limit is 1/2, so the volume fraction is 1/8. A finite trip must end inside the limiting radius.

[Armstrong and Sandberg (2013)](https://pdf.stafforini.com/armstrong-2013-eternity-six-hours.pdf) study probe launch speeds of 0.5c, 0.8c and 0.99c. The essay chooses an illustrative 0.9c outbound. [Hooper (2018)](https://arxiv.org/abs/1806.05203) considers stellar transport speed caps including 0.1c and 0.01c. Here we use these as sustained return speeds, ignoring acceleration, collection time, propulsion losses and stellar lifetimes. This is a geometric upper bound even at the slower speeds.

For 0.1c back, f = 0.09. For 0.01c back, f = 0.9/91. Multiply the unrounded one-way inventory per person by f³ in each case to obtain the last two rows. The script records the speeds, radius and volume fractions alongside the results.

Multiply today's volume by the critical density 3H₀²/(8πG) and c², then take the baryon fraction Ωᵦ = 0.02237/0.6736². Divide equally among 10 billion people. This measures a present rest-energy inventory under ideal conditions. Usable energy and the amount that could actually be transported home would be smaller.

## Units and comparisons

All numerical inputs are transcribed constants or explicit assumptions fixed for this calculation. The package contains no third-party datasets, figures or code.

- [JPL astronomical parameters](https://ssd.jpl.nasa.gov/astro_par.html) supply the solar gravitational parameter, G, c and the astronomical unit. Divide GM☉ by G for one solar mass. Use 365.25 days per Julian year and 648000/π astronomical units per parsec.
- [NASA Moon Fact Sheet](https://nssdc.gsfc.nasa.gov/planetary/factsheet/moonfact.html) gives Earth and Moon masses of 5.9724 × 10²⁴ kg and 0.07346 × 10²⁴ kg respectively, and Earth’s mean radius of 6371 km. Multiply their combined mass by c².
- Add incident sunlight over [4.54 billion years](https://hinode.msfc.nasa.gov/lc_timeline1.html). Use [1361 W/m²](https://arxiv.org/abs/1510.07674) times Earth's cross-sectional area. Approximate the Sun and Earth as coeval, holding the radius and orbit fixed. For fractional age u from zero to one, [Gough's approximation as reviewed by Feulner](https://doi.org/10.1029/2011RG000375) gives relative luminosity 1/(1 + 0.4(1 − u)). Its mean is ln(1.4)/0.4. Count all intercepted light before reflection.
- The essay takes 5,000 years as recorded history and uses a separate land comparison with 149 million km² divided among roughly 8 billion people. One acre equals 43,560 square feet with 0.3048 m per foot. Both population denominators are deliberate round numbers.
