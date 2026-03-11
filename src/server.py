import socket


def load_html(filename):
    with open(filename, 'r', encoding='utf-8') as file:
        return file.read()


def run_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind(('localhost', 5000))
    server.listen(10)

    while True:
        client, addr = server.accept()
        request = client.recv(1024).decode()

        # Загружаем HTML страницы контактов
        html_content = load_html('contacts.html')

        # Формируем HTTP ответ
        response = f'HTTP/1.1 200 OK\r\nContent-Type: text/html\r\n\r\n{html_content}'
        client.send(response.encode())
        client.close()


if __name__ == '__main__':
    run_server()