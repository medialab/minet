# =============================================================================
# Minet Hyphe Dump Unit Tests
# =============================================================================
from types import SimpleNamespace
from unittest.mock import Mock

import casanova
import pytest

from minet.cli.hyphe import dump
from minet.hyphe.constants import PAGE_CSV_HEADERS, WEBENTITY_CSV_HEADERS


@pytest.fixture
def dumped_corpus(tmp_path, monkeypatch):
    def open_with_windows_newlines(path, mode, *, encoding, newline=None):
        # Simulate Windows text mode when the caller leaves newline unspecified.
        if newline is None:
            newline = "\r\n"
        return open(path, mode, encoding=encoding, newline=newline)

    monkeypatch.setattr(dump, "open", open_with_windows_newlines, raising=False)

    client = Mock()
    corpus = client.return_value.corpus.return_value
    corpus.count.return_value = {"webentities": 1, "pages": 2}
    corpus.webentities.return_value = [
        {
            "id": "site",
            "name": "Example",
            "status": "IN",
            "pages_total": 2,
            "homepage": "https://example.org/",
            "prefixes": [],
            "indegree": 0,
            "outdegree": 0,
            "undirected_degree": 0,
        }
    ]
    corpus.webentity_pages.return_value = [
        {"url": "https://example.org/one", "lru": "one", "crawled": False},
        {"url": "https://example.org/two", "lru": "two", "crawled": False},
    ]
    monkeypatch.setattr(dump, "HypheAPIClient", client)

    dump.action(
        SimpleNamespace(
            output_dir=tmp_path,
            corpus="test",
            url="https://example.org/api/",
            password=None,
            statuses=None,
            body=False,
            page_count=None,
        )
    )
    return tmp_path


@pytest.mark.parametrize(
    ("filename", "headers", "rows"),
    [
        (
            "webentities.csv",
            WEBENTITY_CSV_HEADERS,
            [["site", "Example", "IN", "2", "https://example.org/", ""] + ["0"] * 4],
        ),
        (
            "pages.csv",
            PAGE_CSV_HEADERS,
            [
                ["https://example.org/one", "one", "site", "IN", "", "0"] + [""] * 6,
                ["https://example.org/two", "two", "site", "IN", "", "0"] + [""] * 6,
            ],
        ),
    ],
    ids=["webentities", "pages"],
)
def test_dump_csv_newlines(dumped_corpus, filename, headers, rows):
    path = dumped_corpus / filename
    expected_csv = "".join(",".join(row) + "\r\n" for row in [headers, *rows])
    assert path.read_bytes() == expected_csv.encode("utf-8")

    with casanova.reader(path) as reader:
        assert reader.fieldnames == headers
        assert list(reader) == rows
