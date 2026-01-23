'''  
(probs post incr)

requiremetnns:
    ticket stack (array)
    top pointer
    max size 
'''
# crearing the taicket stack calss
class TicketStack():
    def __init__ (self):
        super(TicketStack, self).__init__()
        # setting the initial attributes
        self.max_size = 10
        self.top_pointer = 0
        self.tickets = [None]*self.max_size



    def push(self, ticket):     # function to add ticket to the stack
        if self.top_pointer == self.max_size + 1:   # checking if the stack is full (working with post incrementing so a full stack will have a pointer at 11)
            return False
        else:   # next part occurs if stack has room
            self.tickets[self.top_pointer] = ticket     # adding the ticket to the position indicated by the pointer
            self.top_pointer += 1   # incrementing the pointer
            return True
        

    def pop(self):      #  function to remove the last added ticket from the satakc
        if self.top_pointer == 0:   # chekcing if hte stack is empty (cant delete item form an empty stack)
            return False
        else:   # if the stack has items
            self.top_pointer -= 1   # pointer decremented to point to last ticket
            self.tickets[self.top_pointer] = None   # deleting the ticket (setting to None)
            return True

    def peek(self):     #  funtion to look at the most recent ticket
        print(self.tickets[self.top_pointer-1])  

    def display(self):  #  function to display all ticket in LIFO order
        self.pointer = self.top_pointer     # new variable for poointr, other wise top_pointer will be changed and other function wont work properly 
        while self.pointer > 0:     # will loop while htere are still items in the list
            self.pointer -= 1   # decrementing pointer (post incr)
            print(self.tickets[self.pointer]) # printing ticket
        print('\n')     # spacer after print statements to make testing easier


stack = TicketStack()   # creatintg new instance of the TicketStack
stack.push('AB123-09:15')   # adding to tickets to the stavk
stack.push('AB123-09:17')
stack.push('AB123-09:23')
stack.push('AB123-09:32')
stack.push('AB123-09:45')
stack.push('AB123-09:56')
stack.display() #showing the new tickets
stack.pop()
stack.display()
stack.pop()
stack.pop()
stack.display()
stack.peek()
stack.display()