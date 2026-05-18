import matplotlib.pyplot as plt
import numpy as np

# 1. Dados de exemplo (Substitua pelos 15 valores que você coletar no PhET)
# Tensão em Volts (V)
tensao = np.array([2, 3, 4, 5, 6, 8, 9, 10, 11, 12, 14, 15, 17, 18, 20])
# Corrente em Ampères (A) - Simulando R = 1.0 Ohm
corrente = np.array([2.0, 3.0, 4.0, 5.0, 6.0, 8.0, 9.0, 10.0, 11.0, 12.0, 14.0, 15.0, 17.0, 18.0, 20.0])

# 2. Cálculo da Regressão Linear (Linha de Tendência)
# Ajusta um polinômio de grau 1: y = ax + b
coef = np.polyfit(tensao, corrente, 1)
equacao_func = np.poly1d(coef)

# 3. Criando o Gráfico
plt.figure(figsize=(10, 6))
plt.scatter(tensao, corrente, color='blue', label='Dados Experimentais (15 pontos)')
plt.plot(tensao, equacao_func(tensao), color='red', linestyle='--', label=f'Linha de Tendência: I = {coef[0]:.2f}V + {coef[1]:.2f}')

# Customização
plt.title('Investigação da Primeira Lei de Ohm (Regressão Linear)', fontsize=14)
plt.xlabel('Tensão (V)', fontsize=12)
plt.ylabel('Corrente (A)', fontsize=12)
plt.legend()
plt.grid(True, linestyle=':', alpha=0.7)

# Exibir a equação no gráfico
plt.text(2, 18, f'Equação: I = {coef[0]:.2f} · V', fontsize=12, bbox=dict(facecolor='white', alpha=0.5))

plt.show()