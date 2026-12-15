"""Chạy một script local và từ chối kết nối ngoài loopback trong tiến trình đó."""
import runpy
import socket
import sys
from pathlib import Path

attempts=[]
connect=socket.socket.connect
connect_ex=socket.socket.connect_ex


def guard(original):
    def guarded(sock,address):
        host=address[0] if isinstance(address,tuple) else ''
        if host not in ['127.0.0.1','::1','localhost']:
            attempts.append(str(host))
            raise RuntimeError('External network disabled during local reproduction')
        return original(sock,address)
    return guarded


def main():
    if len(sys.argv)<2: raise SystemExit('Usage: python src/run_offline.py src/script.py [arguments]')
    path=Path(sys.argv[1]).resolve()
    sys.argv=sys.argv[1:]
    socket.socket.connect=guard(connect);socket.socket.connect_ex=guard(connect_ex)
    sys.path.insert(0,str(path.parent))
    runpy.run_path(str(path),run_name='__main__')
    if attempts: raise RuntimeError('Script attempted external network access')


if __name__=='__main__': main()
