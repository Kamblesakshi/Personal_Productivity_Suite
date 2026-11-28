
import os
import shutil


class FileOrganizer:

    def __init__(self):

        self.file_types = {
            "Documents": [
                ".pdf", ".docx", ".doc", ".txt", ".xlsx", ".pptx"
            ],

            "Images": [
                ".jpg", ".jpeg", ".png", ".gif", ".svg"
            ],

            "Videos": [
                ".mp4", ".avi", ".mkv", ".mov"
            ],

            "Audio": [
                ".mp3", ".wav", ".aac"
            ],

            "Code": [
                ".py", ".java", ".html", ".css", ".js", ".cpp"
            ]
        }

    def organize_files(self):

        folder_path = input(
            "Enter folder path to organize: "
        ).strip().strip('"')

        if not os.path.isdir(folder_path):
            print("Invalid folder path!")
            return

        try:

            for filename in os.listdir(folder_path):

                source_path = os.path.join(
                    folder_path, filename
                )

                if not os.path.isfile(source_path):
                    continue

                extension = os.path.splitext(filename)[1].lower()

                destination_folder = "Others"

                for category, extensions in self.file_types.items():

                    if extension in extensions:
                        destination_folder = category
                        break

                destination_path = os.path.join(
                    folder_path, destination_folder
                )

                os.makedirs(destination_path, exist_ok=True)

                target_path = os.path.join(
                    destination_path, filename
                )

                if os.path.exists(target_path):
                    print("Skipped duplicate file:", filename)
                    continue

                shutil.move(source_path, target_path)

                print(
                    f"Moved {filename} -> {destination_folder}"
                )

            print("\nFile organization completed!")

        except PermissionError:
            print("Permission denied! Check folder permissions.")

        except OSError as error:
            print("File operation error:", error)


def file_organizer_menu():

    organizer = FileOrganizer()

    while True:

        print("\n===== FILE ORGANIZER =====")
        print("1. Organize Files")
        print("2. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            organizer.organize_files()

        elif choice == "2":
            print("Returning to Main Menu...")
            break

        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":

    file_organizer_menu()
