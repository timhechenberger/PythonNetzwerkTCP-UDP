import socket
import struct
import time

def send_int32(value, host='localhost', port=12345):
    # Create a TCP/IP socket
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        # Connect the socket to the server
        s.connect((host, port))
        
        try:
            while True:
                # Convert the integer to 4 bytes in network byte order (big-endian)
                data = struct.pack('!i', value)
                
                # Send the data to the server
                s.send(data)
                
                print(f"Sent: {value}")
                value += 1
                time.sleep(1)
        except KeyboardInterrupt:
            s.close()
            print ("Strg+C")

if __name__ == "__main__":
    # Example usage: send the integer 1234
    send_int32(1)
