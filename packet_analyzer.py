
#!/bin/python

from filter_packets import filter
from packet_parser import parse
from compute_metrics import compute
import re


def main():

    for node in range(1, 5):

        filename = f"Node{node}.txt"

        print(f"\nProcessing {filename}")

        with open(filename, "r") as file:
            content = file.read()
            
        packets = re.split(
            r"(?=^\s*No\.\s+Time)",
            content,
            flags=re.MULTILINE
        )

        packets = [packet for packet in packets if packet.strip()]

        # Phase 1: Filter packets
        data_filtered = filter(packets)

        output_filename = f"Node{node}_filtered.txt"

        # Save filtered packets
        with open(output_filename, "w") as file:
            file.write("\n".join(data_filtered))

        print(f"Packets before filtering: {len(packets)}")
        print(f"Packets after filtering: {len(data_filtered)}")
        print(f"Saved to {output_filename}")

    # Phase 2: Parse all filtered files
    parsed_data = {}

    for node in range(1, 5):

        output_filename = f"Node{node}_filtered.txt"

        parsed_data[node] = parse(output_filename)

        print(
            f"Node {node}: Parsed "
            f"{len(parsed_data[node])} packets"
        )

    # Phase 3: Compute metrics for all nodes
    for node in range(1, 5):

        print(f"\nComputing metrics for Node {node}")

        compute(parsed_data[node])


if __name__ == "__main__":
    main()
