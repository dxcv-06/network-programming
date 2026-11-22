"""ЛБ4, завдання 3: TCP-сервер, що приймає текстовий файл від клієнта
і зберігає його у папку received/.

Протокол: клієнт спочатку надсилає заголовок "ім'я_файлу|розмір\n",
а потім вміст файлу (розмір байтів). Сервер відповідає "OK ...".
"""
import os
import socket

HOST = "127.0.0.1"
PORT = 50008
SAVE_DIR = "received"


def read_header(conn):
    """Читає дані до символу \n. Повертає (заголовок, решта_даних)."""
    data = b""
    while b"\n" not in data:
        chunk = conn.recv(1024)
        if not chunk:
            raise ConnectionError("з'єднання закрито до отримання заголовка")
        data += chunk
    header, rest = data.split(b"\n", 1)
    return header.decode("utf-8"), rest


def receive_file(conn):
    """Отримує файл. Повертає (ім'я, вміст у байтах)."""
    header, content = read_header(conn)
    filename, size = header.rsplit("|", 1)
    size = int(size)

    while len(content) < size:
        chunk = conn.recv(4096)
        if not chunk:
            break
        content += chunk

    # basename - щоб клієнт не міг записати файл поза папкою received/
    return os.path.basename(filename), content


def main():
    os.makedirs(SAVE_DIR, exist_ok=True)

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.bind((HOST, PORT))
        server.listen(5)
        print(f"Файловий сервер слухає {HOST}:{PORT}, файли зберігаються у {SAVE_DIR}/")

        while True:
            conn, addr = server.accept()
            with conn:
                filename, content = receive_file(conn)
                path = os.path.join(SAVE_DIR, filename)
                with open(path, "wb") as f:
                    f.write(content)
                print(f"Від {addr} отримано файл {filename} ({len(content)} байт) -> {path}")
                conn.sendall(f"OK {filename} {len(content)} bytes".encode("utf-8"))


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nСервер зупинено")
