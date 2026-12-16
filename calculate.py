"""Reproduce All Time and Space as Well using SI units unless labeled otherwise."""
import argparse
import json
import math
from pathlib import Path

C = 299_792_458
G = 6.67430e-11
YEAR = 365.25 * 86400
MPC = 1e6 * 648000 / math.pi * 149_597_870_700
H0 = 67.36 * 1000 / MPC
MATTER = 0.3153
BARYONS = 0.02237 / 0.6736**2
AGE = 4.54e9
POPULATION = 10_000_000_000
LAND_POPULATION = 8_000_000_000


def horizon(steps):
    # Future conformal distance with x = 1/a, normalized to a(today) = 1.
    integral = math.fsum(
        (MATTER * ((i + 0.5) / steps)**3 + (1 - MATTER))**-0.5
        for i in range(steps)
    ) / steps
    return C / H0 * integral


def calculate():
    radius = horizon(100_000)
    if not math.isclose(radius, horizon(10_000), rel_tol=1e-9):
        raise ArithmeticError("Horizon integration failed convergence check")
    density = 3 * H0**2 / (8 * math.pi * G)
    total = 4 * math.pi / 3 * radius**3 * density * C**2
    ordinary = total * BARYONS

    # Mean of 1/(1 + 0.4*(1-u)) for fractional solar age u from 0 to 1.
    sunlight = 1361 * math.pi * 6_371_000**2 * AGE * YEAR * math.log1p(0.4) / 0.4
    mass = (5.9724 + 0.07346) * 1e24
    history = mass * C**2 + sunlight
    sun = 1.32712440041279419e20 / G * C**2

    def share(radius_fraction):
        energy = ordinary * radius_fraction**3
        return {
            "radius_billion_light_years": radius * radius_fraction / (C * YEAR * 1e9),
            "ordinary_J": energy,
            "J_per_person": energy / POPULATION,
            "Earth_histories_per_person": energy / POPULATION / history,
            "Suns_per_person": energy / POPULATION / sun,
        }

    def round_trip(outbound, inbound):
        # Each leg uses r / beta of the remaining comoving light travel distance.
        fraction = 1 / (1 / outbound + 1 / inbound)
        return {
            "outbound_fraction_c": outbound,
            "inbound_fraction_c": inbound,
            "radius_fraction": fraction,
            "volume_fraction": fraction**3,
            **share(fraction),
        }

    recorded = 100 * 5000 / AGE
    return {
        "total_J": total,
        "ordinary_percent": 100 * BARYONS,
        "dark_matter_percent": 100 * (MATTER - BARYONS),
        "dark_energy_percent": 100 * (1 - MATTER),
        "Earth_Moon_kg": mass,
        "sunlight_J": sunlight,
        "Earth_history_J": history,
        "Earth_history_divided_by_sunlight": history / sunlight,
        "Sun_J": sun,
        "people_cosmic": POPULATION,
        "one_way_limit": share(1),
        "round_trip_limit": round_trip(1, 1),
        "round_trip_0.9c_out_0.1c_back": round_trip(0.9, 0.1),
        "round_trip_0.9c_out_0.01c_back": round_trip(0.9, 0.01),
        "recorded_history_percent": recorded,
        "before_recorded_history_percent": 100 - recorded,
        "people_land": LAND_POPULATION,
        "acres_per_person": 149e6 * 1e6 / LAND_POPULATION / (43560 * 0.3048**2),
    }


def verify(actual, expected, path="results"):
    if isinstance(expected, dict):
        if actual.keys() != expected.keys():
            raise ValueError(f"Changed fields at {path}")
        for key in expected:
            verify(actual[key], expected[key], f"{path}.{key}")
    elif not math.isclose(actual, expected, rel_tol=1e-10):
        raise ValueError(f"{path} expected {expected}, got {actual}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Compare with results.json")
    args = parser.parse_args()
    result = calculate()
    if args.check:
        verify(result, json.loads(Path(__file__).with_name("results.json").read_text()))
        print("All results match.")
    else:
        print(json.dumps(result, indent=2, allow_nan=False))
