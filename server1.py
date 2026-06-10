import socket

HOST = "127.0.0.1"
PORT = 5001

with open("data_server1.txt", "r", encoding="utf-8") as f:
    redovi_server1 = [red.strip() for red in f.readlines()]

with open("data_server2.txt", "r", encoding="utf-8") as f:
    redovi_server2 = [red.strip() for red in f.readlines()]

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

odgovor = client.recv(1024).decode()
print(odgovor)

print("Redovi koje Server2 nema:")

for red in redovi_server1:
    if red not in redovi_server2:
        print(red)

client.close()