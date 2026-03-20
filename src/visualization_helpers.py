import os
import matplotlib.pyplot as plt

def save_figure(name):
    output_path = "../outputs/figures"

    if not os.path.exists(output_path):
        os.makedirs(output_path)

    plt.savefig(f"{output_path}/{name}.png", dpi=300, bbox_inches="tight")
    print(f"Figure saved as {name}.png")