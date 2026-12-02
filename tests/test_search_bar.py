import pytest #noqa
from unittest.mock import MagicMock, patch
from gui.search_bar import SearchBar

# Keep a reference to the real __init__ method from gui/search_bar.py
_REAL_SEARCH_BAR_INIT = SearchBar.__init__


@pytest.fixture(autouse=True)
def mock_search_bar(monkeypatch):
    """
    Prevents SearchBar from calling super().__init__() (Tkinter engine),
    bypassing GUI thread hangs during automated pytest runs.
    """

    def fake_init(self, parent, on_search):
        """Create a mock search bar instance."""

        self.on_search = on_search
        self.entry = MagicMock()

    monkeypatch.setattr(SearchBar, "__init__", fake_init)


def test_search_triggers_callback(mock_search_bar):
    """Test search triggers callback with normalised query."""

    parent = MagicMock()
    on_search = MagicMock()

    widget = SearchBar(parent, on_search)
    widget.entry.get.return_value = "  Rock FM  "

    widget._search()

    on_search.assert_called_once_with("rock fm")


def test_search_empty_string(mock_search_bar):
    """Test empty search query handling."""

    parent = MagicMock()
    on_search = MagicMock()

    widget = SearchBar(parent, on_search)
    widget.entry.get.return_value = "   "

    widget._search()

    on_search.assert_called_once_with("")


def test_bind_called():
    """
    Tests widget binding by intercepting the real CTkEntry/Entry constructor
    before SearchBar instantiates it.
    """

    parent = MagicMock()
    on_search = MagicMock()

    with patch("gui.search_bar.ctk.CTkEntry") as mock_entry_cls, \
         patch("gui.search_bar.ctk.CTkFrame.__init__", return_value=None):
        
        mock_entry_instance = MagicMock()
        mock_entry_cls.return_value = mock_entry_instance

        widget = SearchBar.__new__(SearchBar)
        _REAL_SEARCH_BAR_INIT(widget, parent, on_search)

        # Verifies <KeyRelease> binding against the mocked entry widget
        mock_entry_instance.bind.assert_called_once_with("<KeyRelease>", widget._search)
