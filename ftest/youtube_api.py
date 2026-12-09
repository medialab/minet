from itertools import islice

from minet.cli.utils import get_rcfile
from minet.cli.console import console
from minet.youtube import YouTubeAPIClient

config = get_rcfile()
assert config is not None

client = YouTubeAPIClient(config["youtube"]["key"])
console.print(
    list(islice(client.search_channels("test", raw=False), 10)),
    highlight=True,
)
