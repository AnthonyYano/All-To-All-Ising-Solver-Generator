import sys
from gen_weights import gen_weights, print_max_min, distribute_weights
from coupling_terminals import get_nets

if len(sys.argv) < 2:
    print("Usage: Python gen_netlist.py <problem file>")
    sys.exit()

filename = "ata_netlist_" + sys.argv[1].split("/")[-1].split(".")[0] + ".scs"
with open(filename, "w") as f: