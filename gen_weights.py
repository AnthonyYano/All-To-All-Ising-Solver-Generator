"""
Generate coupling weights.

This module provides functions to convert a 3-SAT problem
into a solver encoding and identify the necessary weight
resolution of the solver.
"""

import numpy as np
import sys
from math import floor, ceil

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
        num_variables = int(header[2])

        # j is the node representing the clause, j starts equal to
        # num_variables because j < num_variables are nodes representing
        # variables and the field node
        j = num_variables
        var_data = np.zeros((3,3), dtype=int)
        weights = np.zeros((nodes, nodes), dtype=int)

        for line in prblm:
            j += 1

            try:
                varlist = list(map(int, line.split()))
            except:
                break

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
    """Print max and min weights necessary to solve the problem,
    weights must not yet be distributed"""
    max_i, max_j = np.unravel_index(weights.argmax(), weights.shape)
    print(f"Max weight ({max_i}, {max_j}): {weights[max_i, max_j]}")
    min_i, min_j = np.unravel_index(weights.argmin(), weights.shape)
    print(f"Min weight ({min_i}, {min_j}): {weights[min_i, min_j]}")

def distribute_weights(weights, num_tgs):
    """Distribute weight across the diagonal of the weights array for
    grid shaped, mirrored solvers, ie: any pair of oscillators has two
    couplings. Each pos/neg unit of weight requires a pos/neg transmission 
    gate, so abs(weight) <= number of pos/neg transmission gates.
    
    Parameters
    ----------
    weights : numpy.ndarray
        Triangular array storing coupling weights.
    num_tgs : int
        The number of positive/negative transmissions gates, if
        num_tgs = 4, there are 4 positive and 4 negative transmission
        gates per coupling, thus the maximum abs(weight) for a single
        positive or negative coupling is 4.
    
    Returns
    -------
    numpy.ndarray
        Array with weights distributed within transmission gate limits.
    """

    wt_warning = True
    warning_msg = (
    f"\nWarning: Insufficient weight resolution: |weight| > {(2*num_tgs)}\n"
    "Weights have been truncated to allow solving, but solving\n"
    "accuracy may be reduced.\n"
    )
    
    for i in range(len(weights)):
        for j in range(i):
            if abs(weights[i, j]) > 2*num_tgs:
                # Insufficient weight resolution handling
                if weights[i, j] > 0:
                    weights[i, j] = weights[j, i] = num_tgs
                else:
                    weights[i, j] = weights[j, i] = -num_tgs
                
                if wt_warning:
                    print(warning_msg)
                    wt_warning = False

            else:
                weights[j, i] = int(floor(weights[i, j]/2))
                weights[i, j] = int(ceil(weights[i, j]/2))
            
    return weights


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: 'python gen_weights.py <problem file>'")
        sys.exit()
              
    weights = gen_weights(sys.argv[1])
    print_max_min(weights)
    np.savetxt("weights.csv", weights, delimiter=",", fmt="%d")



