from random import randint
import socket
import ipaddress

def generate_otp():
    otp = randint(100000, 999999)
    return otp


def check_port():
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(3)
    target = input("Enter the target ip: ")
    try:
        port = int(input("Enter the port number: "))
        if 0 <= port <= 65535:
            print("valid port number")
            result = sock.connect_ex((target, port))
            if result == 0:
                print("port is OPEN")
            else:
                print("port is CLOSED")
        else:
            print("invalid port number")
    except ValueError:
        print("invalid port number")

    finally:
        sock.close()

def check_password():
    password = input("Enter the password: ")
    if len(password) < 8:
        print("password is too short")
    else:
         print("password length is valid")
    special = False
    uppercase = False
    lowercase = False
    number = False
    for char in password:
        if not char.isalnum():
            special = True
        if char.isupper():
            uppercase = True
        if char.islower():
            lowercase = True
        if char.isdigit():
            number = True
    if special:
        print("Special character found")
    else:
        print("No special character found")
    if uppercase:
        print("Uppercase found")
    else:
        print("No Uppercase found")
    if lowercase:
        print("Lower case found")
    else:
        print("No Lower case found")
    if number:
        print("Number found")
    else:
        print("No Number found")
    if len(password)>= 8 and uppercase and lowercase and number and special:
        print("Strong Password")
    else:
        print("weak Password")

def check_ip():
    ip = input("Enter the ip address: ")
    try:
        ipaddress.ip_address(ip)
        print("Valid IP address")
    except ValueError:
        print("Invalid IP address")


print("SECURITY TOOLKIT")

print("1. OTP Generator")
print("2. Port Checker")
print("3. Password Checker")
print("4. IP Validator")
print("5. Exit")

while True:
    choice = input("Choose an option: ")
    if choice == "1":
        result = generate_otp()
        print("YOUR OTP:", result)

    elif choice == "2":
        check_port()


    elif choice == "3":
        check_password()

    elif choice == "4":
        check_ip()

    elif choice == "5":
        print("5. Goodbye!")
        break
    else:
        print("Invalid Choice!")
