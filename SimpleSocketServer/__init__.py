from socket import socket
from socketserver import BaseRequestHandler, ThreadingTCPServer
from typing import override


class MyRequestHandler(BaseRequestHandler):
    """Test"""

    @override
    def handle(self):
        try:
            while True:
                assert type(self.request) == socket
                print(f"Type of request {self.request} is {type(self.request)}")
                self.request.sendall(b"Prompt: ")
                all_data = b""
                while True:
                    raw_data: bytearray = bytearray(self.request.recv(1024))
                    print(f"This is the raw data: {raw_data}")
                    all_data += raw_data
                    if b"\r\n" in all_data:
                        break
                all_data_string = all_data.decode("utf-8").strip()
                print(f"Got command: {all_data_string}")
                if all_data_string.lower() == "quit":
                    self.request.sendall(b"Bye!\r\n")
                    break
                if all_data_string.lower().startswith("whisper"):
                    print("Got command whisper")
                    self.request.sendall(
                        f"whisper: {all_data_string[7:].lower()}\r\n".encode()
                    )
                elif all_data_string.lower().startswith("shout"):
                    print("Got command shout")
                    self.request.sendall(
                        f"SHOUTING!!! {all_data_string.upper()}\r\n".encode()
                    )
                else:
                    self.request.sendall(f"Echo: {all_data_string}\r\n".encode())
        except Exception as e:
            print(e)


class MyForkingTCPServer(ThreadingTCPServer):
    def __init__(
        self,
        server_address,
        RequestHandlerClass,
        bind_and_activate: bool = True,
    ) -> None:
        self.allow_reuse_address = True
        super().__init__(server_address, RequestHandlerClass, bind_and_activate)


def main():
    HOST, PORT = "0.0.0.0", 9999

    # Create the server, binding to localhost on port 9999
    with MyForkingTCPServer((HOST, PORT), MyRequestHandler) as server:
        # Activate the server; this will keep running until you
        # interrupt the program with Ctrl-C
        server.allow_reuse_address = True
        server.serve_forever()


if __name__ == "__main__":
    main()
