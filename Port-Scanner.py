# Port scanner 
import socket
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

# Define a Scanner class to scan for open ports on a given IP address
class Scanner:
    # Initialize the Scanner class with an IP address and an empty list of open ports and closed ports
    def __init__(self, ip):
        self.open_ports = []
        self.ip = ip
    # Define a string representation of the Scanner object to display the IP address being scanned
    def __repr__(self):
        return 'Scanner: {}'.format(self.ip)

    # Define a method to scan a range of ports on the given IP address
    def scan(self, lowerport, upperport):
        for port in range(lowerport, upperport + 1):
            if self.is_open(port):
                self.add_port(port)

    # Define a method to add an open port to the list of open ports
    def add_port(self, port):
        self.open_ports.append(port)

    # Define a method to check if a port is open
    def is_open(self, port):
        # Create a socket object and set a timeout for the connection attempt
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        # Set a timeout of 0.25 seconds for the connection attempt
        s.settimeout(.25)
        result = s.connect_ex((self.ip, port))
        if result == 0:
            print(f"Port {port}: OPEN")
            self.add_port(port)
        else:
            print(f"Port {port}: CLOSED")
        s.close()
        return result == 0

# Use a decorator to time the execution of the main function
@timefunc
def main():
    # Define a list of allowed hosts to scan
    allowed_hosts = [
    "127.0.0.1",
    "localhost",
    "scanme.nmap.org"
]
    # Prompt the user to enter an IP address or URL to scan, and check if it is in the allowed_hosts list
    ip = input("Enter the IP address or URL to scan: ")
    if ip not in allowed_hosts:
        print("IP address not allowed. Please enter a valid IP address.")
        return
    # Create a Scanner object with the provided IP address
    scanner = Scanner(ip)
    # Use a try-except block to handle exceptions, accepting user input for the lower and upper port numbers
    try:
        lowerport = int(input("Enter the lower port number: "))
        upperport = int(input("Enter the upper port number: "))
        if lowerport < 1 or upperport > 65535 or lowerport > upperport:
            print("Invalid port range.")
            return
        scanner.scan(lowerport, upperport)
        # Print the scan results
        print("\n--- Scan Results ---")
        if scanner.open_ports:
            for port in scanner.open_ports:
                print(f"Port {port} is OPEN")
        else:
            print("No open ports found.")
    
    # Print error message if an exception occurs with invalid input, or socket errors
    except ValueError:
        print("Invalid input. Please enter valid port numbers as integers.")

    except socket.gaierror:
        print("Unable to resolve host.")

    except OSError as e:
        print(f"Socket error: {e}")

#  Run the main function if the script is executed directly
if __name__ == '__main__':
    main()