#calculate miles to kilometer with simple graphical app
#importing tkinter module
from tkinter import *

#this function calculates and show it in result label
def miles_to_kilometer():
    miles = float(miles_input.get())
    kilometer = miles * 1.609
    kilometer_result_label.config(text=f"{kilometer}Km")

#creating our app window 
window = Tk()
window.title("Miles To Kilometer")
window.config(padx=20, pady=20)

#create input for getting mile
miles_input = Entry(width=7)
miles_input.grid(column=1, row=0)


miles_label = Label(text="Miles")
miles_label.grid(column=2, row=0)

is_equal_label = Label(text="is equal to")
is_equal_label.grid(column=0, row=1)

kilometer_result_label = Label(text="0")
kilometer_result_label.grid(column=1, row=1)

kilometer_label = Label(text="Km")
kilometer_label.grid(column=2, row=1)

#create calculate button and initialize to our calculate function
calculate_button = Button(text="Calculate", command=miles_to_kilometer)
calculate_button.grid(column=1, row=2)

window.mainloop()