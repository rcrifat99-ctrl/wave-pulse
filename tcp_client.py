
import socket

# TCP Server Configuration
HOST = "127.0.0.1"
PORT = 9001

# Create TCP Client Socket
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

print("=" * 45)
print("       Wave Pulse - TCP Client")
print("=" * 45)

try:
    # Connect to TCP Server
    print("Connecting to server...")

    client.connect((HOST, PORT))

    print("Connected successfully!")

    # Send message to server
    message = "Hello NetGuardian AI! This is my first TCP message."

    print(f"\nSending: {message}")

    client.sendall(message.encode("utf-8"))

    # Receive server response
    response = client.recv(1024).decode("utf-8")

    print(f"\nServer Response: {response}")

except ConnectionRefusedError:
    print("Error: TCP Server is not running!")

except Exception as error:
    print(f"Error: {error}")

finally:
    client.close()
    print("\nTCP Client connection closed.")
