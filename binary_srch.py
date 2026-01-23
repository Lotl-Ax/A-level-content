items = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
target_item = input('enter a letter: ').lower()

found = False
start = 0
end = len(items) -1

while start <= end and not found:
    midpoint = (start + end)//2
    if items[midpoint] == target_item:
        found = True

    else:
        if target_item > items[midpoint]:
            start = midpoint + 1
        else:
            end = midpoint - 1


if found == True:
    print(f"Item found at position {midpoint}")
else:
    print('Item not found')