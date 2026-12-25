"""
Generate wires between couplings

This module contains functions to determine the
connections at each of the 4 terminals on a coupling.
The functions detect whether the coupling is adjacent
to a shorted point of a node and detects adjacent
edges so the wire can connect to the coupling on the
opposite edge.
"""

def v_in(i, j, NODES):
    if j == 0:
        # Bottom edge
        if i == NODES-1:
            return f"node_{NODES-1}"
        else:
            return f"net_J{i}_0_J{i}_{NODES-1}"

    elif i == j-1:
        # Above node
        return f"node_{i}"

    else:
        # Above junct
        return f"net_J{i}_{j}_J{i}_{j-1}"

def v_out(i, j, NODES):
    if j == NODES-1:
        # Top edge
        if i == 0:
            return f"nand_v0"
        else:
            return f"net_J{i}_0_J{i}_{NODES-1}"

    elif i == j+1:
        # Below node
        return f"nand_v{i}"

    else:
        # Below junct
        return f"net_J{i}_{j+1}_J{i}_{j}"


# Horizontal input/output

def h_in(i, j, NODES):
    if i == NODES-1:
        # Left edge
        if j == 0:
            return f"node_0"
        else:
            return f"net_J{NODES-1}_{j}_J0_{j}"

    elif j == i+1:
        # Right of node
        return f"node_{j}"

    else:
        # Right of junct
        return f"net_J{i}_{j}_J{i+1}_{j}"

def h_out(i, j, NODES):
    if i == 0:
        # Right edge
        if j == NODES-1:
            return f"nand_h{NODES-1}"
        else:
            return f"net_J{NODES-1}_{j}_J0_{j}"

    elif j == i-1:
        # Left of node
        return f"nand_h{j}"

    else:
        # Left of junct
        return f"net_J{i-1}_{j}_J{i}_{j}"
    
def get_nets(i, j, NODES):
    return (
        v_in(i, j, NODES),
        v_out(i, j, NODES),
        h_in(i, j, NODES),
        h_out(i, j, NODES)
    )