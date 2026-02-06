'''  
(probs post incr)

requiremetnns:
    ticket stack (array)
    top pointer
    max size 
'''
# validation? never heard of it, who needs it?
# array? nahhhhh

# crearing the taicket stack calss
class TicketStack():
    def __init__ (self):
        # setting the initial attributes
        self.max_size = 10
        self.top_pointer = 0
        self.tickets = [None]*self.max_size

    #enddef

    def push(self, ticket_number,  time):     # function to add ticket to the stack
        if self.top_pointer == self.max_size + 1:   # checking if the stack is full (working with post incrementing so a full stack will have a pointer at 11)
            return False
        else:   # next part occurs if stack has room
            ticket = ticket_number + '-' + time
            self.tickets[self.top_pointer] = ticket     # adding the ticket to the position indicated by the pointer
            self.top_pointer += 1   # incrementing the pointer
            return True
        #endif
    #enddef
        

    def pop(self):      #  function to remove the last added ticket from the satakc
        if self.top_pointer == 0:   # chekcing if hte stack is empty (cant delete item form an empty stack)
            return False
        else:   # if the stack has items
            self.top_pointer -= 1   # pointer decremented to point to last ticket
            ticket = self.tickets[self.top_pointer]
            print(f'Cancelled: {ticket}')
            ticket = None   # deleting the ticket (setting to None)
            return True
        #endif
    #enddef


    def peek(self):     #  funtion to look at the most recent ticket
        ticket = self.tickets[self.top_pointer-1]
        print(f'Last ticket: {ticket}')  
    #enddef


    def display(self):  #  function to display all ticket in LIFO order
        pointer = self.top_pointer     # new variable for poointr, other wise top_pointer will be changed and other function wont work properly 
        ticket = self.tickets[pointer]
        recent_tickets = []
        i = 1
        while pointer > 0:     # will loop while htere are still items in the list
            pointer -= 1   # decrementing pointer (post incr)
            ticket = self.tickets[pointer]
            recent_tickets.append(f'{i}. {ticket}')
            i += 1

        print(f'Recent Tickets: {recent_tickets} ')

        #endwhile
    #enddef

#endclass

stack = TicketStack()  
stack.push("AB123", "09:15")
stack.push("AB124", "09:18")
stack.push("AB125", "09:22")
stack.push("AB126", "09:30")
stack.push("AB127", "09:45")
stack.display()
last = stack.peek()
cancelled = stack.pop()
stack.display()