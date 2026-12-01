# Generate a server to listen on a port and accept connections from clients
import socket

# Define the host and port to listen on for incoming connections
host = 'localhost'
port = 5000

# Create a main function to run the server
def main():

    server_socket = None
    client_socket = None
    # Use a try-except block to handle exceptions
    try:
    # Create a socket object
        server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server_socket.bind((host, port))

        # Listen for incoming connections
        server_socket.listen()
        print(f"Server listening on {host}:{port}")

        # Accept incoming connections
        client_socket, client_address = server_socket.accept()
        print(f"Connection from {client_address} has been established.")

        # Receive data from the client
        message = client_socket.recv(1024).decode()

        # Print the received message
        print(f"Received message: {message}")

        # Send a response back to the client
        response = "Hello from the server!"
        print(f"Sending response to the client: {response}")
        client_socket.sendall(response.encode())

    # Print error message if an exception occurs
    except OSError as e:
        print(f"Socket error: {e}")

    # Close the sockets in a finally block to ensure they are closed even if an error occurs
    finally:
        if client_socket:
            print("Closing client socket...")
            client_socket.close()

        if server_socket:
            print("Closing server socket...")
            server_socket.close()

if __name__ == "__main__":
    main()