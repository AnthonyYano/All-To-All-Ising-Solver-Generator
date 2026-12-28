from gen_weights import gen_weights, print_max_min, distribute_weights
from coupling_terminals import get_nets
import datetime
import argparse

def parse_arguments():
    parser = argparse.ArgumentParser(
        description="Generate a Spectre netlist.",
        epilog=
        ("SHIL Options:\n"
         "  noshil      SHIL off.\n"
         "  shil1       SHIL on.\n"
         "  shil2       SHIL activates halfway through simulation.\n"
         "  shil3       SHIL turns on and off in 1 period intervals."
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument(
        "filename",
        help="Path to DIMACS problem file"
    )
    parser.add_argument(
        "shil_option",
        choices=["noshil", "shil1", "shil2", "shil3"],
        help = "Subharmonic Injection Locking (SHIL) mode"
    )
    return parser.parse_args()

args = parse_arguments()
with open(args[1], "w") as f:
    now = datetime.datetime.now()
    f.write(
        f"// Netlist Generated on: {now.strftime('%b  %d %H:%M:%S %Y')}\n"
        "// Generated for: spectre\n"
        "simulator lang=spectre\n"
        "global 0 VDD! VSS!\n\n"
    )

