
import time


class Timer:

    # Countdown Timer
    def countdown(self):

        try:
            seconds = int(input("Enter countdown time in seconds: "))

            if seconds <= 0:
                print("Please enter a positive number!")
                return

            print("\nCountdown Started!")

            while seconds > 0:

                minutes, remaining_seconds = divmod(seconds, 60)

                print(
                    f"\rTime Remaining: {minutes:02d}:{remaining_seconds:02d}",
                    end=""
                )

                time.sleep(1)
                seconds -= 1

            print("\nTime is up!")

        except ValueError:
            print("Please enter a valid number!")

    # Stopwatch
    def stopwatch(self):

        print("\nStopwatch Started!")
        print("Press Ctrl + C to stop the stopwatch.")

        start_time = time.time()

        try:
            while True:

                elapsed = int(time.time() - start_time)

                minutes, seconds = divmod(elapsed, 60)
                hours, minutes = divmod(minutes, 60)

                print(
                    f"\rStopwatch: {hours:02d}:{minutes:02d}:{seconds:02d}",
                    end=""
                )

                time.sleep(1)

        except KeyboardInterrupt:
            print("\nStopwatch Stopped!")

    # Timer Menu
    def timer_menu(self):

        while True:

            print("\n===== TIMER & STOPWATCH =====")
            print("1. Countdown Timer")
            print("2. Stopwatch")
            print("3. Back to Main Menu")

            choice = input("Enter your choice: ")

            if choice == "1":
                self.countdown()

            elif choice == "2":
                self.stopwatch()

            elif choice == "3":
                print("Returning to Main Menu...")
                break

            else:
                print("Invalid choice! Try again.")


if __name__ == "__main__":

    timer = Timer()
    timer.timer_menu()
