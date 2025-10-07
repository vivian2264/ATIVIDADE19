# Faça um dicionário com 3 frutas e seus respectivos preços. Depois, peça ao usuário para digitar o nome de uma fruta e exiba o preço correspondente.
frutas = {
   "maçã" : 3.50,
   "banana" : 2.25,
   "laranja" : 1.00
}
fruta_escolhida = input("Digite o nome de uma fruta (maçã, banana, laranja): ")
if fruta_escolhida in frutas:
    print(f"O preço da {fruta_escolhida} é R${frutas[fruta_escolhida]:.2f}")
else:
    print("Fruta não encontrada.")