

class Task:
    id = 0
    def __init__(self, description: str, programmer: str, workload: int):
        self.description = description
        self.programmer = programmer
        self.workload = workload
        self.finished = False
        self.finish_check = 'NOT FINISHED'
        Task.id += 1
        self.unique_id = Task.id
    
    def is_finished(self):
        return self.finished

    def mark_finished(self):
        self.finish_check = 'FINISHED'
        self.finished = True
    
    def __str__(self):
        return f'{self.unique_id}: {self.description} ({self.workload} hours), programmer {self.programmer} {self.finish_check}'


class OrderBook:
    def __init__(self):
        self.task_list = []

    def add_order(self, description, programmer, workload):
        self.task_list.append(Task(description, programmer, workload))
    
    def all_orders(self):
        return self.task_list
    
    def programmers(self):
        new_list = []
        for task in self.task_list:
            new_list.append(task.programmer)
        new_set = list(set(new_list))
        return new_set

    def mark_finished(self, id: int):
        ids_list = []
        for task in self.task_list:
            ids_list.append(task.unique_id)
        for task in self.task_list:
            if id == task.unique_id:
                task.mark_finished()
            if id not in ids_list:
                raise ValueError('ID not found')
    
    def finished_orders(self):
        finished_tasks = []
        for task in self.task_list:
            if task.finished == True:
                finished_tasks.append(task)
    
    def unfinished_orders(self):
        unfinished_tasks = []
        for task in self.task_list:
            if task.finished == False:
                unfinished_tasks.append(task)

    def status_of_programmer(self, programmer: str):
        programmers = []
        for task in self.task_list:
            programmers.append(task.programmer)
        finished_list = []
        unfinished_list = []
        for task in self.task_list:
            if task.finished == True:
                finished_list.append(task)
        for task in self.task_list:
            if task.finished == False:
                unfinished_list.append(task)
        finished = 0
        finished_sum = 0
        unfinished = 0
        unfinished_sum = 0
        for task in finished_list:
            if task.programmer == programmer:
                finished += 1
                finished_sum += task.workload
            elif programmer not in programmers:
                raise ValueError('No such programmer')
        for task in unfinished_list:
            if task.programmer == programmer:
                unfinished += 1
                unfinished_sum += task.workload
            elif programmer not in programmers:
                raise ValueError('No such programmer')
        status = (finished, unfinished, finished_sum, unfinished_sum)
        return status

orders = OrderBook()
orders.add_order("program webstore", "Adele", 10)
orders.add_order("program mobile app for workload accounting", "Adele", 25)
orders.add_order("program app for practising mathematics", "Adele", 100)
orders.add_order("program the next facebook", "Eric", 1000)

orders.mark_finished(1)
orders.mark_finished(2)

status = orders.status_of_programmer("Adele")
print(status)