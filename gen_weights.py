"""
Generate coupling weights.

This module provides functions to convert a 3-SAT problem
into a solver encoding and identify the necessary weight
resolution of the solver.
"""

import numpy as np
import sys


def gen_weights(problem):
    """
    Generate an array of oscillator interaction weights according to a
    given DIMACS 3-SAT problem file.

    Parameters
    ----------
    problem : str
        The problem's filepath.

    Returns
    -------
    np.ndarray
        A 2D array with entries indicating the interaction strength
        (weight) between two oscillators (nodes/spins).

        The row and column indeces are the nodes that are interacting,
        with node 0 representing the field node (+1 spin).

    Notes
    -----
    The array is generated using the formulation described in [1]_.

    References
    ----------
    .. [1] N. Chancellor et al., "A Direct Mapping of Max k-SAT and
        High Order Parity Checks to a Chimera Graph," Scientific Reports,
        2024.
        https://doi.org/10.1038/srep37107
    """

    with open(problem, "r") as prblm:
        header = prblm.readline()
        while (not(header.startswith("p"))):
            header = prblm.readline()
        header = header.split()

        # One node per clause, per variable, and one for field
        nodes = int(header[2]) + int(header[3]) + 1
        variables = int(header[2])

        # J is the node the clause represents, clauses are numbered
        # only after variables
        j = variables
        var_data = np.zeros((3,3), dtype=int)
        weights = np.zeros((nodes, nodes), dtype=int)

        for line in prblm:
            j += 1

            varlist = list(map(int, line.split()))
            for i in range(3):
                var_data[i, 0] = varlist[i]

            # Calculating c, d
            for i in range(3):
                if var_data[i,0] > 0:
                    var_data[i, 1] = 1
                    var_data[i, 2] = 0
                else:
                    var_data[i, 1] = -1
                    var_data[i, 2] = 1
                    var_data[i, 0] = abs(var_data[i, 0])
                
            # Calculating h_a
            weights[j, 0] += (2 - (var_data[:, 2].sum()))

            # Calculating J_(a,i)
            for i in range(3):
                weights[j, var_data[i, 0]] += -var_data[i, 1]
            
            # Calculating h_i
            weights[var_data[0,0], 0] += var_data[0,1] * (var_data[1,2] + var_data[2,2] - 1)
            weights[var_data[1,0], 0] += var_data[1,1] * (var_data[2,2] + var_data[0,2] - 1)
            weights[var_data[2,0], 0] += var_data[2,1] * (var_data[0,2] + var_data[1,2] - 1)
            
            # Calculating J_(i,j)
            var_data = var_data[var_data[:, 0].argsort()]
            weights[var_data[1,0], var_data[0,0]] += var_data[1,1] * var_data[0,1]
            weights[var_data[2,0], var_data[0,0]] += var_data[2,1] * var_data[0,1]
            weights[var_data[2,0], var_data[1,0]] += var_data[2,1] * var_data[1,1]

    weights *= -1

    return weights


def print_max_min(weights):
    """Print max and min weights necessary to solve the problem"""
    max_i, max_j = np.unravel_index(weights.argmax(), weights.shape)
    print(f"Max weight ({max_i}, {max_j}): {weights[max_i, max_j]}")
    min_i, min_j = np.unravel_index(weights.argmin(), weights.shape)
    print(f"Min weight ({min_i}, {min_j}): {weights[min_i, min_j]}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: 'python gen_weights.py <problem file>'")
        sys.exit()
              
    weights = gen_weights(sys.argv[1])
    np.savetxt("weights.csv", weights, delimiter=",", fmt="%d")

    print_max_min(weights)


