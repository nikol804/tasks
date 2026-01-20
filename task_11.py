class Dessert:
    def __init__(self, name=None, calories=None):
        self.name = name
        self.calories = calories

    def get_name(self):
        return self.name

    def get_calories(self):
        return self.calories

    def set_name(self, name):
        self.name = name

    def set_calories(self, calories):
        self.calories = calories

    def is_healthy(self):
        if self.calories is None:
            return False
        try:
            return int(self.calories) < 200
        except (ValueError, TypeError):
            return False

    def is_delicious(self):
        return True

if __name__ == "__main__":
    dessert1 = Dessert()
    print("Dessert 1 - name:", dessert1.get_name(), "calories:", dessert1.get_calories())
    print("Is healthy:", dessert1.is_healthy())
    print("Is delicious:", dessert1.is_delicious())

    dessert2 = Dessert("Cake", 300)
    print("\nDessert 2 - name:", dessert2.get_name(), "calories:", dessert2.get_calories())
    print("Is healthy:", dessert2.is_healthy())
    print("Is delicious:", dessert2.is_delicious())

    dessert3 = Dessert("Fruit Salad", 150)
    print("\nDessert 3 - name:", dessert3.get_name(), "calories:", dessert3.get_calories())
    print("Is healthy:", dessert3.is_healthy())
    print("Is delicious:", dessert3.is_delicious())

    dessert1.set_name("Ice Cream")
    dessert1.set_calories(250)
    print("\nAfter setting - Dessert 1 - name:", dessert1.get_name(), "calories:", dessert1.get_calories())
    print("Is healthy:", dessert1.is_healthy())
