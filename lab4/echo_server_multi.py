"""ЛБ4, завдання 2: echo-сервер, що працює постійно
і обслуговує клієнтів по черзі (послідовно)."""
import socket

HOST = "127.0.0.1"
PORT = 50007


def handle_client(conn, addr):
    """Обслуговує одного клієнта, поки той не закриє з'єднання."""
    with conn:
        print("Підключився клієнт", addr)
        while True:
            data = conn.recv(1024)
            if not data:
                break
            print(f"  {addr} -> {data.decode('utf-8')}")
            conn.sendall(data)
        print("Клієнт відключився", addr)


def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.bind((HOST, PORT))
        server.listen(5)  # черга очікуючих підключень
        print(f"Echo-сервер слухає {HOST}:{PORT} (Ctrl+C для зупинки)")

        client_number = 0
        while True:  # сервер працює постійно
            conn, addr = server.accept()
            client_number += 1
            print(f"--- клієнт №{client_number}")
            handle_client(conn, addr)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nСервер зупинено")
