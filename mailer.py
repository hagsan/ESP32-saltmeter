"""
Minimal SMTP client for Gmail (STARTTLS) on MicroPython.
"""

import usocket as socket
import ssl as ssl
import ubinascii


def _send_line(sock, line: str):
    sock.write((line + "\r\n").encode())


def _expect(sock, code_prefix: str):
    while True:
        resp = sock.readline()
        if not resp:
            raise OSError("SMTP error: no response")

        # Debug (optional)
        # print(resp)

        if not resp.startswith(code_prefix.encode()):
            raise OSError("SMTP error: {}".format(resp))

        # Last line has a space after the code, not '-'
        if resp[len(code_prefix):len(code_prefix)+1] == b" ":
            return resp


def send_email(user, app_password, to_addr, subject, body):
    addr = socket.getaddrinfo("smtp.gmail.com", 587)[0][-1]
    sock = socket.socket()
    sock.connect(addr)

    _expect(sock, "220")

    _send_line(sock, "EHLO esp32")
    _expect(sock, "250")

    _send_line(sock, "STARTTLS")
    _expect(sock, "220")

    sock = ssl.wrap_socket(sock, server_hostname="smtp.gmail.com")

    _send_line(sock, "EHLO esp32")
    _expect(sock, "250")

    _send_line(sock, "AUTH LOGIN")
    _expect(sock, "334")

    _send_line(sock, ubinascii.b2a_base64(user.encode()).strip().decode())
    _expect(sock, "334")

    _send_line(sock, ubinascii.b2a_base64(app_password.encode()).strip().decode())
    _expect(sock, "235")

    _send_line(sock, "MAIL FROM:<{}>".format(user))
    _expect(sock, "250")

    _send_line(sock, "RCPT TO:<{}>".format(to_addr))
    _expect(sock, "250")

    _send_line(sock, "DATA")
    _expect(sock, "354")

    headers = [
        "From: {}".format(user),
        "To: {}".format(to_addr),
        "Subject: {}".format(subject),
    ]

    msg = "\r\n".join(headers) + "\r\n\r\n" + body
    sock.write(msg.encode())
    sock.write(b"\r\n.\r\n")

    _expect(sock, "250")

    _send_line(sock, "QUIT")
    sock.close()

