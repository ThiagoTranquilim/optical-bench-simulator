# Mini Framework de Bancada Óptica Simulada

## Objetivo do projeto

Este projeto simula uma bancada de testes ópticos em Python com foco em automação básica, rastreabilidade e geração de resultados para apresentação técnica.

O sistema executa testes automáticos em 3 DUTs simulados usando 3 instrumentos fictícios:

- PowerMeter
- OSA
- ClimateChamber

Ao final da execução, o projeto gera:

- medições detalhadas em CSV
- resumo por DUT em CSV
- gráfico simples de aprovação/reprovação
- relatório final em Markdown -> Em andamento

## Escopo do MVP

O MVP implementa exatamente os seguintes pontos:

- 3 instrumentos simulados
- 3 DUTs simulados
- execução automática dos testes
- medição de potência, BER, OSNR e temperatura
- critérios automáticos de PASS/FAIL
- rastreabilidade por medição
- geração de arquivos CSV
- geração de gráfico
- geração de relatório resumo

## Tecnologias utilizadas

- Python
- pandas
- matplotlib
- dataclasses
- csv
- random
- datetime
- pathlib

## Arquitetura
### drivers/
Contém a abstração dos instrumentos e suas implementações simuladas.

### models/
O modelo do DUT.

### runner/
A lógica principal de execução dos testes.

### reports/
A geração de saídas finais.

### data/
Armazena os arquivos CSV gerados durante a execução.

### output/
Armazena os arquivos finais para apresentação da demo.

## Instrumentos simulados

Os instrumentos deste projeto são totalmente simulados. Não existe integração real com hardware, VISA ou SCPI.

### PowerMeter
Simula medição de potência.

Faixa simulada:
entre -9.5 e 1.5 dBm


### OSA
Simula OSNR e BER

Faixas simuladas:

OSNR entre 24 e 35 dB
BER com valores como 1e-8, 1e-7, 1e-5


### ClimateChamber
Simula a configuração da temperatura e a leitura da temperatura real próxima do setpoint

## Modelo dos DUTs

Cada DUT contém os seguintes campos:
- serial
- lote
- canal
- target_temperature
- measurements
- status

## Critérios de aprovação

- POWER_MIN = -8.0
- POWER_MAX = 2.0
- OSNR_MIN = 28.0
- BER_MAX = 1e-6
- TEMP_TOLERANCE = 1.0

Regras:
- potência dentro da faixa = PASS
- OSNR acima do mínimo = PASS
- BER abaixo do máximo = PASS
- temperatura dentro da tolerância = PASS

Se todos os critérios passarem, o DUT recebe PASS.
Se qualquer critério falhar, o DUT recebe FAIL.

## Rastreabilidade

Cada medição salva no log contém:

- timestamp
- DUT serial
- lote
- canal
- nome do instrumento
- parâmetro medido
- valor
- unidade
- limite mínimo
- limite máximo
- status

Isso permite rastrear exatamente o que foi medido, em qual DUT e com qual resultado.

### Arquivos gerados

data/results.csv
Contém as medições detalhadas executadas durante os testes.

data/summary.csv
Contém uma linha por DUT com o resumo final.

data/traceability_log.csv
Contém o log completo de rastreabilidade por medição.

output/yield.png
Gráfico simples com o status PASS/FAIL por DUT.

output/report.md
Relatório final com resumo da execução.

## Como executar

1. Clonar ou baixar o projeto

2. Instalar as dependências
```
pip install -r requirements.txt
```

3. Executar o projeto
```
python main.py
```

## Observações importantes
Este projeto é uma simulação para fins de demonstração técnica, os instrumentos não representam equipamentos reais.
O foco está em organização de código, fluxo de teste, rastreabilidade e geração de artefatos.
Não há interface web, banco de dados complexo ou paralelismo real.