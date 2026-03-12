bacterias = [1.2, 2.1, 3.3, 5.0, 7.8, 11.3, 16.6, 25.1, 37.8, 56.9]
crescimento = []

for i in range(1, len(bacterias)):
    amostra_atual = bacterias[i]
    amostra_passada = bacterias[i-1]
    porcentual = 100 * (amostra_atual - amostra_passada) / (amostra_passada)
    crescimento.append(round(porcentual))
    
print(crescimento)
print(bacterias)
