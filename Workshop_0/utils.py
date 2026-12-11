"""Small utilities for Workshop 0."""

def photon_energy_joule(wavelength_m: float) -> float:
    """Return photon energy in joules for wavelength in metres.

    Uses E = h c / lambda. The wavelength must be positive.
    """
    if wavelength_m <= 0:
        raise ValueError("wavelength_m must be positive")
    planck_constant = 6.62607015e-34  # J s
    speed_of_light = 299792458         # m s^-1
    return planck_constant * speed_of_light / wavelength_m
