#LTF
from Store1 import Store
from Graphics1 import Skills
import smtplib
import dns.resolver
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart



class Manage:   #this class is to handle the expenses and categories stuff, email and timing are separate

    def __init__(self):
        self.graphics = Skills()
        self.store = Store()


    def add_expenses(self, expense):    #have to build the dictionary of the expense in skills then pass it here
        #add to the expenses list here
        self.store.expenses.append(expense)
        return self.store.expenses         


    def set_email(self, input):
        valid = None
        try:
            domain = input.split('@')[-1]
            dns.resolver.resolve(domain, 'MX')
            valid = True
        except ValueError:
            valid = False
        
        if valid:
            self.store.email = input
        else:


        


class Email:

    def __init__(self):
        self.store = Store()

         

    def send_email(self):
        sender_email = 'nathanieldavis086@gmail.com'
        recipient_email = self.store.get_email()
        password = 'what?'

        subject = "Who's Your Favorite App?"


        #finish the rest of the expenses tuple logic then get to this itll be easier
        content = f'''
Hello {recipient_email},
    Here's a breakdown of your expenses this past month:
        '''