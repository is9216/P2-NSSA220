
#!/bin/python

from filter_packets import filter
from packet_parser import parse
from compute_metrics import compute
import re

metrics = [
    "Requests Sent",
    "Requests Received",
    "Replies Sent",
    "Replies Received",
    "Request Bytes Sent",
    "Request Bytes Received",
    "Request Data Sent",
    "Request Data Received",
    "Average RTT (ms)",
    "Request Throughput (kB/sec)",
    "Request Goodput (kB/sec)",
    "Average Reply Delay (us)",
    "Average Request Hop Count"
]


def main():

    # Phase 1: Filter packets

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

        data_filtered = filter(packets)

        output_filename = f"Node{node}_filtered.txt"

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

    # Phase 3: Compute metrics and save results

    with open("project_2_results.csv", "w") as file:

        file.write("Node,Category,Metric,Value\n")

        for node in range(1, 5):

            print(f"\nComputing metrics for Node {node}")

            results = compute(parsed_data[node])

            for i in range(len(results)):

                if i < 8:
                    category = "Size"
                elif i < 12:
                    category = "Time"
                else:
                    category = "Distance"

                file.write(
                    f"{node},{category},{metrics[i]},{results[i]}\n"
                )

            print(f"Node {node} Results: {results}")

    print("\nResults saved to project_2_results.csv")


if __name__ == "__main__":
    main()
