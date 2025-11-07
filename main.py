class Parent:
    def say_hello(self):
        print("Salom, men Parent klassiman.")

class Child(Parent):
    def say_hello(self):
        super().say_hello()
        print("Salom, men Child klassiman.")

child = Child()
child.say_hello()
