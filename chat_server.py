import socket
# this is the server code

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
# the server is like a teacher sitting in a classroom waiting for the students to come in

server.bind(("127.0.0.1", 5555))
# the
server.listen(1)
print("Server listening on port 5555...")

conn, addr = server.accept()
print(f"Connected by {addr}")

while True:
    data = conn.recv(1024)
    if not data:
        break
    print("client:", data.decode())
    reply = input("server: ")
    conn.send(reply.encode())

conn.close()