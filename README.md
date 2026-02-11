# 🦅 Corinthians Analytics: Neo Química Arena (2014-2025)

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-App-red)
![Status](https://img.shields.io/badge/Status-Versão%201.0-success)

> **"Caiu em Itaquera, já era?"** - Uma análise de dados interativa sobre o desempenho do SC Corinthians Paulista em sua casa.

## Sobre o Projeto

Este projeto é um dashboard analítico full-stack (Engenharia de Dados + Visualização) desenvolvido para explorar a eficiência ofensiva do Corinthians na Neo Química Arena. 

O objetivo não é apenas mostrar tabelas, mas transformar dados brutos de partidas em **inteligência de jogo**, respondendo perguntas como:
- *Em qual setor do campo o time é mais letal?*
- *Existe um "Minuto Fatal" onde o time costuma decidir jogos?*
- *Quem são os maiores carrascos dos rivais?*

---

## Funcionalidades Principais

### 1. Mapa de Calor (Simulação Espacial) 🏟️
Utilização de algoritmos de dispersão (`numpy`) para gerar coordenadas simuladas de gols baseadas no setor da arquibancada (Norte, Sul, Leste, Oeste), criando uma visualização de "Mancha de Calor" sobre um campo de futebol vetorial desenhado com `Plotly`.

### 2. Análise de "Minuto Fatal" ⏱️
Lógica de negócio personalizada para categorizar gols baseado no momento e no impacto no placar:
- ⚡ **Gol Relâmpago:** Primeiros 15 min.
- 🛡️ **Gol Salvador:** Empate nos últimos minutos.
- 💎 **Gol da Vitória:** Decisivos no "apagar das luzes" (>75 min).

### 3. Perfil do Jogador (Card FIFA) 
Visualização individualizada estilo "Player Card", filtrando estatísticas específicas de cada atleta, suas maiores vítimas e setores preferidos.

---

##  Tecnologias Utilizadas

* **Linguagem:** Python 3.12
* **Front-end:** Streamlit
* **Processamento de Dados:** Pandas & NumPy
* **Visualização:** Plotly Express & Graph Objects
* **IDE:** VS Code

---

##  Como Rodar o Projeto

### Pré-requisitos
Certifique-se de ter o Python instalado.

### 1. Clone o repositório
```bash
git clone [https://github.com/(https://github.com/GalardOnly)/corinthians-analytics.git](https://github.com/(https://github.com/GalardOnly)/corinthians-analytics.git)
cd corinthians-analytics
