
#!/bin/python

def compute(data):
    final = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]

    requests_sent = []
    requests_recieved = []
    replies_sent = []
    replies_recieved = []

    for packet in data:
        if packet["type"] == "request" and packet["src"] == "192.168.100.1":
            requests_sent.append(packet)

        if packet["type"] == "request" and packet["dst"] == "192.168.100.1":
            requests_recieved.append(packet)

        if packet["type"] == "reply" and packet["src"] == "192.168.100.1":
            replies_sent.append(packet)

        if packet["type"] == "reply" and packet["dst"] == "192.168.100.1":
            replies_recieved.append(packet)

    # 1-4. Packet counts
    final[0] = len(requests_sent)
    final[1] = len(requests_recieved)
    final[2] = len(replies_sent)
    final[3] = len(replies_recieved)

    # 5. Request bytes sent
    final[4] = sum(packet["length"] for packet in requests_sent)

    # 6. Request bytes received
    final[5] = sum(packet["length"] for packet in requests_recieved)

    # 7. Request data sent
    final[6] = sum(packet["payload_bytes"] for packet in requests_sent)

    # 8. Request data received
    final[7] = sum(packet["payload_bytes"] for packet in requests_recieved)

    # 9. Average Ping Round Trip Time
    numbers = []

    for request in requests_sent:
        for reply in replies_recieved:
            if (request["seq"] == reply["seq"]
                and request["dst"] == reply["src"]
                and request["id"] == reply["id"]):

                delay = reply["time"] - request["time"]

                if delay >= 0:
                    numbers.append(delay)

                break

    ping_RTTs = sum(numbers)

    if len(numbers) > 0 and ping_RTTs > 0:
        average = ping_RTTs / len(numbers)
        final[8] = round(average * 1000, 2)

        # 10. Echo Request Throughput
        ERT = final[4] / ping_RTTs
        final[9] = round(ERT / 1000, 1)

        # 11. Echo Request Goodput
        ERG = final[6] / ping_RTTs
        final[10] = round(ERG / 1000, 1)

    # 12. Average Reply Delay
    numbers = []

    for request in requests_recieved:
        for reply in replies_sent:
            if (request["seq"] == reply["seq"]
                and request["src"] == reply["dst"]
                and request["id"] == reply["id"]):

                delay = reply["time"] - request["time"]

                if delay >= 0:
                    numbers.append(delay)

                break

    if len(numbers) > 0:
        ping_RD = sum(numbers)
        average = ping_RD / len(numbers)
        final[11] = round(average * 1000000, 2)

    # 13. Average number of hops per Echo Request
    numbers = []

    for request in requests_sent:
        for reply in replies_recieved:
            if (request["seq"] == reply["seq"]
                and request["dst"] == reply["src"]
                and request["id"] == reply["id"]):

                ttl = reply["ttl"]

                if ttl is not None:
                    if ttl > 128:
                        initial_ttl = 255
                    elif ttl > 64:
                        initial_ttl = 128
                    else:
                        initial_ttl = 64

                    hops = initial_ttl - ttl + 1
                    numbers.append(hops)

                break

    if len(numbers) > 0:
        final[12] = round(sum(numbers) / len(numbers), 2)

    return final
