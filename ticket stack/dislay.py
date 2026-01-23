'''
print tickets in stack order, otp to bottom
pointer - 1 print
until pointer = 0'''



def display(top_pointer, tickets):
    reverse_stack = []
    while top_pointer > 0:
        top_pointer -= 1
        ticket = tickets[top_pointer]
        reverse_stack.append(ticket)

    print(reverse_stack)

tickets = ['1.AB123-09:15', '2.AB123-909:23', '3.AB123-09:34', '4.AB123-09:56', None, None, None, None, None, None]
top_pointer = 4

display(top_pointer, tickets)



    