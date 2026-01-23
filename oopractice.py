'''
=========Object Orientation==========
Inheritance:
    eg. class Animal():
        class Tiger(Animal):
        inherits the methods and attributes of the parent class
Object vs Class:
    instantiation of a class and the blueprint 
    - creates an instance of an objects

Constructor:
    method run when a class is instanciated
    eg:
        class Animal():
            def __init__(self, a, b):
                self.a = a
                self.b = b

        zebra = Animal(a,b)

    Parent(superclass), Child(subclass)
                ------> specialsition
                <------ generalisation
        super().__init__() calling the parrent class constructor

Private vs Public:
    methods and attributes
    private - can only be accessed by specific methods (getters and setters)
    public - can be accessed by anything

Polymorphism:
    multiple shapes, can change the class behaviour

Encapsulation:
    restricting direct access to prevent accidental modification

''' 

