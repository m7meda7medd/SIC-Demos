import socket, struct, cv2, numpy as np

PI_IP = "10.42.0.78"  # <-- replace with your Pi's IP (ifconfig/ip addr)
PORT = 9999

def recvall(sock, n):
    data = bytearray()
    while len(data) < n:
        packet = sock.recv(n - len(data))
        if not packet:
            return None
        data.extend(packet)
    return data

def main():
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.connect((PI_IP, PORT))
    print(f"Connected to {PI_IP}:{PORT}")

    try:
        while True:
            # 1) read 4-byte length
            raw_len = recvall(sock, 4)
            if not raw_len:
                break
            (length,) = struct.unpack(">I", raw_len)

            # 2) read image bytes
            jpg = recvall(sock, length)
            if jpg is None:
                break

            #3) decode & show
            img = cv2.imdecode(np.frombuffer(jpg, dtype=np.uint8), cv2.IMREAD_COLOR)
            if img is not None:
                cv2.imshow("Camera Stream", img)
                if cv2.waitKey(1) == 27:  # ESC to quit
                    break
            else:
                print("Decode failed")
    finally:
        sock.close()
        cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
