import socket
import struct
import threading

SERVER_IP = '127.0.0.1'
SERVER_PORT = 5488
INTS_PER_PACKET = 5
REPORT_EVERY = 1000

def client_thread(conn, addr):
    expected_seq = 1
    received = 0
    lost = 0
    while True:
        data = conn.recv(INTS_PER_PACKET * 4)
        if not data:
            break
        try:
            vals = struct.unpack('!' + 'i'*INTS_PER_PACKET, data)
        except:
            continue
        seq = vals[0]
        received += 1
        if seq != expected_seq and seq > expected_seq:
            lost += seq - expected_seq
        expected_seq = seq + 1
        if received % REPORT_EVERY == 0:
            pct = (lost / (received + lost) * 100) if (received + lost) > 0 else 0
            print(f"[{addr}] Empfangen: {received}, Verloren: {lost} ({pct:.2f}%)")
    conn.close()

srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
srv.bind((SERVER_IP, SERVER_PORT))
srv.listen(5)
print(f"Server läuft auf {SERVER_IP}:{SERVER_PORT}")

while True:
    conn, addr = srv.accept()
    threading.Thread(target=client_thread, args=(conn, addr), daemon=True).start()
