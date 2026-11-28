
import os
import shutil
from datetime import datetime


class BackupRestore:

    def __init__(self):

        self.data_folder = "data"

        self.backup_folder = os.path.join(
            self.data_folder, "backups"
        )

        self.notes_file = os.path.join(
            self.data_folder, "notes.json"
        )

        os.makedirs(self.backup_folder, exist_ok=True)

    # Create backup
    def create_backup(self):

        if not os.path.isfile(self.notes_file):
            print("Notes file does not exist!")
            return

        timestamp = datetime.now().strftime(
            "%Y%m%d_%H%M%S"
        )

        backup_filename = f"notes_backup_{timestamp}.json"

        backup_path = os.path.join(
            self.backup_folder, backup_filename
        )

        try:

            shutil.copy2(
                self.notes_file,
                backup_path
            )

            print("\nBackup created successfully!")
            print("Backup file:", backup_filename)

        except OSError as error:

            print("Backup failed:", error)

    # View available backups
    def view_backups(self):

        backups = [
            filename
            for filename in os.listdir(self.backup_folder)
            if filename.endswith(".json")
            and filename.startswith("notes_backup_")
            and os.path.isfile(
                os.path.join(self.backup_folder, filename)
            )
        ]

        if not backups:
            print("No backups available!")
            return []

        backups.sort(reverse=True)

        print("\n===== AVAILABLE BACKUPS =====")

        for index, filename in enumerate(backups, start=1):
            print(f"{index}. {filename}")

        return backups

    # Restore backup
    def restore_backup(self):

        backups = self.view_backups()

        if not backups:
            return

        try:

            choice = int(
                input("\nEnter backup number to restore: ")
            )

            if choice < 1 or choice > len(backups):
                print("Invalid backup number!")
                return

            selected_backup = backups[choice - 1]

            backup_path = os.path.join(
                self.backup_folder,
                selected_backup
            )

            # Validate backup JSON before restoring
            import json

            with open(backup_path, "r") as file:
                json.load(file)

            shutil.copy2(
                backup_path,
                self.notes_file
            )

            print("\nBackup restored successfully!")
            print("Restored file:", selected_backup)

        except ValueError:
            print("Please enter a valid number!")

        except (OSError, json.JSONDecodeError) as error:
            print("Restore failed:", error)

    # Main menu
    def backup_menu(self):

        while True:

            print("\n===== BACKUP & RESTORE =====")
            print("1. Create Backup")
            print("2. View Backups")
            print("3. Restore Backup")
            print("4. Back to Main Menu")

            choice = input("Enter your choice: ")

            if choice == "1":
                self.create_backup()

            elif choice == "2":
                self.view_backups()

            elif choice == "3":
                self.restore_backup()

            elif choice == "4":
                print("Returning to Main Menu...")
                break

            else:
                print("Invalid choice! Try again.")


if __name__ == "__main__":

    backup = BackupRestore()
    backup.backup_menu()
