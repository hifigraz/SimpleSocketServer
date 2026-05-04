from logging import DEBUG
from logging import basicConfig as loggingConfig
from logging import getLogger
from socket import socket
from socketserver import BaseRequestHandler
from typing import override

logger = getLogger(__name__)
loggingConfig(level=DEBUG)
logger.debug(f"{__name__} loaded")


class RequestHandler(BaseRequestHandler):
    """Test"""

    @override
    def handle(self):
        while True:
            #
            # Handle as long, the client does not exit.
            #
            assert type(self.request) == socket

            logger.debug(f"Type of request {self.request} is {type(self.request)}")

            #
            # Send the Prompt to the client
            #
            self.request.sendall(b"Prompt: ")

            all_data = b""
            while True:
                #
                # Read input from the client until carriage-return linefeed \r\n
                #
                raw_data: bytearray = bytearray(self.request.recv(1024))
                print(f"This is the raw data: {raw_data}")
                all_data += raw_data
                if b"\r\n" in all_data:
                    break

            all_data_string = all_data.decode("utf-8").strip()
            logger.debug(f"Got command: {all_data_string}")

            #
            # Dispatch the command:
            #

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
