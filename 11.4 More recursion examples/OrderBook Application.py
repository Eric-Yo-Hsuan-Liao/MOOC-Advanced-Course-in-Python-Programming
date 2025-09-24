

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
        self.programmers = []
        # self.finished_tasks = []
        # self.unfinished_tasks = []

    def add_order(self, description, programmer, workload):
        self.task_list.append(Task(description, programmer, workload))
    
    def all_orders(self):
        return self.task_list
    
    def all_programmers(self):
        new_list = []
        for task in self.task_list:
            new_list.append(task.programmer)
        new_set = list(set(new_list))
        return new_set

    def mark_as_finished(self, id: int):
        ids_list = []
        for task in self.task_list:
            ids_list.append(int(task.unique_id))
        for task in self.task_list:
            if int(id) == int(task.unique_id):
                task.mark_finished()
            elif int(id) not in ids_list:
                print("erroneous input")
                break
            # if id not in ids_list:
            #     raise ValueError('ID not found')
    
    def finished_orders(self):
        finished_tasks = []
        for task in self.task_list:
            if task.finished == True:
                finished_tasks.append(task)
        return finished_tasks
    
    def unfinished_orders(self):
        unfinished_tasks = []
        for task in self.task_list:
            if task.finished == False:
                unfinished_tasks.append(task)
        return unfinished_tasks

    def status_of_programmer(self, programmer: str):
        for task in self.task_list:
            self.programmers.append(task.programmer)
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
            elif programmer not in self.programmers:
                raise ValueError('No such programmer')
        for task in unfinished_list:
            if task.programmer == programmer:
                unfinished += 1
                unfinished_sum += task.workload
            elif programmer not in self.programmers:
                raise ValueError('No such programmer')
        status = (finished, unfinished, finished_sum, unfinished_sum)
        return status


class OrderBookApplication:
    def __init__(self):
        self.__orderbook = OrderBook()
    
    def help(self):
        print('commands:')
        print('0 exit')
        print('1 add order')
        print('2 list finished tasks')
        print('3 list unfinished tasks')
        print('4 mark task as finished')
        print('5 programmers')
        print('6 status of programmer')
    
    def add_order(self):
        description = input("description: ")
        info = input("programmer and workload estimate: ")
        try:
            programmer, workload = info.split(" ")
            workload = int(workload)
            self.__orderbook.add_order(description, programmer, workload)
            print("added!")
        except ValueError:
            print("erroneous input")
            
    
    def finished(self):
        for task in self.__orderbook.task_list:
            if task.finished == True:
                print(task)
        if len(self.__orderbook.finished_orders()) == 0:
            print("no finished tasks")

    def unfinished(self):
        for task in self.__orderbook.task_list:
            if task.finished == False:
                print(task)
        if len(self.__orderbook.unfinished_orders()) == 0:
            print("All tasks complete!")
    
    def mark_finished(self):
        user = input("id: ")
        try:
            user = int(user)
        except:
            print('erroneous input')
            return
        ids = [task.unique_id for task in self.__orderbook.all_orders()]
        print(ids)
        if user not in ids:
            print("erroneous input")
            return
        self.__orderbook.mark_as_finished(user)
        print("marked as finished")

    def all_programmers(self):
        people = self.__orderbook.all_programmers()
        for person in people:
            print(person)
    
    def programmer_status(self):
        name = input("programmer: ")
        if name not in self.__orderbook.all_programmers():
            print("erroneous input")
            return
        else:
            status = self.__orderbook.status_of_programmer(name)
            print(f'tasks: finished {status[0]} not finished {status[1]}, hours: done {status[2]} scheduled {status[3]}')

    def execute(self):
        self.help()
        while True:
            print("")
            command = input('command: ')
            if command == "0":
                break
            elif command == "1":
                self.add_order() 
            elif command == "2":
                self.finished() 
            elif command == "3":
                self.unfinished() 
            elif command == "4":
                self.mark_finished()
            elif command == "5":
                self.all_programmers()
            elif command == "6":
                self.programmer_status()

app = OrderBookApplication()
app.execute()