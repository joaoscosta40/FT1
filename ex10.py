produtos = ["Computador", "Rato", "Teclado"]
precos = {"Computador": 500, "Rato": 20, "Teclado": 40}

print("--- Loja de Informática ---")

posicao = int(input("Posição do produto: "))
print(produtos[posicao])

produto = input("Nome do produto: ")
print("Preço:", precos[produto])

quantidade = int(input("Quantidade: "))
total = precos[produto] * quantidade

pessoas = int(input("Número de pessoas a pagar: "))
print("Cada pessoa paga:", total / pessoas)

ficheiro = open("compras.txt", "r")
print(ficheiro.read())
ficheiro.close()