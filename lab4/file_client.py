"""ЛБ4, завдання 4: TCP-клієнт, що відправляє текстовий файл на сервер.

Використання: python file_client.py <шлях_до_файлу>
"""
import os
import socket
import sys

HOST = "127.0.0.1"
PORT = 50008


def send_file(path):
    with open(path, "rb") as f:
        content = f.read()

    filename = os.path.basename(path)
    header = f"{filename}|{len(content)}\n".encode("utf-8")

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
        client.connect((HOST, PORT))
        client.sendall(header + content)
        answer = client.recv(1024).decode("utf-8")

    print(f"Надіслано файл {filename} ({len(content)} байт)")
    print("Відповідь сервера:", answer)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Використання: python file_client.py <шлях_до_файлу>")
        sys.exit(1)
    if not os.path.isfile(sys.argv[1]):
        print("Файл не знайдено:", sys.argv[1])
        sys.exit(1)
    send_file(sys.argv[1])
