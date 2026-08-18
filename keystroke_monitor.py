import tkinter as tk


class KeystrokeMonitor:
    def __init__(self, root):
        self.root = root
        self.root.title("Keystroke Monitor - Task 04")
        self.root.geometry("650x500")

        self.key_count = 0

        title = tk.Label(
            root,
            text="Keystroke Monitor",
            font=("Arial", 18, "bold")
        )
        title.pack(pady=10)

        instruction = tk.Label(
            root,
            text="Type inside the box below to monitor your keystrokes.",
            font=("Arial", 11)
        )
        instruction.pack(pady=5)

        self.text_area = tk.Text(
            root,
            height=8,
            width=65
        )
        self.text_area.pack(pady=10)

        self.text_area.bind("<KeyPress>", self.handle_keypress)

        self.counter_label = tk.Label(
            root,
            text="Keystrokes: 0",
            font=("Arial", 11, "bold")
        )
        self.counter_label.pack(pady=5)

        log_title = tk.Label(
            root,
            text="Keystroke Log",
            font=("Arial", 12, "bold")
        )
        log_title.pack(pady=5)

        self.log_area = tk.Listbox(
            root,
            height=8,
            width=50
        )
        self.log_area.pack(pady=5)

        clear_button = tk.Button(
            root,
            text="Clear",
            command=self.clear_data
        )
        clear_button.pack(pady=10)

    def handle_keypress(self, event):
        self.key_count += 1

        self.counter_label.config(
            text=f"Keystrokes: {self.key_count}"
        )

        key_name = event.keysym

        self.log_area.insert(
            tk.END,
            f"Key {self.key_count}: {key_name}"
        )

    def clear_data(self):
        self.text_area.delete("1.0", tk.END)
        self.log_area.delete(0, tk.END)

        self.key_count = 0

        self.counter_label.config(
            text="Keystrokes: 0"
        )


def main():
    root = tk.Tk()
    app = KeystrokeMonitor(root)
    root.mainloop()


if __name__ == "__main__":
    main()