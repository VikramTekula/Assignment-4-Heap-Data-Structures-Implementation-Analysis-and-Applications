"""
Assignment 4:
Priority Queue Implementation Using Binary Heap

Application:
Task Scheduling Simulation
"""


class Task:


    def __init__(
        self,
        task_id,
        priority,
        arrival_time,
        deadline
    ):

        self.task_id=task_id

        self.priority=priority

        self.arrival_time=arrival_time

        self.deadline=deadline



    def __str__(self):

        return (

            f"Task ID:{self.task_id}, "

            f"Priority:{self.priority}, "

            f"Arrival:{self.arrival_time}, "

            f"Deadline:{self.deadline}"

        )





class PriorityQueue:


    def __init__(self):

        self.heap=[]



    def parent(self,i):

        return (i-1)//2



    def left(self,i):

        return 2*i+1



    def right(self,i):

        return 2*i+2



    # Insert operation O(log n)

    def insert(self,task):


        self.heap.append(task)


        index=len(self.heap)-1


        while index>0 and self.heap[
            self.parent(index)
        ].priority < self.heap[index].priority:


            parent=self.parent(index)


            self.heap[parent],self.heap[index]=(
                self.heap[index],
                self.heap[parent]
            )


            index=parent





    # Extract maximum priority task

    # O(log n)

    def extract_max(self):


        if self.is_empty():

            return None



        maximum=self.heap[0]


        last=self.heap.pop()



        if self.heap:

            self.heap[0]=last


            self.heapify_down(0)



        return maximum




    def heapify_down(self,index):


        largest=index


        left=self.left(index)

        right=self.right(index)



        if (
            left<len(self.heap)
            and
            self.heap[left].priority >
            self.heap[largest].priority
        ):

            largest=left



        if (
            right<len(self.heap)
            and
            self.heap[right].priority >
            self.heap[largest].priority
        ):

            largest=right



        if largest!=index:


            self.heap[index],self.heap[largest]=(
                self.heap[largest],
                self.heap[index]
            )


            self.heapify_down(largest)




    # Increase priority O(log n)

    def increase_key(
        self,
        task_id,
        new_priority
    ):


        for task in self.heap:


            if task.task_id==task_id:


                task.priority=new_priority


                index=self.heap.index(task)



                while (
                    index>0 and
                    self.heap[
                        self.parent(index)
                    ].priority <
                    self.heap[index].priority
                ):


                    parent=self.parent(index)


                    self.heap[parent],self.heap[index]=(
                        self.heap[index],
                        self.heap[parent]
                    )


                    index=parent


                return True


        return False




    def is_empty(self):

        return len(self.heap)==0





# =====================================================
# TASK SCHEDULER SIMULATION
# =====================================================


scheduler=PriorityQueue()



tasks=[

Task(
"Task-A",
5,
1,
10
),

Task(
"Task-B",
10,
2,
5
),

Task(
"Task-C",
3,
3,
15
),

Task(
"Task-D",
8,
4,
12
)

]



for task in tasks:

    scheduler.insert(task)



print(
    "Executing tasks based on priority:"
)



while not scheduler.is_empty():

    task=scheduler.extract_max()

    print(task)



print(
    "\nIncreasing priority of Task-C"
)


scheduler.insert(
    Task(
        "Task-C",
        3,
        5,
        20
    )
)


scheduler.increase_key(
    "Task-C",
    12
)


print(
    scheduler.extract_max()
)
