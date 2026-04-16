class Person(object):
    def __init__(self, name, id_number):
        self.name=name
        self.id_number=id_number

    def display(self):
        print(self.name)
        print(self.id_number)

class employee(Person):
    def __init__(self, name, id_number,salary,post):
        self.salary=salary
        self.post=post

        Person.__init__(self,name,id_number)

jake=employee('jake', 5326538942, 520, 'ceo company')
jake.display()
