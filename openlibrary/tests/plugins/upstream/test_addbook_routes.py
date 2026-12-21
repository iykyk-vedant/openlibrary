import pytest
import web

from infogami.utils import delegate
from openlibrary.plugins.upstream import addbook


def test_addbook_route_uses_upstream_redirect(monkeypatch):
    monkeypatch.setitem(web.ctx, "headers", [])
    monkeypatch.setitem(web.ctx, "path", "/addbook")
    monkeypatch.setitem(web.ctx, "home", "")

    handler = delegate.pages["/addbook"][None]
    assert handler is addbook.addbook

    with pytest.raises(web.HTTPError, match="301 Moved Permanently"):
        handler().GET()

    assert dict(web.ctx.headers)["Location"] == "/books/add"


def test_clonebook_route_is_not_registered():
    assert "/clonebook" not in delegate.pages
