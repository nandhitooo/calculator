import tkinter as tk

def input_item(item):
    global expression
    expression = expression + str(item)
    input_text.set(expression)

def clear():
    global expression
    expression = ""
    input_text.set("")

def calculate():
    global expression
    try:
        result = str(eval(expression))
        input_text.set(result)
        expression = ""
    except:
        input_text.set("Error")
        expression = ""

root = tk.Tk()
root.title("Simple Calculator")
root.geometry("400x400")
root.resizable(False, False)
root.configure(bg="lightgray")

expression = ""
input_text = tk.StringVar()

main_frame = tk.Frame(root, width=400, height=70, bd=0, highlightbackground="black", highlightcolor="black", highlightthickness=1)
main_frame.pack(side=tk.TOP, fill=tk.BOTH, padx=10, pady=10)

frame = tk.Entry(main_frame, font=('arial', 24, 'bold'), textvariable=input_text, width=18, bg="white", bd=0, justify=tk.RIGHT)
frame.grid(row=0, column=0, ipady=15)

frame_buttons = tk.Frame(root, bg='gray')
frame_buttons.pack(padx=10, pady=5)

num_color = "black"
operator_color = "blue"
action_color = "red"

#Line 1
tk.Button(frame_buttons, text="C", fg=action_color, width=5, height=2, command=clear).grid(row=0, column=0)
tk.Button(frame_buttons, text="/", fg=operator_color, width=5, height=2, command=lambda: input_item("/")).grid(row=0, column=1)
tk.Button(frame_buttons, text="*", fg=operator_color, width=5, height=2, command=lambda: input_item("*")).grid(row=0, column=2)
tk.Button(frame_buttons, text='^', fg=operator_color, width=5, height=2, command=lambda: input_item("**")).grid(row=0, column=3)

#Line 2
tk.Button(frame_buttons, text="7", fg=num_color, width=5, height=2, command=lambda: input_item(7)).grid(row=1, column=0)
tk.Button(frame_buttons, text="8", fg=num_color, width=5, height=2, command=lambda: input_item(8)).grid(row=1, column=1)
tk.Button(frame_buttons, text="9", fg=num_color, width=5, height=2, command=lambda: input_item(9)).grid(row=1, column=2)
tk.Button(frame_buttons, text='*', fg=operator_color, width=5, height=2, command=lambda: input_item("*")).grid(row=1, column=3)

#Line 3
tk.Button(frame_buttons, text="4", fg=num_color, width=5, height=2, command=lambda: input_item(4)).grid(row=2, column=0)
tk.Button(frame_buttons, text="5", fg=num_color, width=5, height=2, command=lambda: input_item(5)).grid(row=2, column=1)
tk.Button(frame_buttons, text="6", fg=num_color, width=5, height=2, command=lambda: input_item(6)).grid(row=2, column=2)
tk.Button(frame_buttons, text='-', fg=operator_color, width=5, height=2, command=lambda: input_item("-")).grid(row=2, column=3)

#Line 4
tk.Button(frame_buttons, text="1", fg=num_color, width=5, height=2, command=lambda: input_item(1)).grid(row=3, column=0)
tk.Button(frame_buttons, text="2", fg=num_color, width=5, height=2, command=lambda: input_item(2)).grid(row=3, column=1)
tk.Button(frame_buttons, text="3", fg=num_color, width=5, height=2, command=lambda: input_item(3)).grid(row=3, column=2)
tk.Button(frame_buttons, text='+', fg=operator_color, width=5, height=2, command=lambda: input_item("+")).grid(row=3, column=3)

#Line 5
tk.Button(frame_buttons, text=".", fg=num_color, width=5, height=2, command=lambda: input_item(".")).grid(row=4, column=0)
tk.Button(frame_buttons, text="0", fg=num_color, width=5, height=2, command=lambda: input_item(0)).grid(row=4, column=1)
tk.Button(frame_buttons, text="=", fg=operator_color, width=5, height=2, command=calculate).grid(row=4, column=2)
tk.Button(frame_buttons, text='√', fg=operator_color, width=5, height=2, command=lambda: input_item("**0.5")).grid(row=4, column=3)

root.mainloop()