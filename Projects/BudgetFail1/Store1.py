#LTF


class Store:

    categories = ['Food', 'Health', 'Insurance', 'Housing', 'Repairs', 'Education', 'Fitness', 'Misc.']

    def __init__(self):
        self.email = None
        self.expenses = []
        self.choices = []

    @classmethod
    def get_categories(cls):
        return cls.categories   #this is bc categories never changes so it doesnt have to be an instance
    
    def get_expenses(self):
        return self.expenses

    def get_email(self):
        return self.email

    def get_choices(self):
        return self.choices