

\# Personal Productivity Suite - User Guide



\## 1. Introduction



Personal Productivity Suite is a Python-based command-line application that provides six productivity tools in one application.



Users can access different tools through the main menu.



\## 2. How to Start the Application



1\. Open Command Prompt.

2\. Navigate to the project folder.

3\. Activate the virtual environment.

4\. Run the application.



Commands:



```cmd

cd /d "C:\\Users\\Admin\\OneDrive\\Desktop\\Personal\_Productivity\_Suite"

venv\\Scripts\\activate

python main.py

```



\## 3. Main Menu



After running the application, the following menu appears:



1\. Calculator

2\. Notes Manager

3\. Timer \& Stopwatch

4\. File Organizer

5\. Unit Converter

6\. Backup \& Restore

7\. Exit



Enter the corresponding number to select a tool.



\## 4. Calculator



The Calculator performs basic mathematical operations.



Available operations:

\- Addition

\- Subtraction

\- Multiplication

\- Division



Enter the numbers and select the required operation.



The application handles invalid inputs and division by zero.



\## 5. Notes Manager



The Notes Manager allows users to manage personal notes.



Available operations:

\- Add a new note

\- View all notes

\- Search notes

\- Edit an existing note

\- Delete a note



Notes are stored in JSON format in the `data/notes.json` file.



\## 6. Timer \& Stopwatch



The Timer module provides two functions:



\*\*Countdown Timer\*\*

\- Enter the required duration.

\- The timer counts down until it reaches zero.



\*\*Stopwatch\*\*

\- Start the stopwatch.

\- Measure elapsed time.

\- Stop the stopwatch.



Press Ctrl+C to interrupt a running timer or stopwatch.



\## 7. File Organizer



The File Organizer arranges files into folders based on their extensions.



Supported categories:

\- Documents

\- Images

\- Videos

\- Audio

\- Code

\- Others



Select the folder you want to organize when prompted.



Important: Test this feature using sample files first.



\## 8. Unit Converter



The Unit Converter supports three conversion categories:



\- Length

\- Weight

\- Temperature



Select a category, enter the source unit, destination unit, and value to perform the conversion.



\## 9. Backup \& Restore



This module helps protect saved notes.



Available operations:

\- Create Backup

\- View Available Backups

\- Restore Backup



Backup files are stored in:



`data/backups/`



\## 10. Exit Application



Select option 7 from the main menu to exit the application.



\## 11. Troubleshooting



\*\*Problem: Python is not recognized\*\*



Install Python and ensure it is added to the system PATH.



\*\*Problem: Invalid menu choice\*\*



Enter a valid number from the displayed menu.



\*\*Problem: Invalid unit\*\*



Enter a supported unit for the selected conversion category.



\*\*Problem: File Organizer moves files\*\*



Check the destination folders after organizing files. Always test with sample files before organizing important data.



\## 12. Conclusion



Personal Productivity Suite combines useful productivity features in a single Python application. It demonstrates Python programming, OOP concepts, file handling, exception handling, and modular architecture.





