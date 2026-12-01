#!bin/python

#For testing
from packet_parser import parse

def compute(data):
    final = [0,0,0,0,0,0,0,0,0,0,0,0,0]

    requests_sent = []
    requests_recieved = []
    replies_sent = []
    replies_recieved = []

    for packet in data:
        if(packet["type"] == "request" and packet["src"] == "192.168.100.1"):
            requests_sent.append(packet)
        if(packet["type"] == "request" and packet["dst"] == "192.168.100.1"):
            requests_recieved.append(packet)
        if(packet["type"] == "reply" and packet["src"] == "192.168.100.1"):
            replies_sent.append(packet)
        if(packet["type"] == "reply" and packet["dst"] == "192.168.100.1"):
            replies_recieved.append(packet)
#   1. Number of Echo Requests sent
    final[0] = len(requests_sent)
#   2. Number of Echo Requests recieved
    final[1] = len(requests_recieved)
#   3. Number of Echo Replies sent
    final[2] = len(replies_sent)
#   4. Number of Echo Replies recieved
    final[3] = len(replies_recieved)
#   5. Total Echo Request bytes sent
    count = 0
    for packet in requests_sent:
        count += packet["length"]
    final[4] = count
#   6. Total Echo Request bytes recieved
    count = 0
    for packet in requests_recieved:
        count += packet["length"]
    final[5] = count
#   7. Total Echo Request data sent
    count = 0
    for packet in requests_sent:
        count += packet["payload_bytes"]
    final[6] = count
#   8. Total Echo Request data recieved
    count = 0
    for packet in requests_recieved:
        count += packet["payload_bytes"]
    final[7] = count
#   9. Average Ping Round Trip Time
    numbers = []

for request in requests_sent:
    for reply in replies_recieved:
        if (request["seq"] == reply["seq"]
            and request["dst"] == reply["src"]
            and request["id"] == reply["id"]):

            numbers.append(reply["time"] - request["time"])
            break

ping_RTTs = sum(numbers)

if len(numbers) > 0:
    average = ping_RTTs / len(numbers)
    final[8] = round(average * 1000, 2)
#   10. Echo Request Throughput
   if ping_RTTs > 0:
    ERT = final[4] / ping_RTTs
    final[9] = round(ERT / 1000, 1)
#   11. Echo Request Goodput
    if ping_RTTs > 0:
    ERG = final[6] / ping_RTTs
    final[10] = round(ERG / 1000, 1)
#   12. Average Reply Delay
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
#   13. Average number of hops per Echo Request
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


#Test
packets = parse("Node1_filtered.txt")
end = compute(packets)
print(end)
