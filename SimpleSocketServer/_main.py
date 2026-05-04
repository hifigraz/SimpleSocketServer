from logging import DEBUG
from logging import basicConfig as loggingConfig
from logging import getLogger

from ._handler import RequestHandler
from ._server import Server

logger = getLogger(__name__)
loggingConfig(level=DEBUG)
logger.debug(f"{__name__} loaded")


def main():
    HOST, PORT = "0.0.0.0", 9999

    logger.info(f"Starting Server on {HOST, PORT}")
    with Server((HOST, PORT), RequestHandler) as server:
        server.serve_forever()
