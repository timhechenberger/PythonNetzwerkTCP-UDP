import socket
import struct
import threading

stop_threads = False

def RcvThreadFunction(conn, addr):
    global stop_threads

    with conn:
        while stop_threads == False:
            # Receive the data (expecting 4 bytes for int32)
            data = conn.recv(4)
            if data == None:
                print ("Client disconnected??")

            if len(data) == 4:
                # Unpack the data from network byte order to int32
                value = struct.unpack('!i', data)[0]
                print(f"{addr}: Received int32 value: {value}")
            else:
                print("Received incomplete data")
                if len(data) == 0:
                    print ("Client seems disconnected. Exit")
                    conn.close()
                    break
        conn.close()
        
def start_server(host='localhost', port=12345):
    global stop_threads
    # Create a TCP/IP socket
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        # Bind the socket to the address and port
        s.bind((host, port))
        
        # Listen for incoming connections
        s.listen()
        print(f"Server listening on {host}:{port}")
        
        try:
            while True:
                # Wait for a connection
                conn, addr = s.accept()
                print(f"Connected by {addr}")

                th = threading.Thread(target=RcvThreadFunction, args=(conn,addr))
                th.start()
        except KeyboardInterrupt:
            stop_threads = True
            s.close()
            print ("Server closed")

if __name__ == "__main__":
    start_server()
