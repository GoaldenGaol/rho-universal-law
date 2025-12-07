"""
core/rho.py

Core implementation of the ρ-Universal-Law invariant.

ρ = authority² · (1 − evidence_diversity)

- authority: concentration of influence / energy / amplitude
- evidence_diversity: coherence / redundancy / structural variety in [0, 1]
- ρ: dimensionless instability measure

A system is predicted to be in a collapse / instability / symmetry-breaking
regime when ρ ≥ CRITICAL_RHO.
"""

import math
from typing import Tuple


# Universal instability / collapse threshold.
# This value emerges from the Roemmele–Goalden duality and matches
# multiple empirical thresholds across domains.
CRITICAL_RHO: float = 0.74


def rho(authority: float, diversity: float) -> float:
    """
    Compute the ρ invariant.

    Parameters
    ----------
    authority : float
        Concentration of influence / energy / amplitude.
        Typical range: [0, +inf). Values > 1 indicate strong concentration.
    diversity : float
        Evidence / memory / structural diversity.
        Expected range: [0, 1], where:
            0.0 = no diversity (fully concentrated, single source)
            1.0 = maximal diversity (fully distributed).

    Returns
    -------
    float
        Dimensionless instability measure ρ = authority² · (1 − diversity).
    """
    return (authority ** 2) * (1.0 - diversity)


def collapse(authority: float,
             diversity: float,
             critical: float = CRITICAL_RHO) -> Tuple[float, bool]:
    """
    Compute ρ and check whether the system is in the unstable regime.

    Parameters
    ----------
    authority : float
        See `rho`.
    diversity : float
        See `rho`.
    critical : float, optional
        Collapse / instability threshold. Default is CRITICAL_RHO (0.74).

    Returns
    -------
    (rho_value, is_unstable) : (float, bool)
        rho_value : the computed ρ invariant.
        is_unstable : True if rho_value >= critical, else False.
    """
    r = rho(authority, diversity)
    return r, (r >= critical)


if __name__ == "__main__":
    # Simple self-test / CLI demo
    example_authority = 1.3
    example_diversity = 0.42

    r, unstable = collapse(example_authority, example_diversity)

    print("ρ-Universal-Law core engine demo")
    print("--------------------------------")
    print(f"authority           = {example_authority}")
    print(f"diversity           = {example_diversity}")
    print(f"CRITICAL_RHO        = {CRITICAL_RHO}")
    print(f"computed ρ          = {round(r, 6)}")
    print(f"collapse / unstable = {unstable}")
