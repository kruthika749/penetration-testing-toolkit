import socket

def port_scan():
    print("Port scanner module loaded")  # DEBUG LINE
    target = input("Enter target IP or domain: ")

    for port in range(1, 101):
        try:
            s = socket.socket()
            s.settimeout(0.5)
            s.connect((target, port))
            print(f"[OPEN] Port {port}")
            s.close()
        except:
            pass
