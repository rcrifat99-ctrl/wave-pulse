
import socket

# TCP Server Configuration
HOST = "127.0.0.1"
PORT = 9001

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

server.bind((HOST, PORT))
server.listen(5)

print("=" * 45)
print("          Wave Pulse - TCP Server")
print("=" * 45)

print(f"Server running on {HOST}:{PORT}")
print("Protocol: TCP")
print("Status: Listening continuously...")
print("Waiting for clients...\n")

try:
    while True:
        connection, address = server.accept()

        print(f"Client connected: {address}")

        with connection:
            message = connection.recv(1024).decode("utf-8")

            print(f"Received message: {message}")

            response = "Message received successfully!"
            connection.sendall(response.encode("utf-8"))

            print("Response sent successfully!\n")

except KeyboardInterrupt:
    print("\nTCP Server stopped.")

finally:
    server.close()
