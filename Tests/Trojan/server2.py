import time
import socket

HOST = '127.0.0.1'
PORT = 8500

def recv_timeout(the_socket,timeout=2):
	the_socket.setblocking(0)

	total_data=[];
	data='';

	begin=time.time()
	while 1:
		if total_data and time.time()-begin > timeout:
			break
		elif time.time()-begin > timeout*2:
			break

	try:
		data = the_socket.recv(8192).decode()
		if data:
			total_data.append(data)
			begin = time.time()
		else:
			time.sleep(0.1)
	except:
		pass

	return ''.join(total_data)

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
	s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
	s.bind((HOST, PORT))
	s.listen()
	conn, addr = s.accept()
	with conn:
		print('Connected by', addr)
		data = conn.recv(1024)
		conn.sendall(data)
		while True:
			conn.sendall(input(">").encode())
			data = recv_timeout(conn, 1)
			print(data)