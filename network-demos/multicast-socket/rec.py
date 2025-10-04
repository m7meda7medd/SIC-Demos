# multicast_receiver.py
import socket, struct

group_ip = "224.10.10.10"
port = 10000

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM, socket.IPPROTO_UDP)

sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

sock.bind(("", port))  # listen on all local interfaces

mreq = struct.pack(
    "4s4s",
    socket.inet_aton(group_ip),
    socket.inet_aton("0.0.0.0")  # INADDR_ANY
)
sock.setsockopt(socket.IPPROTO_IP, socket.IP_ADD_MEMBERSHIP, mreq)

print("listening on", group_ip, port)
while True:
    data, addr = sock.recvfrom(2048)
    print("from", addr, ":", data)
    
    #sock.sendto(b"I got: "+data, addr) ; 
    
