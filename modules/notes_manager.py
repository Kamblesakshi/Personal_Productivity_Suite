
import json
import os
from datetime import datetime


class NotesManager:

    def __init__(self):
        self.notes = []
        self.file_path = "data/notes.json"
        self.load_notes()

    def load_notes(self):
        try:
            with open(self.file_path, "r") as file:
                self.notes = json.load(file)

        except (FileNotFoundError, json.JSONDecodeError):
            self.notes = []
            self.save_notes()

    def save_notes(self):
        with open(self.file_path, "w") as file:
            json.dump(self.notes, file, indent=4)

    def add_note(self):
        title = input("Enter note title: ").strip()
        content = input("Enter note content: ").strip()

        if not title or not content:
            print("Title and content cannot be empty!")
            return

        note_id = max(
            (note["id"] for note in self.notes),
            default=0
        ) + 1

        current_time = datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )

        note = {
            "id": note_id,
            "title": title,
            "content": content,
            "created": current_time,
            "modified": current_time
        }

        self.notes.append(note)
        self.save_notes()

        print("Note added successfully!")
        print("Note ID:", note_id)

    def view_notes(self):
        if not self.notes:
            print("No notes available!")
            return

        for note in self.notes:
            print("\n-----------------------")
            print("ID:", note["id"])
            print("Title:", note["title"])
            print("Content:", note["content"])
            print("Created:", note["created"])

    def search_notes(self):
        keyword = input("Enter title to search: ").strip().lower()

        found = False

        for note in self.notes:
            if keyword in note["title"].lower():
                print("\nID:", note["id"])
                print("Title:", note["title"])
                print("Content:", note["content"])
                found = True

        if not found:
            print("No matching notes found!")

    def edit_note(self):
        try:
            note_id = int(input("Enter note ID to edit: "))

            for note in self.notes:
                if note["id"] == note_id:

                    new_title = input("Enter new title: ").strip()
                    new_content = input("Enter new content: ").strip()

                    if not new_title or not new_content:
                        print("Fields cannot be empty!")
                        return

                    note["title"] = new_title
                    note["content"] = new_content
                    note["modified"] = datetime.now().strftime(
                        "%Y-%m-%d %H:%M:%S"
                    )

                    self.save_notes()
                    print("Note updated successfully!")
                    return

            print("Note ID not found!")

        except ValueError:
            print("Please enter a valid numeric ID!")

    def delete_note(self):
        try:
            note_id = int(input("Enter note ID to delete: "))

            for note in self.notes:
                if note["id"] == note_id:
                    self.notes.remove(note)
                    self.save_notes()
                    print("Note deleted successfully!")
                    return

            print("Note ID not found!")

        except ValueError:
            print("Please enter a valid numeric ID!")


def notes_menu():
    manager = NotesManager()

    while True:
        print("\n===== NOTES MANAGER =====")
        print("1. View All Notes")
        print("2. Add New Note")
        print("3. Search Notes")
        print("4. Edit Note")
        print("5. Delete Note")
        print("6. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            manager.view_notes()

        elif choice == "2":
            manager.add_note()

        elif choice == "3":
            manager.search_notes()

        elif choice == "4":
            manager.edit_note()

        elif choice == "5":
            manager.delete_note()

        elif choice == "6":
            print("Returning to Main Menu...")
            break

        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    notes_menu()
