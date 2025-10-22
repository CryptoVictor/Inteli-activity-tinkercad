import pandas as pd
import matplotlib.pyplot as plt
from io import StringIO

# COPIE E COLE TODOS OS DADOS DO SEU MONITOR SERIAL AQUI
# Certifique-se de que a formatação seja exatamente como a sua saída:
# Exemplo:
# 0 5.00 0.00
# 401 5.00 0.00
# ...
dados_serial_carga = """
0 5.00 0.00
401 4.80 0.20
803 4.61 0.39
1205 4.43 0.57
1607 4.26 0.74
2010 4.09 0.91
2412 3.93 1.07
2813 3.77 1.23
3216 3.63 1.37
3618 3.48 1.52
4021 3.34 1.66
4423 3.21 1.79
4825 3.08 1.92
5227 2.97 2.03
5629 2.85 2.15
6032 2.74 2.26
6434 2.63 2.37
6836 2.52 2.48
7238 2.42 2.58
7641 2.33 2.67
8043 2.24 2.76
8445 2.15 2.85
"""

# ----------------------------------------------------
# 1. Processamento e Gráfico da Carga no Capacitor (2)
# ----------------------------------------------------

# Cria um DataFrame do pandas a partir dos dados do Monitor Serial
# StringIO ajuda a ler a string como se fosse um arquivo.
df_carga = pd.read_csv(StringIO(dados_serial_carga), sep='\s+', 
                       header=None, names=['Tempo_ms', 'Tensao_Resistor_V', 'Tensao_Capacitor_V'])

# Convertendo o tempo de ms para segundos (s) para o gráfico ficar mais limpo
df_carga['Tempo_s'] = df_carga['Tempo_ms'] / 1000.0

# 2. Monta um gráfico da carga no C (Tensão do Capacitor)
plt.figure(figsize=(10, 6))
plt.plot(df_carga['Tempo_s'], df_carga['Tensao_Capacitor_V'], marker='o', linestyle='-', color='blue', label='Tensão no Capacitor ($V_C$)')
plt.title('Gráfico de Carga do Capacitor (Curva RC)')
plt.xlabel('Tempo (s)')
plt.ylabel('Tensão no Capacitor (V)')
plt.grid(True)
plt.legend()
plt.show()

# ----------------------------------------------------
# 3. Monta um gráfico da descarga do R (Tensão no Resistor)
# ----------------------------------------------------
# Nota: Durante a CARGA, a tensão no resistor (VR) diminui de 5V para 0V.
# Durante a DESCARGA, a tensão no resistor (VR) *também* diminui de 5V para 0V, mas com polaridade oposta (ou dependendo da montagem), ou ela representa a tensão no capacitor se o resistor for medido em série.

# No seu código de CARGA: V_R é a tensão medida pelo analogRead().
# V_R começa em 5V e CAI à medida que o capacitor carrega.
# Este é o gráfico da TENSÃO NO RESISTOR DURANTE A CARGA.
plt.figure(figsize=(10, 6))
plt.plot(df_carga['Tempo_s'], df_carga['Tensao_Resistor_V'], marker='x', linestyle='--', color='red', label='Tensão no Resistor ($V_R$) - Durante a Carga')
plt.title('Gráfico da Tensão no Resistor Durante a Carga')
plt.xlabel('Tempo (s)')
plt.ylabel('Tensão no Resistor (V)')
plt.grid(True)
plt.legend()
plt.show()

# ----------------------------------------------------
# 4. Compare os dois gráficos (No mesmo plot)
# ----------------------------------------------------

# Vamos plotar a tensão do capacitor e a tensão do resistor no mesmo gráfico para visualização
plt.figure(figsize=(12, 7))

# Tensão do Capacitor ($V_C$)
plt.plot(df_carga['Tempo_s'], df_carga['Tensao_Capacitor_V'], marker='o', linestyle='-', color='blue', label='Tensão no Capacitor ($V_C$)')

# Tensão no Resistor ($V_R$)
plt.plot(df_carga['Tempo_s'], df_carga['Tensao_Resistor_V'], marker='x', linestyle='--', color='red', label='Tensão no Resistor ($V_R$)')

plt.title('Comparação da Tensão no Capacitor e no Resistor Durante a Carga')
plt.xlabel('Tempo (s)')
plt.ylabel('Tensão (V)')
plt.grid(True)
plt.legend()
plt.ylim(0, 5.2) # Define o limite do eixo Y para melhor visualização (0 a 5V)
plt.show()

# Análise de Comparação (4)
print("\n--- Análise da Comparação ---")
print("Os dois gráficos (Tensão no Capacitor e Tensão no Resistor) são complementares durante o processo de Carga.")
print("Pela Lei de Kirchhoff das Tensões: $V_{fonte} = V_R + V_C$ (onde $V_{fonte} = 5.0V$).")
print("A soma das duas tensões em qualquer ponto no tempo deve ser aproximadamente $5.0V$ (com pequenas variações devido a erros de medição/arredondamento.")
print("Enquanto a Tensão no Capacitor ($V_C$) AUMENTA de $0V$ para $5V$ (Curva de Carga Exponencial), a Tensão no Resistor ($V_R$) DIMINUI de $5V$ para $0V$ (Queda de Tensão Exponencial).")
print("Isto confirma a teoria do circuito RC durante a carga.")