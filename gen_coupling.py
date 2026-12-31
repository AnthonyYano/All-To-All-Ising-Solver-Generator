def gen_coupling(inverter, transmission_gt, num_tgs):
    with open("models/coupling.scs", "w") as f:
        f.write("// Coupling definition\n")
        f.write("subckt ata_coupling Vin Vout Hin Hout")
        for i in range(num_tgs):
            f.write(f" N{i+1} P{i+1}")
        f.write("\n")

        inputs = [0, 0]
        v_out = ""
        direction = ["H", "V"]
        tg_polarity = ["N", "P"]
        for i in range(num_tgs):
            # Inverters
            for j in range(2):
                f.write(f"  INV{i}_{direction[j]} (")
                # Inverter Input
                if i == 0:
                    inputs[j] = f"{direction[j]}in "
                    f.write(inputs[j])
                else:
                    inputs[j] = f"net{i-1}_{direction[j]} "
                    f.write(inputs[j])
                # Inverter Output
                if i == num_tgs - 1:
                    f.write(f"{direction[j]}out ")
                    if j:
                        v_out = f"{direction[j]}out "
                else:
                    f.write(f"net{i}_{direction[j]} ")
                    if j:
                        v_out = f"net{i}_{direction[j]} "
                f.write(f"VDD! VSS!) {inverter}\n")
            
            # Transmission Gates
            for j in range(2):
                f.write(f"  TG_{tg_polarity[j]}{i} (")
                if not(j):
                    # Positive Transmission Gates
                    f.write(f"{inputs[0]} {inputs[1]} N{i+1}) {transmission_gt}\n")
                else:
                    # Negative Transmission Gates
                    f.write(f"{inputs[0]} {v_out} P{i+1}) {transmission_gt}\n")
        f.write("ends ata_coupling\n")