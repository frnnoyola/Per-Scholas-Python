import datetime
from colorama import Fore, Style
from task import Task

def add_task(task_list, title, due_date=None):
	try:
		if due_date is not None:
			due_date = datetime.datetime.strptime(
				 due_date, "%Y-%m-%d"
				 ).date()


		new_task = Task(title, due_date)
		task_list.append(new_task)
		print('Task added.')

	except ValueError:
		print("Invalid date. Please use YYYY-MM-DD.")

def complete_task(task_list, index):
	try:
		task_list[index].completed = True
		print('Task completed.')

	except IndexError:
		print('Invalid task index.')

def delete_task(task_list, index):
	try:
		task_list.pop(index)
		print('Task deleted.')

	except IndexError:
		print("Invalid task index.")

def list_tasks(task_list):
	today = datetime.date.today()

	for index, task in enumerate(task_list):
		status = "[X]" if task.completed else "[-]"

		if task.due_date is not None:
			due = task.due_date
		else:
			due = "No due date"

		if task.completed:
			print(
				Fore.GREEN + 
				f'{index} {status} {task.title} - {due}' 
				+ Style.RESET_ALL
				)

		elif (
			task.due_date is not None
			and task.due_date < today
			and not task.completed
		):
			print(
				Fore.RED + 
				f'{index} {status} {task.title} - {due} - OVERDUE'
				+ Style.RESET_ALL
				)
		else:
			print(
				f'{index} {status} {task.title} - {due}'
				)




