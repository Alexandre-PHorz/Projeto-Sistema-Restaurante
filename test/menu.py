"""
Isso é para ver depois a logica dentro do banco de dados
e Sua estrutura

"""


import uuid

class Prato():
    _contador = 0
    def __init__(self, nome: str, valor: float, tipo: str, *ingred: str):
        self.id = str(uuid.uuid4())[:8]
        
        self.nome = nome
        self.valor = valor
        self.tipo = tipo
        self.ingreds = ingred

    def __repr__(self):
        return f"{self.nome} (R$ {self.valor:.2f}) - *{self.tipo} - Contem: {', '.join(map(str,self.ingreds))}. ({self.id})"

class Cardapio():
    def __init__(self, *pratos):
        
        self.pratos = pratos

    def __str__(self):
        # Transforma a lista de pratos em uma string com quebras de linha
        # O map(str, ...) garante que o __repr__ de cada prato seja chamado
        return "\n".join(map(str, self.pratos))
    
a = Prato('Frango a Milanesa', 24.99, 'Principal', 'Frango', 'Molho', 'Pimenta')
b = Prato('Arroz', 9.99, 'Acompanhante', 'Arroz', 'Agua')
c = Prato('Constela',28.87,'Carne','Carne de Gado')




m = Cardapio(a, b,c)

print("--- Cardápio do Dia ---")

print(m)

