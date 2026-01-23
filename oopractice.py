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

'''
ALT+Z = wrap
simple program to practice OO with inheritance - super- and sub- classing
NB:
* the term class in hierarchy is not class in OO
* may be difficult to identofy common attributes and specialised attributes that distinquish species - but we will try
context:
* biological field of domain-->kingdom-->...species, etc
* for simplicity we will lower levels of hierarchy and use recognisable information
-->
-->
'''
class carcharadon(): # genus level, high level shark

    def __init__(self):
            # attributes for the parent class, applicaable to all children
        self.fins = True
        self.numfins = 7
        self.teeth = 300

    #end def
# methods for the class, appliacble to all children
    def hunt(self):

        print("I can hunt anything")

    #end def

    def swim(self):

        print("I can swim anywhere")

    #end def

#end class

class carcharias(carcharadon):      # specific shark, great white shark

    def __init__(self):
            #specific attributes for the child class
        super().__init__()
        self.humans_eaten = 0
        self.prey_list = []

    #end def
# methods specific to this child class
    def eat_human(self):
        self.humans_eaten += 1
    #end def

    def add_prey(self, prey):
        self.prey_list.append(prey)
    #end def

# polymorphism, this function overrides the parent one
    def hunt(self):
        print("I only eat fat seals")
    #end def

    def habitat(self):
        print('I live in Australias waters')

#end class



# main starts here
# create new instantiation of carcharias
GreatWhiteshark = carcharias()

# list prey of great white shark
whitesharkprey = GreatWhiteshark.prey_list

# print prey list
print(whitesharkprey)

# add rubber dinghy to diet
GreatWhiteshark.add_prey("rubber dinghy")

# check if added
print(GreatWhiteshark.prey_list)

# harry's challenge - print out the super class / parent attributes

print(GreatWhiteshark.fins)
print(GreatWhiteshark.numfins)
print(GreatWhiteshark.teeth)

GreatWhiteshark.hunt()

GreatWhiteshark.add_prey('lost swimmer')
print(GreatWhiteshark.prey_list)

GreatWhiteshark.habitat()
















class Alcohol():
    def __init__(self, n):
        self.carbons = n
        self.hydrogens = 2*n
        self.oxygen = 1

    def oxidation(self):
        print('I can be oxidised')


class TertiaryAlcohol(Alcohol):
    def __init__(self, n):
        super().__init__(n)

    
    def oxidation(self):
        print('I cannot be oxidised')

class SecondaryAlcohol(Alcohol):
    def __init__(self, n):
        super().__init__(n)

    def oxidation(self):
        print('I can only be oxidised to a ketone')

class PrimaryAlcohol(Alcohol):
    def __init__(self, n):
        super().__init__(n)

    def oxidation(self):
        print('I can be oxidised to an aldehyde or a carboxylic acid')

n = 2

alcohol_1 = SecondaryAlcohol(n)
print(alcohol_1.oxidation())

alcohol_2 = TertiaryAlcohol(n)
print(alcohol_2.oxidation())

alcohol_3 = PrimaryAlcohol(n)
print(alcohol_3.oxidation())