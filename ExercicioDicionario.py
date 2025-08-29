# 1) Crie um dicionário simples
aluno = {"nome": "Ana", "idade": 20, "nota": 8.5}
print("1)", aluno)

# 2) Acessando valores
produto = {"nome": "Caneta", "preço": 2.5, "estoque": 100}
print("2)", produto["nome"], produto["estoque"])

# 3) Adicionando novos pares chave-valor
pessoa = {"nome": "Carlos", "idade": 30}
pessoa["cidade"] = "São Paulo"
print("3)", pessoa)

# 4) Removendo elementos
carro = {"marca": "Ford", "modelo": "Fiesta", "ano": 2010}
del carro["ano"]
print("4)", carro)

# 5) Verificando existência de uma chave
contato = {"nome": "Ana", "email": "ana@email.com"}
print("5) telefone existe?", "telefone" in contato)

# 6) Contando frequência de palavras
def conta_palavras(lista):
    contagem = {}
    for palavra in lista:
        if palavra in contagem:
            contagem[palavra] += 1
        else:
            contagem[palavra] = 1
    return contagem

palavras = ["maçã", "banana", "maçã", "laranja", "banana", "maçã"]
print("6)", conta_palavras(palavras))

# 7) Invertendo um dicionário
d = {"a": 1, "b": 2, "c": 3}
invertido = {}
for chave, valor in d.items():
    invertido[valor] = chave
print("7)", invertido)  # esperado: {1: 'a', 2: 'b', 3: 'c'}

# 8) Dicionário com listas e médias
notas = {
    "João": [7.0, 8.0, 6.5],
    "Maria": [9.0, 8.5, 10.0],
    "Pedro": [5.0, 6.0, 7.0],
}
print("8) Médias por aluno:")
for nome_aluno, lista_notas in notas.items():
    media = sum(lista_notas) / len(lista_notas)
    print(f"   {nome_aluno}: média = {media:.1f}")

# 9) Mesclando dois dicionários (segundo prevalece)
def mesclar(d1, d2):
    novo = d1.copy()
    novo.update(d2)  # valores de d2 sobrescrevem chaves repetidas
    return novo

d1 = {"a": 1, "b": 2}
d2 = {"b": 99, "c": 3}
print("9)", mesclar(d1, d2))

# 10) Ordenando dicionário por valor (maior -> menor)
pontuacoes = {"João": 50, "Maria": 80, "Pedro": 70}
ordenado = sorted(pontuacoes.items(), key=lambda item: item[1], reverse=True)
print("10) Pontuações ordenadas:")
for nome, pontos in ordenado:
    print(f"   {nome}: {pontos}")
