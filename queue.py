class Queue:
    def __init__(self):
        self.items = []

    def is_empty(self):
        return len(self.items) == 0

    def enqueue(self, item):
        "1. Enqueue operation"
        self.items.append(item)
        print(f"Enqueued: {item}")

    def dequeue(self):
        "2. Dequeue operation"
        if self.is_empty():
            print("Queue Underflow! The queue is empty.")
            return None
        return self.items.pop(0)

    def display(self):
        "3. Display operation"
        if self.is_empty():
            print("The queue is empty.")
        else:
            print("Queue (Front to Rear):", self.items)


# 4. Reverse the queue using a stack
def reverse_queue(q):
    stack = []
    
    # Step 1: Dequeue all elements 
    while not q.is_empty():
        stack.append(q.dequeue())
        
    # Step 2: Pop all elements from the stack and enqueue them back into the queue
    while len(stack) > 0:
        q.enqueue(stack.pop())


# 5. Merge two queues into one
def merge_queues(q1, q2):
    merged_queue = Queue()

    for item in q1.items:
        merged_queue.enqueue(item)
    for item in q2.items:
        merged_queue.enqueue(item)
        
    return merged_queue


# 6. Check if two queues are identical
def are_identical(q1, q2):
    if len(q1.items) != len(q2.items):
        return False
    return q1.items == q2.items
if __name__ == "__main__":
    print(" 1, 2, & 3. Basic Queue Operations (Enqueue, Dequeue, Display)")
    q1 = Queue()
    q1.enqueue(10)
    q1.enqueue(20)
    q1.enqueue(30)
    q1.display()
    
    print(f"Dequeued element: {q1.dequeue()}")
    q1.display()
    
    print("\n 4. Reverse Queue using a Stack")
    print("Before reversal:")
    q1.display()
    reverse_queue(q1)
    print("After reversal:")
    q1.display()
    
    print("\n 5. Merge Two Queues")
    queue_a = Queue()
    queue_a.enqueue(1)
    queue_a.enqueue(2)
    
    queue_b = Queue()
    queue_b.enqueue(3)
    queue_b.enqueue(4)
    
    print("Queue A:")
    queue_a.display()
    print("Queue B:")
    queue_b.display()
    
    merged = merge_queues(queue_a, queue_b)
    print("Merged Queue:")
    merged.display()
    
    print("\n 6. Check if Two Queues are Identical")
    q_test1 = Queue()
    q_test1.enqueue(100)
    q_test1.enqueue(200)
    
    q_test2 = Queue()
    q_test2.enqueue(100)
    q_test2.enqueue(200)
    
    q_test3 = Queue()
    q_test3.enqueue(200)
    q_test3.enqueue(100)
    
    print("q_test1 and q_test2 identical?", are_identical(q_test1, q_test2))
    print("q_test1 and q_test3 identical?", are_identical(q_test1, q_test3))