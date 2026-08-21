notas = [7, 8, 6, 10, 5]

if len(notas) == 0:
    media_final = 0.0
else:
    soma_notas = 0

    for i in range(len(notas)):
        soma_notas = soma_notas + notas[i]

    media_final = soma_notas / len(notas)

print(f"Média final: {media_final:.2f}")
