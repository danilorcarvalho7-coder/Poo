# class Conta:
#     def __init__(self, titular, saldo):
#         self.titular = titular
#         self.saldo = saldo

#     def depositar(self, valor):
#         self.saldo += valor
#         print("Depósito realizado")

#     def sacar(self, valor):
#         self.saldo -= valor
#         print("Saque realizado")

#     def mostrar_saldo(self):
#         print(f"Saldo atual: R$ {self.saldo:.2f}")


# conta1 = Conta("Maria", 1000)

# print("Titular:", conta1.titular)

# conta1.depositar(500)
# conta1.sacar(200)

# conta1.mostrar_saldo()

# class Produto:
#     def __init__(self, nome, preco):
#         self.nome = nome
#         self.preco = preco

#     def exibir_dados(self):
#         print(f"Produto: {self.nome}")
#         print(f"Preço: R$ {self.preco:.2f}")


# produto1 = Produto("Mouse Gamer", 150)

# produto1.exibir_dados()

# class Aluno:
#     def __init__(self, nome, nota1, nota2):
#         self.nome = nome
#         self.nota1 = nota1
#         self.nota2 = nota2

#     def calcular_media(self):
#         return (self.nota1 + self.nota2) / 2

#     def verificar_situacao(self):
#         media = self.calcular_media()

#         if media >= 7:
#             return "Aprovado"
#         else:
#             return "Reprovado"


# aluno1 = Aluno("Carlos", 8, 6)

# print("Nome:", aluno1.nome)
# print("Média:", aluno1.calcular_media())
# print("Situação:", aluno1.verificar_situacao())