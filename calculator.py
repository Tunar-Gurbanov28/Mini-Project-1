from tkinter import *

window = Tk()
window.geometry("315x510")
window.resizable(False,False)
window.title("calculator")
window.iconbitmap("calculator.ico")
window.config(bg="black")

entry = Entry(window, width=15, font=("Courier New", 26, "bold"))
entry.grid(row=0, column=0, columnspan=4, padx=5, pady=10)

btnclr = Button(window, text="CLEAR", width=14, height=3, font=("Courier New", 14, "bold"), bg="yellow")
btnclr.grid(row=1, column=0, columnspan=2, padx=2, pady=2)

btn_back = Button(window, text="⌫", width=6, height=3, font=("Courier New", 14, "bold"), bg="green")
btn_back.grid(row=1, column=2, padx=2, pady=2)

btn_div = Button(window, text="÷", width=6, height=3, font=("Courier New", 14, "bold"), bg="green")
btn_div.grid(row=1, column=3, padx=2, pady=2)

btn7 = Button(window, text="7", width=6, height=3, font=("Courier New", 14, "bold"), bg="green")
btn7.grid(row=2, column=0, padx=2, pady=2)

btn8 = Button(window, text="8", width=6, height=3, font=("Courier New", 14, "bold"), bg="green")
btn8.grid(row=2, column=1, padx=2, pady=2)

btn9 = Button(window, text="9", width=6, height=3, font=("Courier New", 14, "bold"), bg="green")
btn9.grid(row=2, column=2, padx=2, pady=2)

btn_mul = Button(window, text="X", width=6, height=3, font=("Courier New", 14, "bold"), bg="green")
btn_mul.grid(row=2, column=3, padx=2, pady=2)

btn4 = Button(window, text="4", width=6, height=3, font=("Courier New", 14, "bold"), bg="green")
btn4.grid(row=3, column=0, padx=2, pady=2)

btn5 = Button(window, text="5", width=6, height=3, font=("Courier New", 14, "bold"), bg="green")
btn5.grid(row=3, column=1, padx=2, pady=2)

btn6 = Button(window, text="6", width=6, height=3, font=("Courier New", 14, "bold"), bg="green")
btn6.grid(row=3, column=2, padx=2, pady=2)

btn_min = Button(window, text="-", width=6, height=3, font=("Courier New", 14, "bold"), bg="green")
btn_min.grid(row=3, column=3, padx=2, pady=2)

btn1 = Button(window, text="1", width=6, height=3, font=("Courier New", 14, "bold"), bg="green")
btn1.grid(row=4, column=0, padx=2, pady=2)

btn2 = Button(window, text="2", width=6, height=3, font=("Courier New", 14, "bold"), bg="green")
btn2.grid(row=4, column=1, padx=2, pady=2)

btn3 = Button(window, text="3", width=6, height=3, font=("Courier New", 14, "bold"), bg="green")
btn3.grid(row=4, column=2, padx=2, pady=2)

btn_pl = Button(window, text="+", width=6, height=3, font=("Courier New", 14, "bold"), bg="green")
btn_pl.grid(row=4, column=3, padx=2, pady=2)

btn_pl_min = Button(window, text="+/-", width=6, height=3, font=("Courier New", 14, "bold"), bg="green")
btn_pl_min.grid(row=5, column=0, padx=2, pady=2)

btn0 = Button(window, text="0", width=6, height=3, font=("Courier New", 14, "bold"), bg="green")
btn0.grid(row=5, column=1, padx=2, pady=2)

btn_dot = Button(window, text=".", width=6, height=3, font=("Courier New", 14, "bold"), bg="green")
btn_dot.grid(row=5, column=2, padx=2, pady=2)

btn_eql = Button(window, text="=", width=6, height=3, font=("Courier New", 14, "bold"), bg="green")
btn_eql.grid(row=5, column=3, padx=2, pady=2)

window.mainloop()