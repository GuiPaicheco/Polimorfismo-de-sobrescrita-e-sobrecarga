from abc import ABC, abstractmethod

class Alimento(ABC):
    def __init__(self, nome):
        self.nome = nome

    @abstractmethod
    def preparar(self):
        pass

class Fruta(Alimento):
    def preparar(self):
        print(f"{self.nome}: lavar e consumir in natura.")

    def servir(self, quantidade=None):
        if quantidade is None:
            print(f"Servindo uma {self.nome}.")
        else:
            print(f"Servindo {quantidade} unidades de {self.nome}.")

class Carne(Alimento):
    def preparar(self):
        print(f"{self.nome}: temperar e grelhar.")

    def servir(self, quantidade=None):
        if quantidade is None:
            print(f"Servindo um pedaço de {self.nome}.")
        else:
            print(f"Servindo {quantidade} pedaços de {self.nome}.")

class Massa(Alimento):
    def preparar(self):
        print(f"{self.nome}: cozinhar em água fervente.")

    def servir(self, quantidade=None):
        if quantidade is None:
            print(f"Servindo um prato de {self.nome}.")
        else:
            print(f"Servindo {quantidade} pratos de {self.nome}.")

class Sobremesa(Alimento):
    def preparar(self):
        print(f"{self.nome}: manter refrigerada antes de servir.")

    def servir(self, quantidade=None):
        if quantidade is None:
            print(f"Servindo uma porção de {self.nome}.")
        else:
            print(f"Servindo {quantidade} porções de {self.nome}.")

alimentos = [
    Fruta("Maçã"),
    Carne("Frango"),
    Massa("Macarrão"),
    Sobremesa("Pudim")
]

print("=== Preparação dos alimentos ===")

for alimento in alimentos:
    alimento.preparar()

print("\n=== Serviço ===")

fruta = Fruta("Banana")
fruta.servir()
fruta.servir(3)

carne = Carne("Picanha")
carne.servir()
carne.servir(2)

massa = Massa("Lasanha")
massa.servir()
massa.servir(5)

sobremesa = Sobremesa("Sorvete")
sobremesa.servir()
sobremesa.servir(4)
