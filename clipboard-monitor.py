import pyperclip
import time
import datetime
import os

# Define the path and polling interval
HISTORY_FILE_PATH = "clipboard_history.txt"
POLLING_INTERVAL_SECONDS = 0.5  # Check clipboard every 500ms

def append_to_file(content):
    """Opens the history file and appends the new clipboard content with a timestamp."""
    try:
        # Use 'a' mode for appending
        with open(HISTORY_FILE_PATH, 'a', encoding='utf-8') as f:
            timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            record = f"--- [{timestamp}] ---\n{content}\n\n"
            f.write(record)
        return True
    except IOError as e:
        print(f"Error saving to file: {e}")
        return False

def main():
    print(f"Starting Python clipboard monitor. Saving history to: {HISTORY_FILE_PATH}")
    print("Press Ctrl+C in the terminal to stop the application.")

    # last_content stores the last known clipboard content to detect changes.
    last_content = ""

    # Initial read to set the baseline content
    try:
        initial_content = pyperclip.paste()
        last_content = initial_content.strip()
    except pyperclip.PyperclipException as e:
        print(f"Error reading clipboard initially: {e}. Some operating systems may require additional libraries.")

    # Start the main monitoring loop
    try:
        while True:
            # Wait for the polling interval
            time.sleep(POLLING_INTERVAL_SECONDS)

            try:
                current_content = pyperclip.paste()
            except pyperclip.PyperclipException as e:
                # Handle cases where the clipboard might be temporarily locked or inaccessible
                # (e.g., another application is modifying it).
                print(f"Clipboard access error: {e}")
                continue

            # Clean up the content (e.g., remove leading/trailing whitespace)
            trimmed_content = current_content.strip()

            # Check if the content has changed and is not empty
            if trimmed_content and trimmed_content != last_content:
                # Content has changed! Save it to the file.
                if append_to_file(trimmed_content):
                    # Success, update last_content and print status
                    last_content = trimmed_content
                    now = datetime.datetime.now().strftime("%H:%M:%S")
                    print(f"[{now}] Copied and saved new content (Length: {len(trimmed_content)})")

    except KeyboardInterrupt:
        print("\nClipboard monitor stopped by user.")
    except Exception as e:
        print(f"\nAn unexpected error occurred: {e}")

if __name__ == "__main__":
    main()
