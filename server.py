import socket
import threading

#MODIFY THE Variables according to needed. you can also modify the code to read data from output data from files 

simultaneous_connections = True     #ENABLE_MULTIPLE_SIMAULTANEOUS_CONNECTIONS
stay_active = True                  #KEEP_THE_SERVICE_ON         
response_time_limit = True          #REMOVE_TIME_LIMIT
time_limit_seconds = 10             #SET_TIME_LIMIT

port = 5656                         #SET_PORT_TO_RUN_ON

question = "What is the Capital City Of India?" #MODIFY_THE_QUESTION

correct_response = "Delhi"                      #EXPECTED_REPONSE

def handle_client(conn, addr):
    if response_time_limit:
        conn.settimeout(time_limit_seconds)
    try:
        conn.sendall(question.encode())
        client_response = conn.recv(1024).decode().strip().lower()
        if client_response == correct_response:
            conn.sendall(b"Yes, you're right!")        #OUTPUT_WHEN_EXPECTED_OUTPUT_IS_CORRECT
        else:
            conn.sendall(b"You're wrong!")             #OUTPUT_WHEN_EXPECTED_OUTPUT_IS_WRONG
    except socket.timeout:
        conn.sendall(b"Time limit exceeded. Disconnected.")
    except:
        pass
    conn.close()

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind(('0.0.0.0', port))
server_socket.listen(5)
print(f"Server started on port {port}. Waiting for connections...")

while True:
    conn, addr = server_socket.accept()
    print(f"Connected by {addr}")
    if simultaneous_connections:
        threading.Thread(target=handle_client, args=(conn, addr), daemon=True).start()
    else:
        handle_client(conn, addr)
    if not stay_active:
        break

server_socket.close()

#github.com/abhishek-velpula