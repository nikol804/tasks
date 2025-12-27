from task_11 import Dessert

class JellyBean(Dessert):
    def __init__(self, name=None, calories=None, flavor=None):
        super().__init__(name, calories)
        self.flavor = flavor

    def get_flavor(self):
        return self.flavor

    def set_flavor(self, flavor):
        self.flavor = flavor

    def is_delicious(self):
        if self.flavor == "black licorice":
            return False
        else:
            return True

if __name__ == "__main__":
    jb1 = JellyBean()
    print("JellyBean 1 - name:", jb1.get_name(), "calories:", jb1.get_calories(), "flavor:", jb1.get_flavor())
    print("Is healthy:", jb1.is_healthy())
    print("Is delicious:", jb1.is_delicious())

    jb2 = JellyBean("Jelly Bean", 100, "strawberry")
    print("\nJellyBean 2 - name:", jb2.get_name(), "calories:", jb2.get_calories(), "flavor:", jb2.get_flavor())
    print("Is healthy:", jb2.is_healthy())
    print("Is delicious:", jb2.is_delicious())

    jb3 = JellyBean("Black Jelly Bean", 150, "black licorice")
    print("\nJellyBean 3 - name:", jb3.get_name(), "calories:", jb3.get_calories(), "flavor:", jb3.get_flavor())
    print("Is healthy:", jb3.is_healthy())
    print("Is delicious:", jb3.is_delicious())

    jb1.set_name("Green Jelly")
    jb1.set_calories(80)
    jb1.set_flavor("apple")
    print("\nAfter setting - JellyBean 1 - name:", jb1.get_name(), "calories:", jb1.get_calories(), "flavor:", jb1.get_flavor())
    print("Is healthy:", jb1.is_healthy())
    print("Is delicious:", jb1.is_delicious())
