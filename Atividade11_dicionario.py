# Atividade 11 - Dicionário em Python

aluno1 = {"nome": "Thiago", "idade": 20, "curso": "Engenharia de Software"}
aluno2 = {"nome": "Carla", "idade": 19, "curso": "Sistemas de Informação"}

print("Dicionário original:", aluno1)
print("Nome do aluno1:", aluno1["nome"])
print("Curso do aluno2:", aluno2["curso"])

# Consulta
print("\nget():", aluno1.get("nome"))
print("get() com chave inexistente:", aluno1.get("email", "Não cadastrado"))
print("keys():", aluno1.keys())
print("values():", aluno1.values())
print("items():", aluno1.items())

# Percorrendo o dicionário
print("\nDados do aluno1:")
for chave, valor in aluno1.items():
    print(f"  {chave}: {valor}")

# Atualização
aluno1.update({"idade": 21, "semestre": 2})
print("\nupdate():", aluno1)

# setdefault (só adiciona se a chave não existir)
aluno1.setdefault("turno", "Noturno")
print("setdefault():", aluno1)

# pop (remove pela chave)
aluno1.pop("semestre")
print("pop():", aluno1)

# popitem (remove o último par inserido)
aluno1.popitem()
print("popitem():", aluno1)

# copy
copia_aluno = aluno1.copy()
print("copy():", copia_aluno)

# fromkeys
novo_aluno = dict.fromkeys(["nome", "idade", "curso"], "Não informado")
print("fromkeys():", novo_aluno)

# clear
novo_aluno.clear()
print("clear():", novo_aluno)
