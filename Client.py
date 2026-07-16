from socket import *

serverName = 'localhost'
serverPort = 12000

clientSocket = socket(AF_INET, SOCK_STREAM)
clientSocket.connect((serverName, serverPort))

server_menu = clientSocket.recv(2048).decode()


user_input = input(server_menu)


clientSocket.send(user_input.encode())


result = clientSocket.recv(1024).decode()

print("\n" + "#"*50)
print(result)
print("#"*50 + "\n")

clientSocket.close()
