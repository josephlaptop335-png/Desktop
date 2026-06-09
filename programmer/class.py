
class member:
    not_allowed_names = ['shit','hell','fuck']
    user_num = 0   

    @classmethod
    def get_user_count(cls):
        return f"We have in the system {cls.user_num} users"
    
    @staticmethod
    def say_hello():
        return "Hello! from static method"
    
    def __init__(self, fname, mname,lname,gender):
        self.fname = fname
        self.mname = mname
        self.lname = lname
        self.gender = gender

        member.user_num += 1
    @property
    def full_name(self):
        if self.fname in self.not_allowed_names or self.mname in self.not_allowed_names or self.lname in self.not_allowed_names:
            raise Exception("name not allowed")
        else:
            return f'{self.fname} {self.mname} {self.lname}'
        
    def name_with_title(self):
        if self.gender == "male":
            return f'Hello Mr. {self.fname}'
        elif self.gender == "female":
            return f'Hello Mrs. {self.fname}'
        else:
            raise ValueError("gender must be either 'male' or 'female'")

    def all_info(self):
        return f'{self.name_with_title()}, your full name is: {self.full_name()}'
    
    def delete_user(self):
        member.user_num -= 1
        return f"user {self.fname} deleted"
    
member1 = member("joseph", "isaac", "maawd", "male")
member2 = member("beshoy", "george", "samir", "male")
member3 = member("abanoub", "george", "twfek", "female")
member4 = member("shit", "john", "doe", "male")

class admin(member):
    def __init__(self, fname, m_name, l_name, gender, admin_level):
        super().__init__(fname, m_name, l_name, gender)
        self.admin_level = admin_level
admin1 = admin("mona", "ali", "salah", "female", 1)

class superadmin(admin):
    def __init__(self, f_name, m_name, l_name, gender, admin_level, super_admin_level):
        super().__init__(f_name, m_name, l_name, gender, admin_level)
        self.super_admin_level = super_admin_level
superadmin1 = superadmin("sara", "mohamed", "ahmed", "female", 1, 1)



class A:
    def do_something(self):
        print("Doing something in class A")
        raise NotImplementedError("This method should be implemented by subclasses") 
class B:
    def do_something(self):
        print("Doing something in class B")
class C:
    def do_something(self):
        print("Doing something in class C")               

test = C()
test.do_something()



from abc import ABCMeta, abstractmethod

class Programming(metaclass=ABCMeta):

  @abstractmethod
  def has_oop(self):

    pass

  @abstractmethod
  def has_name(self):

    pass

class Python(Programming):

  def has_oop(self):

    return "Yes"

class Pascal(Programming):

  @abstractmethod
  def has_oop(self):

    return "No"

  def has_name(self):

    return "Pascal"

one = Pascal()

print(one.has_oop())

