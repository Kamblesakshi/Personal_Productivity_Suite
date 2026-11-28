
from modules.calculator import calculator
from modules.notes_manager import notes_menu
from modules.timer import Timer
from modules.file_organizer import file_organizer_menu
from modules.backup_restore import BackupRestore
from modules.unit_converter import UnitConverter


def main_menu():

    timer = Timer()
    converter = UnitConverter()

    while True:

        print("\n===================================")
        print("    PERSONAL PRODUCTIVITY SUITE")
        print("===================================")

        print("1. Calculator")
        print("2. Notes Manager")
        print("3. Timer & Stopwatch")
        print("4. File Organizer")
        print("5. Unit Converter")
        print("6. Backup & Restore")
        print("7. Exit")

        choice = input("\nEnter your choice (1-7): ")

        if choice == "1":
            calculator()

        elif choice == "2":
            notes_menu()

        elif choice == "3":
            timer.timer_menu()

        elif choice == "4":
            file_organizer_menu()

        elif choice == "5":
            converter.converter_menu()

        elif choice == "6":
            backup = BackupRestore()
            backup.backup_menu()

        elif choice == "7":
            print("Thank you for using Personal Productivity Suite!")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main_menu()
