import socket

SERVER_IP = "10.42.0.78"   # change to server IP if remote
PORT = 12345

def udp_echo_client():
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    while True:
        msg = input("Enter message (q to quit): ")
        if msg.lower() == "q":
            break
        sock.sendto(msg.encode(), (SERVER_IP, PORT))
        data, _ = sock.recvfrom(1024)
        print(f"Echo from server: {data.decode()}")

if __name__ == "__main__":
    udp_echo_client()
