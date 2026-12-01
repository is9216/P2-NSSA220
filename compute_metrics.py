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
#   9.

    return final

#Test
packets = parse("Node1_filtered.txt")
end = compute(packets)
print(end)