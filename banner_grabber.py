import socket

def grab_banner():
    print("Banner grabber module loaded")  # DEBUG
    target = input("Enter target IP: ")
    port = int(input("Enter port: "))

    try:
        s = socket.socket()
        s.connect((target, port))
        s.send(b"Hello\r\n")
        banner = s.recv(1024)
        print(f"Banner: {banner.decode(errors='ignore')}")
        s.close()
    except:
        print("Could not grab banner")
