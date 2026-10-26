# Requires colorama; install with: pip install colorama
import os,datetime


from colorama import Fore, Style, init
from task import Task
from todolist import add_task, complete_task, delete_task, list_tasks

init()

task_list = []


def load_tasks():
	if os.path.exists('tasks.txt'):
		try:
			with open('tasks.txt', "r") as file:
				for line in file:
					title, due_date, completed = line.strip().split(', ')

					if due_date == 'None':
						due_date = None
					else:
						due_date = datetime.datetime.strptime(
							 due_date, "%Y-%m-%d"
						).date()

					completed = completed == 'True'

					task_list.append(
						Task(title, due_date, completed)
						)
			print(Fore.GREEN + 'Tasks loaded.' + Style.RESET_ALL)

		except Exception:
			print(Fore.RED + 'There was a problem loading the task file.' + Style.RESET_ALL)
	else:
		with open('tasks.txt', 'w') as file:
			pass

		print(
			Fore.YELLOW
			+'tasks.txt did not exist, so a new file was created'
			+ Style.RESET_ALL
			)

def save_tasks():
	try:
		with open('tasks.txt', 'w') as file:
			for task in task_list:
				file.write(
					f'{task.title}, {task.due_date}, {task.completed}\n'
					)

		print(Fore.GREEN + 'Task saved.' + Style.RESET_ALL)

	except Exception:
		print(Fore.RED + "There was a problem saving the task file." + Style.RESET_ALL)

load_tasks()

choice = ""

while choice != "Q":

	print(
		Fore.CYAN +
		"\nTO-DO MENU\n"
		"A. Add a new task\n"
		"C. Complete a task\n"
		"D. Delete a task\n"
		"L. List all tasks\n"
		"Q. Quit\n"
		+ Style.RESET_ALL
	)

	choice = input('Enter your choice: ').upper()

	if choice == "A":
		title = input("Enter task title: ")

		due_date = input(
			"Enter due date (YYYY-MM-DD), or press Enter for none "
		)

		if due_date == "":
			due_date = None

		add_task(task_list, title, due_date)

	elif choice == 'C':
		list_tasks(task_list)

		try:
			index = int(input( 'Enter task index to complete: '))
			complete_task(task_list, index)

		except ValueError:
			print(Fore.RED + 'Please enter a valid number.' + Style.RESET_ALL)

	elif choice == "D":
		list_tasks(task_list)

		try:
			index = int(input('Enter task index to delete: '))
			delete_task(task_list, index)

		except ValueError:
			print(Fore.RED + 'Please enter a valid number.' + Style.RESET_ALL)

	elif choice == "L":
		list_tasks(task_list)

	elif choice == "Q":
		save = input('Would you like to save your tasks? (Y/N): ').upper()

		if save == "Y":
			save_tasks()

		print(Fore.YELLOW + "Goodbye." + Style.RESET_ALL)

	else:
		print(Fore.RED + "Invalid option. Please try again." + Style.RESET_ALL)


