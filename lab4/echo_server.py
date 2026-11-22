"""ЛБ4, завдання 1a: echo-сервер (обслуговує одного клієнта і завершується)."""
import socket

HOST = "127.0.0.1"
PORT = 50007


def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.bind((HOST, PORT))
        server.listen(1)
        print(f"Echo-сервер слухає {HOST}:{PORT}")

        conn, addr = server.accept()
        with conn:
            print("Підключився клієнт", addr)
            while True:
                data = conn.recv(1024)
                if not data:  # клієнт закрив з'єднання
                    break
                print("Отримано:", data.decode("utf-8"))
                conn.sendall(data)  # повертаємо ті самі дані
        print("Клієнт відключився, сервер завершує роботу")


if __name__ == "__main__":
    main()
