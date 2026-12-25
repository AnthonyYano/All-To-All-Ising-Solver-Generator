"""
Generate wires between couplings

This module contains functions to determine the
connections at each of the 4 terminals on a coupling.
The functions detect whether the coupling is adjacent
to a shorted point of a node and detects adjacent
edges so the wire can connect to the coupling on the
opposite edge.
"""

# Vertical input
def v_in(i, j, nodes):
    if j == 0:
        # Bottom edge
        if i == nodes-1:
            return f"node_{nodes-1}"
        else:
            return f"net_J{i}_0_J{i}_{nodes-1}"

    elif i == j-1:
        # Above node
        return f"node_{i}"

    else:
        # Above coupling
        return f"net_J{i}_{j}_J{i}_{j-1}"

# Vertical output
def v_out(i, j, nodes):
    if j == nodes-1:
        # Top edge
        if i == 0:
            return f"nand_v0"
        else:
            return f"net_J{i}_0_J{i}_{nodes-1}"

    elif i == j+1:
        # Below node
        return f"nand_v{i}"

    else:
        # Below coupling
        return f"net_J{i}_{j+1}_J{i}_{j}"


# Horizontal input
def h_in(i, j, nodes):
    if i == nodes-1:
        # Left edge
        if j == 0:
            return f"node_0"
        else:
            return f"net_J{nodes-1}_{j}_J0_{j}"

    elif j == i+1:
        # Right of node
        return f"node_{j}"

    else:
        # Right of coupling
        return f"net_J{i}_{j}_J{i+1}_{j}"

# Horizontal output
def h_out(i, j, nodes):
    if i == 0:
        # Right edge
        if j == nodes-1:
            return f"nand_h{nodes-1}"
        else:
            return f"net_J{nodes-1}_{j}_J0_{j}"

    elif j == i-1:
        # Left of node
        return f"nand_h{j}"

    else:
        # Left of coupling
        return f"net_J{i-1}_{j}_J{i}_{j}"
    
def get_nets(i, j, nodes):
    return (
        v_in(i, j, nodes),
        v_out(i, j, nodes),
        h_in(i, j, nodes),
        h_out(i, j, nodes)
    )