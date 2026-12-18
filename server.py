import socket

s = socket.socket()
s.bind(("0.0.0.0", 8080))
s.listen(1)

print("[+] Listening for income TCP connection on port 8080")

conn, addr = s.accept()
print(f"[+]We got a connection from {addr}")
print("Shell>", end=" ")

while True:
    cmd = input()
    if cmd.lower() in ["exit", "quit"]:
        break
    conn.send(cmd.encode())
    result = conn.recv(4096).decode()
    print(result)
    print("Shell>", end=" ")

conn.close()
s.close()