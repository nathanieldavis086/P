#LTF
import tkinter as tk

# Function to handle button click
def on_button_click(button_text):
    print(f"You clicked: {button_text}")

# Create the main window
root = tk.Tk()
root.title("Dynamic Buttons Example")

# List of button texts
button_texts = ["Button 1", "Button 2", "Button 3", "Button 4"]

# Loop through the list and create buttons
for text in button_texts:
    button = tk.Button(root, text=text, font=("Arial", 14), command=lambda t=text: on_button_click(t))
    button.pack(pady=5)  # Add some spacing between buttons

# Run the application
root.mainloop()