student_names = [[None] * 10 ] *10



def hash_name(name):

    hash_total = 0
    for char in name:
        hash_total += ord(char)
    #end for

    # mod for position
    hash_position = hash_total % len(student_names) 

    overflow = 0

    placed = False
    while (not placed) and overflow < 10:
        
        # check if space occupied
        if student_names[hash_position][overflow] == None:
            placed = True
            print(f'Added to position {hash_position}, overflow {overflow}')
        else: 

            print(f"Position {hash_position},{overflow} already occupied")

            overflow += 1

        #end if 

    #end while

    return hash_position, overflow

#end def

# main here

def main():

    exit = False
    while not exit:

        name = input("First Name: ").lower().strip()
        if name == "":
            print("Try again")
        else:
            hash_position, column = hash_name(name)
            #print(hash_position, rehashes)

            if student_names[hash_position][column] == None:
                student_names[hash_position][column] = name
            else:

                exit = True

            #endif
        #endif

    #end while
    print(student_names)



if __name__ == "__main__":
    main()