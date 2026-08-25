# Função responsável por calcular a média das notas de uma turma
def calcular_media_turma(lista_de_notas):
    # Trata o caso em que a lista de notas esteja vazia para evitar divisão por zero
    if not lista_de_notas:
        return 0.0

    soma_das_notas = sum(lista_de_notas)
    total_de_alunos = len(lista_de_notas)
    
    media = soma_das_notas / total_de_alunos
    return media

# Exemplo de uso
notas_turma = [8.5, 7.0, 9.2, 6.8]
media_final = calcular_media_turma(notas_turma)

# Exibe a média formatada com duas casas decimais
print(f"A média da turma é: {media_final:.2f}")