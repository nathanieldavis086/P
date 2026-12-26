#LTF
import tkinter as tk
from Store1 import Store


class Skills:

    def __init__(self):
        self.screen1 = tk.Tk()
        self.screen2 = tk.Tk()
        self.screen3 = tk.Tk()
        self.store = Store()



    def screen1_stuff(self):
        self.screen1.attributes('-fullscreen', True)
        self.screen1.config(bg='#B399DD')
        self.screen1.title('Bapp')
        text_label = tk.Label(self.screen1, text="Hello User, it's Great to See You!", font=("Marker Felt", 38), bg='#B399DD', fg='black')
        button_label = tk.Button(self.screen1, text="Start", font=("Marker Felt", 32), bg="#B399DD", fg='black', activebackground='#B399DD', command=self.ask_email)
        
        button_label.place(x=669, y=500)
        text_label.place(x=492, y=325)
        self.screen1.update()
        self.screen1.mainloop()
        # width of window is 1440
        # width of widget is 456 with font size 38
        # height of window is 900
        # width of button is 102


    def ask_email(self):

        self.screen1.destroy()
        self.screen2.attributes('-fullscreen', True)
        self.screen2.config(bg='#B399DD')
        self.screen2.title("Bap")

        text_label = tk.Label(self.screen2, text="Please, enter your email below:", font=("Marker Felt", 32), bg='#B399DD', fg='black')
        self.screen2.update()
        email_input = tk.Entry(self.screen2, width=24, font=("Marker Felt", 24))

        text_label.place(x=534, y=299)
        email_input.pack(pady=350)
        email_input.lift()
        self.screen2.update()
        self.screen2.mainloop()

        email = email_input.get()
        #same as 111, the method can go in main if its gonna return this
        #^ when u assign a variable to method the variable takes on the return value of the method
        return email

        # text label width at size 32 font is 372
        # window width 1440
        # input label width 202 at width set to 10

    
    def ask_choices(self):

        self.screen2.destroy()
        self.screen3.attributes('-fullscreen', True)
        self.screen3.config(bg='#B399DD')
        self.screen3.title("Ba")

        text_label = tk.Label(self.screen3, text="Please, select which categories you have expenses in:", font=("Marker Felt", 32), bg='#B399DD', fg='black')

        #logic for placing category buttons
        button_state = False
        for i in self.store.get_categories():
            choice_button = tk.Button(self.screen3, text=i, font=("Marker Felt", 32), bg="#B399DD", fg='black', activebackground='#B399DD', command=lambda s=i: on_make_choice(s))
            choice_button.pack(padx=20, pady=40)

        done_button = tk.Button(self.screen3, text='Donezo?', font=("Marker Felt", 32), bg="#B399DD", fg='black', activebackground='#B399DD', command=donezo)

        done_button.pack(pady=300, padx=180)
        text_label.pack(padx=690, pady=40)
        self.screen3.update()
        self.screen3.mainloop()


# i think making this separate class will help with dependencies, if not just make it part of Skills again
# need access to the button to change its color when clicked, so no class

        def on_make_choice(choice):

            #u have to build the entire list here(using append) then store it in variable that will go back to Store class
            #^
            #^
            inputted_choices = []
            not button_state
            if button_state:
                choice_button.config(bg='#4B00A9')
                inputted_choices.append(choice)
                return 'Our Lady of Mt. Carmel, pray for us'
            else:
                try:
                    choice_button.config(bg="#B399DD")
                    inputted_choices.remove(choice)
                    return 'St. Michael the Archangel, pray for us'
                except:
                    pass
            
        def donezo(inputted_choices):
            self.screen3.destroy()
            return inputted_choices