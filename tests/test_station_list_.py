from unittest.mock import MagicMock, patch

import pytest

from gui.station_list import StationList


@pytest.fixture(autouse=True)
def mock_customtkinter_base(monkeypatch):
    """
    Prevents CustomTkinter / Tkinter from initializing a real Tcl/Tk root window,
    which creates background threads that hang subprocesses on Windows.
    """
    monkeypatch.setattr(
        "gui.station_list.ctk.CTkScrollableFrame.__init__", 
        lambda self, *a, **k: None
    )


@pytest.fixture
def sample_stations():
    """Fixture providing sample station data."""

    return {
        "Rock FM": {"category": "Rock", "country": "US"},
        "Jazz FM": {"category": "Jazz", "country": "UK"},
    }


@pytest.fixture
def sample_flags():
    """Fixture providing mock country flags."""

    return {
        "US": MagicMock(name="US_flag"),
        "UK": MagicMock(name="UK_flag"),
    }



def test_build_list_creates_rows(sample_stations, sample_flags):
    """Test building station list rows."""

    # Create mocks that return properly configured instances
    mock_frame_instance = MagicMock()
    mock_frame_instance.pack = MagicMock()
    mock_frame_instance.pack_forget = MagicMock()
    mock_frame_instance.destroy = MagicMock()

    mock_frame_class = MagicMock(return_value=mock_frame_instance)
    mock_label_class = MagicMock()
    mock_button_class = MagicMock()

    with (
        patch("gui.station_list.ctk.CTkScrollableFrame", MagicMock()),
        patch("gui.station_list.ctk.CTkFrame", mock_frame_class),
        patch("gui.station_list.ctk.CTkLabel", mock_label_class),
        patch("gui.station_list.ctk.CTkButton", mock_button_class),
    ):
        parent = MagicMock()
        play_callback = MagicMock()

        widget = StationList(parent, sample_stations, sample_flags, play_callback)

        # Should create one row per station
        assert len(widget.rows) == 2
        assert "Rock FM" in widget.rows
        assert "Jazz FM" in widget.rows


def test_play_button_calls_callback(sample_stations, sample_flags):
    """Test play button triggers callback."""

    # Create mocks that return properly configured instances
    mock_frame_instance = MagicMock()
    mock_frame_instance.pack = MagicMock()
    mock_frame_instance.pack_forget = MagicMock()
    mock_frame_instance.destroy = MagicMock()

    mock_frame_class = MagicMock(return_value=mock_frame_instance)
    mock_label_class = MagicMock()
    mock_button_class = MagicMock()

    with (
        patch("gui.station_list.ctk.CTkFrame", mock_frame_class),
        patch("gui.station_list.ctk.CTkLabel", mock_label_class),
        patch("gui.station_list.ctk.CTkButton", mock_button_class),
    ):
        parent = MagicMock()
        play_callback = MagicMock()

        StationList(parent, sample_stations, sample_flags, play_callback)

        # Grab the first created button's command
        # mock_ctk.CTkButton was called with command=lambda: play_callback(name)
        command = mock_button_class.call_args_list[0].kwargs["command"]

        # Simulate clicking the button
        command()

        play_callback.assert_called_once_with("Rock FM")


# TEST: filter() hides/shows rows
def test_filter_logic(sample_stations, sample_flags):
    """Test filtering returns matching stations."""

    # Track created frame instances
    frame_instances = []

    def create_frame_instance(*args, **kwargs):
        """Create and track a mock frame."""

        instance = MagicMock()
        instance.pack = MagicMock()
        instance.pack_forget = MagicMock()
        instance.destroy = MagicMock()
        frame_instances.append(instance)
        return instance

    mock_frame_class = MagicMock(side_effect=create_frame_instance)
    mock_label_class = MagicMock()
    mock_button_class = MagicMock()

    with (
        patch("gui.station_list.ctk.CTkFrame", mock_frame_class),
        patch("gui.station_list.ctk.CTkLabel", mock_label_class),
        patch("gui.station_list.ctk.CTkButton", mock_button_class),
    ):
        parent = MagicMock()
        play_callback = MagicMock()

        widget = StationList(parent, sample_stations, sample_flags, play_callback)

        # Each row is a mocked CTkFrame
        row_rock = widget.rows["Rock FM"]
        row_jazz = widget.rows["Jazz FM"]

        # Reset mock call history
        row_rock.pack.reset_mock()
        row_rock.pack_forget.reset_mock()
        row_jazz.pack.reset_mock()
        row_jazz.pack_forget.reset_mock()

        # Filter for "rock"
        widget.filter("rock")

        row_rock.pack.assert_called_once()
        row_jazz.pack_forget.assert_called_once()

        # Filter for "jazz"
        row_rock.pack.reset_mock()
        row_rock.pack_forget.reset_mock()
        row_jazz.pack.reset_mock()
        row_jazz.pack_forget.reset_mock()

        widget.filter("jazz")

        row_jazz.pack.assert_called_once()
        row_rock.pack_forget.assert_called_once()


def test_filter_non_string(sample_stations, sample_flags):
    """Filter ignores non-string"""

    # Track created frame instances
    frame_instances = []

    def create_frame_instance(*args, **kwargs):
        """Create and track a mock frame."""
    
        instance = MagicMock()
        instance.pack = MagicMock()
        instance.pack_forget = MagicMock()
        instance.destroy = MagicMock()
        frame_instances.append(instance)
        return instance

    mock_frame_class = MagicMock(side_effect=create_frame_instance)
    mock_label_class = MagicMock()
    mock_button_class = MagicMock()

    with (
        patch("gui.station_list.ctk.CTkFrame", mock_frame_class),
        patch("gui.station_list.ctk.CTkLabel", mock_label_class),
        patch("gui.station_list.ctk.CTkButton", mock_button_class),
    ):
        parent = MagicMock()
        play_callback = MagicMock()

        widget = StationList(parent, sample_stations, sample_flags, play_callback)

        # Reset call counts after creation
        for instance in frame_instances:
            instance.pack.reset_mock()
            instance.pack_forget.reset_mock()

        # Ensure no crash and no calls
        widget.filter(None)

        for row in widget.rows.values():
            row.pack.assert_not_called()
            row.pack_forget.assert_not_called()


def test_build_list_clears_existing_rows(sample_stations, sample_flags):
    """Test building list clears existing rows."""

    mock_frame_instance = MagicMock()
    mock_frame_instance.pack = MagicMock()
    mock_frame_instance.pack_forget = MagicMock()
    mock_frame_instance.destroy = MagicMock()

    mock_frame_class = MagicMock(return_value=mock_frame_instance)

    with (
        patch("gui.station_list.ctk.CTkFrame", mock_frame_class),
        patch("gui.station_list.ctk.CTkLabel", MagicMock()),
        patch("gui.station_list.ctk.CTkButton", MagicMock()),
    ):
        widget = StationList(MagicMock(), sample_stations, sample_flags, MagicMock())

        # Call build_list again to trigger clearing logic
        widget.build_list(sample_stations)

        # destroy() should have been called on old rows
        assert mock_frame_instance.destroy.called


def test_flag_label_is_created(sample_stations, sample_flags):
    """Test country flag label creation."""

    mock_frame_instance = MagicMock()
    mock_frame_instance.pack = MagicMock()

    mock_frame_class = MagicMock(return_value=mock_frame_instance)
    mock_label_class = MagicMock()
    mock_button_class = MagicMock()

    with (
        patch("gui.station_list.ctk.CTkFrame", mock_frame_class),
        patch("gui.station_list.ctk.CTkLabel", mock_label_class),
        patch("gui.station_list.ctk.CTkButton", mock_button_class),
    ):
        StationList(MagicMock(), sample_stations, sample_flags, MagicMock())

        # Assert flag label was created at least once
        assert (
            mock_label_class.call_args_list[0].kwargs["image"] in sample_flags.values()
        )


def test_filter_returns_early_on_non_string(sample_stations, sample_flags):
    with (
        patch("gui.station_list.ctk.CTkFrame", MagicMock(return_value=MagicMock())),
        patch("gui.station_list.ctk.CTkLabel", MagicMock()),
        patch("gui.station_list.ctk.CTkButton", MagicMock()),
    ):
        """Test filter returns early for non-string input."""

        widget = StationList(MagicMock(), sample_stations, sample_flags, MagicMock())

        # Should not crash and should not modify filtered_stations
        before = widget.filtered_stations.copy()
        widget.filter(123)  # non-string
        assert widget.filtered_stations == before
