import socket

HOST = "0.0.0.0"   # listen on all interfaces
PORT = 12345       # UDP port

def udp_echo_server():
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.bind((HOST, PORT))
    print(f"UDP Echo Server listening on {HOST}:{PORT}")

    while True:
        data, addr = sock.recvfrom(1024)   # receive data from client
        print(f"Received from {addr}: {data.decode()}")
        sock.sendto(data, addr)            # send back the same data

if __name__ == "__main__":
    udp_echo_server()
