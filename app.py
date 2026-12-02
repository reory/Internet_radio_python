# Main file to run the program.
from data.database import initialise_database
from gui.main_window import MainWindow


def main():
    """Launch the main application window."""

    initialise_database()

    MainWindow()
    
if __name__ == "__main__":
    main()