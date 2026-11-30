
import socket

HOST = "127.0.0.1"
PORT = 9002

server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server.bind((HOST, PORT))

print("=" * 45)
print("          Wave Pulse - UDP Server")
print("=" * 45)

print(f"Server running on {HOST}:{PORT}")
print("Protocol: UDP")
print("Status: Listening continuously...")
print("Waiting for packets...\n")

try:
    while True:
        data, address = server.recvfrom(1024)

        message = data.decode("utf-8")
        print(f"Received: {message}")
        print(f"From: {address}")

        response = "UDP packet received successfully!"
        server.sendto(response.encode("utf-8"), address)

        print("Acknowledgment sent!\n")

except KeyboardInterrupt:
    print("\nUDP Server stopped.")

finally:
    server.close()
