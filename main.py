class Stadion:
    def __init__(self, nom, sigim):
        self.nom = nom
        self.__sigim = sigim

    def get_sigim(self):
        return self.__sigim

    def set_sigim(self, sigim):
        if sigim > 0:
            self.__sigim = sigim
            print("Sig'im yangilandi")
        else:
            print("Noto'g'ri qiymat")


s1 = Stadion("Bunyodkor", 34000)
print(s1.get_sigim())
