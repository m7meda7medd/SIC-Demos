# multicast_sender.py
import socket, struct, time

group = ("224.10.10.10", 10000)  # group & port from slides
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.settimeout(0.2)


message = b"hello, multicast"
sock.sendto(message, group)

# wait briefly for any unicast replies
end = time.time() + 1
while time.time() < end:
    try:
        data, addr = sock.recvfrom(1024)
        print("reply:", addr, data)
    except socket.timeout:
        pass
