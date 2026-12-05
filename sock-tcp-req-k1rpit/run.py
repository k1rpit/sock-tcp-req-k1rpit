from sockmodul import reqtcp
import sys

arg_sys = sys.argv[1:]

if __name__ == '__main__':
    req = reqtcp.ReqSockNode(ip=arg_sys[0],port=int(arg_sys[1]),timeout=float(arg_sys[2]),delay=int(arg_sys[-1]))
    req.sock_req()