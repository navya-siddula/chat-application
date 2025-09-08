import socket

# this is the client code
client=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
# the client goes to the server and connects to it
client.connect(("127.0.0.1",5555))
# the client is now connected to the server and can send and receive messages
print("connected to server!")
# the client can now send and receive messages
while True:
    # the client can send a message to the server
    msg=input("you:")
    # the client sends the message to the server
    client.send(msg.encode())
    # the client receives a reply from the server
    reply=client.recv(1024).decode()
    # the client prints the reply from the server
    print("server:",reply)
    # if the client sends "exit", the client will exit the loop and close the connection

