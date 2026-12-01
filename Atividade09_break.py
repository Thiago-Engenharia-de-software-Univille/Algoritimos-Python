# Atividade 9 - Instrução de repetição (break)
# BREAK: interrompe imediatamente a estrutura de repetição.

print("--- BREAK com for ---")
# Percorre os números de 1 a 10, mas para quando encontrar o 6
for numero in range(1, 11):
    if numero == 6:
        print("Encontrou o 6, saindo do laço!")
        break
    print(numero)  # 1 2 3 4 5

print("\n--- BREAK com while ---")
# Soma os números digitados até o usuário digitar 0
soma = 0
while True:
    valor = int(input("Digite um número (0 para sair): "))
    if valor == 0:
        break
    soma += valor

print(f"Soma dos números digitados: {soma}")
