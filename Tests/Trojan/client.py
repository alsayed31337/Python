import os
import socket

HOST = '127.0.0.1'
PORT = 8500

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
	s.connect((HOST, PORT))
	s.sendall(b'Hello, world')
	data = s.recv(1024).decode()
	if data == "Hello, world":
		while True:
			if (recv := s.recv(1024).decode()) != "":
				if recv[:4] == "exec":
					s.sendall(os.popen(recv[4:].lstrip()).read().encode())