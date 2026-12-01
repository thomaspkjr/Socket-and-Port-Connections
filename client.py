# Genrate a socket client that connects to a server and sends a message.
from timeit import default_timer as timer

# Use a decorator to time the execution of the main function
def timefunc(func):
    def inner(*args, **kwargs):
        start = timer()
        result = func(*args, **kwargs)
        end = timer()
        message = f"Time taken: {end - start} seconds"
        print(message)
        return result
    return inner

# import the socket module to create a socket client
import socket

# Define the main function to run the client with the timefunc decorator to time its execution
@timefunc
def main():
    # Define the host and port to connect to the server
    host = 'localhost'
    port = 5000
    client_socket = None

    # Use a try-except block to handle exceptions
    try:
        # Create a socket object and connect to the server
        client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        # Use the connect_ex method to connect to the server and check for errors
        result = client_socket.connect_ex((host, port))
        if result == 0:
            print("Connected!")
            message = input("Enter a message: ")
            print("Sending message to the server")
            # Send the message to the server and receive a response
            client_socket.sendall(message.encode())
            response = client_socket.recv(1024).decode()
            print(f"Server response: {response}")
        
        # Print error message if an exception occurs
        else:
            print(f"Connection failed. Error code: {result}")
    # Print error message if an exception occurs
    except OSError as e:
        print(f"Socket error: {e}")

    finally:
        # Close the socket in a finally block to ensure it is closed even if an error occurs
        if client_socket:
            print("Closing client socket...")
            client_socket.close()
            print("Client socket closed.")

# Run the main function if the script is executed directly
if __name__ == '__main__':
    main()