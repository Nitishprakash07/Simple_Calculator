from tkinter import *

def get_digit(digit):
        current = result_label['text']
        new = current + str(digit)
        result_label.config(text=new)

def clear():
        result_label.config(text='')

def get_operator(op):
        global first_number, operator

        current = result_label['text']
        if current == '':
                return            # do nothing if empty
        
        first_number = int(current)
        operator = op
        result_label.config(text='')

def get_result():
        global first_number, second_number, operator

        if result_label['text'] == '':
                return          # avoid crash
        
        second_number = int(result_label['text'])

        if operator == '+':
                result_label.config(text=str(first_number + second_number))
        elif operator == '-':
                result_label.config(text=str(first_number - second_number))
        elif operator == '*':
                result_label.config(text=str(first_number * second_number))
        else:
                if second_number == 0:
                        result_label.config(text='Error')
                else:
                        result_label.config(text=str(round(first_number / second_number,2)))



root = Tk()

root.title('Calculator')

root.iconbitmap('calculator_icon.ico')
root.geometry('380x550')
root.resizable(0,0)
root.configure(background= 'black')

result_label = Label(root, text='', bg='black', fg='white', anchor='e')
result_label.grid(row=0, column=0,columnspan=5, pady=(50,25), sticky='e')
result_label.config(font=('verdana',30,'bold'))


btn7 = Button(root, text='7', bg='black', fg='white', height=2, command=lambda : get_digit(7))
btn7.grid(row=1, column=0, sticky='nsew')
btn7.config(font=('verdana',14))

btn8 = Button(root, text='8', bg='black', fg='white', height=2, command=lambda : get_digit(8))
btn8.grid(row=1, column=1, sticky='nsew')
btn8.config(font=('verdana',14))

btn9 = Button(root, text='9', bg='black', fg='white', height=2, command=lambda : get_digit(9))
btn9.grid(row=1, column=2, sticky='nsew')
btn9.config(font=('verdana',14))

btn_add = Button(root, text='+', bg='orange', fg='white', height=2, command=lambda :get_operator('+'))
btn_add.grid(row=1, column=3, sticky='nsew')
btn_add.config(font=('verdana',14))


btn4 = Button(root, text='4', bg='black', fg='white', height=2, command=lambda : get_digit(4))
btn4.grid(row=2, column=0, sticky='nsew')
btn4.config(font=('verdana',14))

btn5 = Button(root, text='5', bg='black', fg='white', height=2, command=lambda : get_digit(5))
btn5.grid(row=2, column=1, sticky='nsew')
btn5.config(font=('verdana',14))

btn6 = Button(root, text='6', bg='black', fg='white', height=2, command=lambda : get_digit(6))
btn6.grid(row=2, column=2, sticky='nsew')
btn6.config(font=('verdana',14))

btn_sub = Button(root, text='-', bg='orange', fg='white', height=2, command=lambda :get_operator('-'))
btn_sub.grid(row=2, column=3, sticky='nsew')
btn_sub.config(font=('verdana',14))


btn1 = Button(root, text='1', bg='black', fg='white', height=2, command=lambda : get_digit(1))
btn1.grid(row=3, column=0, sticky='nsew')
btn1.config(font=('verdana',14))

btn2 = Button(root, text='2', bg='black', fg='white', height=2, command=lambda : get_digit(2))
btn2.grid(row=3, column=1, sticky='nsew')
btn2.config(font=('verdana',14))

btn3 = Button(root, text='3', bg='black', fg='white', height=2, command=lambda : get_digit(3))
btn3.grid(row=3, column=2, sticky='nsew')
btn3.config(font=('verdana',14))

btn_mul = Button(root, text='*', bg='orange', fg='white', height=2, command=lambda :get_operator('*'))
btn_mul.grid(row=3, column=3, sticky='nsew')
btn_mul.config(font=('verdana',14))


btn_clr = Button(root, text='C', bg='#FF6B6B', fg='#FFFFFF', height=2, command=lambda : clear())
btn_clr.grid(row=4, column=0, sticky='nsew')
btn_clr.config(font=('verdana',14))

btn0 = Button(root, text='0', bg='black', fg='white', height=2, command=lambda : get_digit(0))
btn0.grid(row=4, column=1, sticky='nsew')
btn0.config(font=('verdana',14))

btn_equals = Button(root, text='=', bg="#34C759", fg='white', height=2, command= get_result)
btn_equals.grid(row=4, column=2, sticky='nsew')
btn_equals.config(font=('verdana',14))

btn_div = Button(root, text='/', bg='orange', fg='white', height=2, command=lambda :get_operator('/'))
btn_div.grid(row=4, column=3, sticky='nsew')
btn_div.config(font=('verdana',14))

for i in range(4):
    root.grid_columnconfigure(i, weight=1)

for i in range(1, 5):
    root.grid_rowconfigure(i, weight=1)


root.mainloop()