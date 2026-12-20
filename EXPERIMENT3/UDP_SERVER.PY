
import socket

# Create UDP socket
server_socket = socket.socket(
    socket.AF_INET,
    socket.SOCK_DGRAM
)

# Server IP and port
server_address = ('127.0.0.1', 12345)

# Bind socket
server_socket.bind(server_address)

print("UDP Server is waiting for messages...")

while True:
    try:
        response, client_address = server_socket.recvfrom(1024)

        print("Client:", client_address)
        print("Message:", response.decode())

        message = "Message received successfully"
        server_socket.sendto(
            message.encode(),
            client_address
        )

    except ConnectionResetError:
        print("Connection reset. Waiting for next message...")
        continue
