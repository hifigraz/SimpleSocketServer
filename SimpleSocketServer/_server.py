from socketserver import ThreadingTCPServer


class Server(ThreadingTCPServer):
    def __init__(
        self,
        server_address: tuple[str, int],
        RequestHandlerClass: type,
        bind_and_activate: bool = True,
    ) -> None:
        self.allow_reuse_address: bool = True
        super().__init__(
            server_address,
            RequestHandlerClass,
            bind_and_activate,
        )
