import socket
import struct
import time

SERVER_IP = '127.0.0.1'
SERVER_PORT = 5488
INTS_PER_PACKET = 5
INTERVAL = 0.001

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.connect((SERVER_IP, SERVER_PORT))
seq = 1

try:
    while True:
        packet = struct.pack('!' + 'i'*INTS_PER_PACKET, *( [seq] + [0]*(INTS_PER_PACKET-1) ))
        s.sendall(packet)
        seq += 1
        time.sleep(INTERVAL)
except (KeyboardInterrupt, BrokenPipeError):
    pass
finally:
    s.close()
