import socket
import datetime
from time import sleep



class ReqSockNode:
    def __init__(self,ip: str,*,port:int,timeout: float,delay=0):
        self.ip = ip
        self.port = port
        self.timeout = timeout
        self.delay = delay
        self.date = datetime.date.today()

    def sock_req(self):
        print('data:\t',self.date)
        with socket.socket(socket.AF_INET,socket.SOCK_STREAM) as sock:
            sock.settimeout(self.timeout)
            sock_conn=sock.connect_ex((self.ip,self.port))
            if sock_conn == 0:
                sleep(self.delay)
                print('[+] connect!',f'IP:\t{self.ip} port:\t{self.port}')
                sock.sendall(b'\r\n\r\n')
                sock_conn_answer=sock.recv(2048)
                if sock_conn_answer:
                    print('[~] answer:\n',sock_conn_answer.decode('utf-8',errors='ignore'))
                    while sock:
                        user_input = input(f'{self.ip}>') 
                        sock.sendall(f'{user_input}\r\n'.encode('utf-8'))
                        print(sock.recv(2048))
                else:
                    print('[~] no answer')



            else:
                print('[-] no connect!',f'IP:\t{self.ip} port:\t{self.port}')

