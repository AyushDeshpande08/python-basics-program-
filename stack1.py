class Stack:
    def __init__(self):
        self.items = []

    def is_empty(self):
        return len(self.items) == 0

    def push(self, item):
        "1. Push operation"
        self.items.append(item)
        print(f"Pushed: {item}")

    def pop(self):
        "2. Pop operation"
        if self.is_empty():
            print("Stack Underflow! The stack is empty.")
            return None
        return self.items.pop()

    def display(self):
        "3. Display operation"
        if self.is_empty():
            print("The stack is empty.")
        else:
            print("Stack (Top to Bottom):", self.items[::-1])


# 4. Reverse a String using Stack
def reverse_string(input_str):
    stack = Stack()
    for char in input_str:
        stack.push(char)

    reversed_str = ""
    while not stack.is_empty():
        reversed_str += stack.pop()
        
    return reversed_str


# 5. Reverse a Stack using another Stack
def reverse_stack(original_stack):
    aux_stack = Stack()
    while not original_stack.is_empty():
        aux_stack.push(original_stack.pop())
        
    return aux_stack

if __name__ == "__main__":
    print("--- 1, 2, & 3. Basic Stack Operations (Push, Pop, Display) ---")
    my_stack = Stack()
    my_stack.push(10)
    my_stack.push(20)
    my_stack.push(30)
    my_stack.display()
    
    print(f"Popped element: {my_stack.pop()}")
    my_stack.display()
    
    print("\n--- 4. Reverse String using Stack ---")
    original_string = "Hello World"
    print(f"Original String: {original_string}")
    reversed_result = reverse_string(original_string)
    print(f"Reversed String: {reversed_result}")
    
    print("\n--- 5. Reverse Stack using another Stack ---")
    stack_to_reverse = Stack()
    for num in [1, 2, 3, 4, 5]:
        stack_to_reverse.push(num)
        
    print("Before reversal:")
    stack_to_reverse.display()
    
    reversed_stack = reverse_stack(stack_to_reverse)
    
    print("After reversal (using another stack):")
    reversed_stack.display()