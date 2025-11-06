#immutable objects

def change_val(item):
    print(f'og val for chaneg item: {item}')
    object_id = id(item)
    print(f'Object id for change val: {object_id}')

    item = 'cat'
    print(f'new item for change val: {item}')
    object_id = id(item)
    print(f'New id for change val: {object_id}')


word = 'AMAZINGGGG'
print(f'original value: {word}')
object_id = id(word)
print(f'orginal id: {object_id}')

change_val(word)
print(f'val in main post change val: {word}')
id = id(word)
print(f'Id in main post change val: {id}')
