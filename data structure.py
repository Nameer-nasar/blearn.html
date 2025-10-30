# stack
#
# stack = []
# stack.append("n")
# stack.append("m")
# stack.append("r")
# print(stack)
# stack.pop()
# print(stack)

#
# from queue import LifoQueue
# stack = LifoQueue(maxsize=3)
# stack.put("n")
# stack.put("m")
# stack.put("r")
# print(stack.get())
# print(stack.qsize())
# print(stack.full())

# queue
#
# queue = []
# queue.append("n")
# queue.append("m")
# queue.append("r")
# print(queue)
# print(queue.pop(0))

# from queue import Queue
#
# queue = Queue(maxsize=3)
# queue.put("n")
# queue.put("m")
# queue.put("r")
# print(queue.get())
# print(queue.qsize())
# print(queue.full())

class node:
    def __init__(self, data=None):
        self.data = data
        self.next = None


class linked_list:
    def __init__(self):
        self.head = node()

    def append(self, data):
        new_node = node(data)
        current = self.head
        while current.next  != None:
            current = current.next
        current.next = new_node

    def length(self):
        current = self.head
        count = 0
        while current.next != None:
            count += 1
            current = current.next
        return count

#     def display(self):
#         demo = []
#         current_node = self.head
#         while current_node.next != None:
#             current_node = current_node.next
#             demo.append(current_node.data)
#         print(demo)
#
#
# my_linkedlist = linked_list()
# my_linkedlist.display()
# print(my_linkedlist.length())
# my_linkedlist.append(1)
# my_linkedlist.append(2)
# print(my_linkedlist.display())
# print(my_linkedlist.length())


# array = [1, 10, 4, 2, 7]
# for i in range(len(array)):
#     for j in range(i + 1):
#         if array[i] > array[j]:
#             temp = array[i]
#             array[i] = array[j]
#             array[j] = temp

# print("sorted array:", end="")
# print(array, end=" ")


def count(n):
    for i in range(n):
        
        return(i)

x=count(9)
print(x)