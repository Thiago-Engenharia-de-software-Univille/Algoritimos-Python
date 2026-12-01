# Atividade 10 - Modularização (função com retorno)


def calcular_media(nota1, nota2, nota3):
    """Recebe três notas e retorna a média."""
    return (nota1 + nota2 + nota3) / 3


def verificar_situacao(media):
    """Recebe a média e retorna a situação do aluno."""
    if media >= 7:
        return "Aprovado"
    elif media >= 5:
        return "Em exame"
    else:
        return "Reprovado"


nota1 = float(input("Digite o valor da primeira nota: "))
nota2 = float(input("Digite o valor da segunda nota: "))
nota3 = float(input("Digite o valor da terceira nota: "))

media = calcular_media(nota1, nota2, nota3)
situacao = verificar_situacao(media)

print(f"Média: {media:.2f}")
print(f"Situação: {situacao}")
