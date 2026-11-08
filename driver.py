import tkinter as tk
import main_menu as m

def clear_frame(frame):
    for widget in frame.winfo_children():
        widget.destroy()
    # Reset any leftover grid configuration from the previous menu
    for i in range(10):
        frame.rowconfigure(i, weight=0, uniform='', minsize=0)
        frame.columnconfigure(i, weight=0, uniform='', minsize=0)

def main():
    window = tk.Tk()
    window.title("Movie Records")
    window.geometry("1000x1000")

    main_frame = tk.Frame(window, background="#f7eed5")

    main_frame.pack(side="top", expand=True, fill="both")

    m.main_menu(main_frame)

    window.mainloop()

if __name__ == '__main__':
    main()