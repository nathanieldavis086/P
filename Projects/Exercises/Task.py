#LTF
#GiG

import sqlite3

class TaskDAL:
    def __init__(self, db_name="todo.db"):
        """
        Initialize the database connection and create the tasks table if it doesn't exist.
        """
        self.connection = sqlite3.connect(db_name)
        self._create_table()

    def _create_table(self):
        """
        Creates the tasks table to store task data if it doesn't already exist.
        """
        cursor = self.connection.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                priority TEXT NOT NULL CHECK(priority IN ('High', 'Medium', 'Low')),
                completed INTEGER NOT NULL DEFAULT 0
            )
        ''')
        self.connection.commit()

    def add_task(self, name, priority):
        """
        Adds a new task to the database.
        """
        try:
            cursor = self.connection.cursor()
            cursor.execute("INSERT INTO tasks (name, priority) VALUES (?, ?)", (name, priority))
            self.connection.commit()
        except sqlite3.Error as e:
            raise Exception(f"Database: {e}")

    def get_all_tasks(self):
        """
        Retrieves all tasks from the database.
        """
        cursor = self.connection.cursor()
        cursor.execute("SELECT id, name, priority, completed FROM tasks")
        return cursor.fetchall()

    def mark_task_completed(self, task_id):
        """
        Marks a specific task as completed based on its ID.
        """
        cursor = self.connection.cursor()
        cursor.execute("UPDATE tasks SET completed = 1 WHERE id = ?", (task_id,))
        self.connection.commit()



class TaskBLL:

    def __init__(self, dal):
        self.dal = dal

    def add_task(self, name, priority):
        priorities = ['High', 'Medium', 'Low']
        if not name or not isinstance(name, str):
            raise ValueError("Name must be a proper name")
        if not priority or not isinstance(priority, str) or not priority in priorities:
            raise ValueError('Priority must be either High, Medium, or Low')
        self.dal.add_task(name, priority)

    def get_all_tasks(self):
        return self.dal.get_all_tasks()
    
    def mark_task_completed(self, task_id):
        if not task_id or not isinstance(task_id, int):
            raise ValueError("Task ID must be an integer number")
        return self.dal.mark_task_completed(task_id)
    


class TaskApp:

    def __init__(self, bll):
        self.bll = bll

    def display_menu(self):
        print('1: Add task')
        print('2: Show all tasks')
        print('3: Mark a task complete')
        print('4: Exit')

    def run(self):
        while True:
            self.display_menu()
            choice = str(input('Enter your choice: ').strip())4
            if choice == '1':
                self.add_task()
            elif choice == '2':
                self.view_all_tasks()
            elif choice == '3':
                self.mark_task_complete()
            elif choice == '4':
                print("Flip side fn")
                break
            else:
                print("Invalid choice, try again: ")


    def add_task(self):
        name = input('Enter task name: ')
        priority = input('Choose task priority out of High, Medium, or Low: ')
        try:
            self.bll.add_task(name, priority)
            print('Task added!')
        except ValueError as e:
            print(f'Error: {e}')


    def view_all_tasks(self):

        print('Tasks:')
        for task in self.bll.get_all_tasks():
            print(f"{task[0]}. [{'X' if task[3] else ' '}] {task[1]} ({task[2]})")  #ask what this is
        

    def mark_task_complete(self, task_id):

        input('Enter the ID of the finished task')
        try:
            task_id = int(task_id)
            self.bll.mark_task_completed(task_id)
            print(f'Task ID {task_id} marked complete')
        except ValueError as e:
            print(f'Error: {e}')

if __name__ == '__main__':
    dal = TaskDAL()
    bll = TaskBLL(dal)
    app = TaskApp(bll)
    app.run()