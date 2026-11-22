"""ЛБ4, завдання 1b: echo-клієнт.

Використання: python echo_client.py [текст повідомлення]
"""
import socket
import sys

HOST = "127.0.0.1"
PORT = 50007


def main():
    message = " ".join(sys.argv[1:]) or "Hello, server!"

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
        client.connect((HOST, PORT))
        client.sendall(message.encode("utf-8"))
        data = client.recv(1024)

    print("Надіслано:", message)
    print("Отримано: ", data.decode("utf-8"))


if __name__ == "__main__":
    main()
