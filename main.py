from port_scanner import port_scan
from brute_forcer import brute_force
from banner_grabber import grab_banner

def menu():
    print("\n--- Penetration Testing Toolkit ---")
    print("1. Port Scanner")
    print("2. Brute Force Attack")
    print("3. Banner Grabbing")
    print("4. Exit")

def main():
    while True:
        menu()
        choice = input("Select an option: ")

        if choice == "1":
            port_scan()
        elif choice == "2":
            brute_force()
        elif choice == "3":
            grab_banner()
        elif choice == "4":
            print("Exiting Toolkit...")
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()

