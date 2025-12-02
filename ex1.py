class Animal:
    def parler(self):
        raise NotImplementedError("Cette méthode doit être redéfinie par la sous-classe")

class Chien(Animal):
    def parler(self):
        return "Ouaf !"

class Chat(Animal):
    def parler(self):
        return "Miaou !"


class Vache(Animal):
    def parler(self):
        return "Meuh !"


class Robot:
    def parler(self):
        return "Bip Bop... Initialisation."


def faire_parler(entite):
    print(f"{type(entite).__name__} dit : {entite.parler()}")


if __name__ == '__main__':
    population = [
        Chien(),
        Chat(),
        Vache(),  
        Robot()   
    ]

    print("--- Concert de bruits ---")
    for entite in population:
        faire_parler(entite)