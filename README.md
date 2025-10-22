# Atividade Ponderada - Circuito RC

Este projeto contém uma análise de circuito RC (Resistor-Capacitor) realizada como atividade ponderada do Inteli.

## Arquivos do Projeto

### Código Arduino
- **`atividade.ino`** - Código para Arduino que coleta dados do circuito RC
  - Lê tensões do resistor e capacitor
  - Envia dados via Serial Monitor
  - Mede tensões a cada 400ms

### Análise de Dados (Teórica)
- **`code.py`** - Script Python para análise teórica do circuito RC
  - Processa dados coletados do Arduino
  - Gera gráficos da carga do capacitor
  - Gera gráficos da tensão no resistor
  - Compara tensões do capacitor e resistor
  - Inclui análise da Lei de Kirchhoff

### Análise de Dados (Física)
- **`code_fisico.py`** - Script Python para análise dos dados físicos coletados
  - Mesma funcionalidade do `code.py` mas com dados reais
  - Processa dados coletados experimentalmente
  - Gera gráficos comparativos

### Imagens e Gráficos
- **`atividade.png`** - Imagem do circuito montado
- **`imagem_fisico.jpeg`** - Foto do circuito físico
- **`grafico_carga_capacitor.png`** - Gráfico da carga do capacitor (teórico)
- **`grafico_carga_capacitor_fisico.png`** - Gráfico da carga do capacitor (físico)
- **`grafico_tensao_capacitor_resistor_carga.png`** - Comparação teórica das tensões
- **`grafico_tensao_capacitor_resistor_carga_fisico.png`** - Comparação física das tensões
- **`grafico_tensao_resistor_carga.png`** - Gráfico da tensão no resistor (teórico)
- **`grafico_tensao_resistor_carga_fisico.png`** - Gráfico da tensão no resistor (físico)

## Como Usar

1. **Coleta de Dados**: Execute o código `atividade.ino` no Arduino conectado ao circuito RC
2. **Análise Teórica**: Execute `code.py` para análise com dados teóricos
3. **Análise Física**: Execute `code_fisico.py` para análise com dados experimentais

## Dependências Python

- pandas
- matplotlib
- numpy

## Objetivo

Demonstrar o comportamento de um circuito RC durante o processo de carga, comparando resultados teóricos e experimentais através de gráficos e análise das tensões no capacitor e resistor.
