import socket, struct, cv2
from picamera2 import Picamera2
HOST = "0.0.0.0"   # listen on all interfaces
PORT = 9999
CAM_INDEX = 0     

def main():
   
    picam2 = Picamera2()
    config = picam2.create_preview_configuration(main={"format": "RGB888", "size": (1024, 768)})
    picam2.configure(config)
    picam2.start()
    
    # Server Socket setup
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    sock.bind((HOST, PORT))
    sock.listen(1)
    
    print(f"Waiting for client on {HOST}:{PORT} ...")
    conn, addr = sock.accept()
    print(f"Client connected from {addr}")

    try:
        while True:
            frame = picam2.capture_array()

            # Encode to JPEG to reduce bandwidth
            ok, buf = cv2.imencode(".jpg", frame, [int(cv2.IMWRITE_JPEG_QUALITY), 80])
            if not ok:
                continue
            data = buf.tobytes()

            # Send 4-byte length prefix (big-endian) then the JPEG bytes
            conn.sendall(struct.pack(">I", len(data)) + data)
    except KeyboardInterrupt:
        print("\nStopping.")
    finally:
        conn.close()
        sock.close()
        

if __name__ == "__main__":
    main()
