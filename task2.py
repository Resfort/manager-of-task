
def completed_tasks(todo_list):
    for item in todo_list:
        if item['completed'] == True:
            print(item['task'])
todo_list = [
    {'task': 'Изучить Python', 'completed': True},
    {'task': 'Залить код на GitHub', 'completed': False}
]
work_tasks = [
    {'task': 'Написать отчет', 'completed': False},
    {'task': 'Созвониться с командой', 'completed': True}
]
completed_tasks(work_tasks)
completed_tasks(todo_list)
