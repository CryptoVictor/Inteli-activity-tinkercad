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
18448 2.90 2.10
18849 2.90 2.10
19251 2.90 2.10
19651 2.90 2.10
20052 0.00 5.00
20454 0.00 5.00
20854 0.00 5.00
21256 0.01 4.99
21657 3.09 1.91
22057 3.02 1.98
22459 2.96 2.04
22860 2.93 2.07
23261 2.91 2.09
23662 2.90 2.10
24064 0.00 5.00
24465 0.00 5.00
24865 0.00 5.00
25267 0.00 5.00
25667 0.00 5.00
26068 0.00 5.00
26470 0.00 5.00
26870 0.00 5.00
27272 0.00 5.00
27673 0.00 5.00
28073 0.00 5.00
28475 3.28 1.72
28876 3.18 1.82
29277 3.08 1.92
29678 3.02 1.98
30080 2.96 2.04
30480 2.93 2.07
30881 2.91 2.09
31283 2.90 2.10
31683 2.89 2.11
32084 2.89 2.11
32486 2.89 2.11
32887 0.00 5.00
33288 0.00 5.00
33689 0.00 5.00
34089 0.00 5.00
34491 0.00 5.00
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