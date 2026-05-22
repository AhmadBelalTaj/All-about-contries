class India():

    def capital(self):
        print("New Dehli is the capital of india.")

    def language(self):
        print("Hindi is the most widely spooken language of india.")

    def type(self):
        print("India is a developing country.")


class USA():

    def capital(self):
        print("Washington is the capital of USA.")

    def language(self):
        print("English is the primary language of USA.")

    def type(self):
        print("USA is a developing country.")

obj_ind = India()
obj_usa = USA()

for country in (obj_ind, obj_usa):
    country.capital()
    country.language()
    country.type()
    