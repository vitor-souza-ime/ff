# 🔌 Ford-Fulkerson aplicado à Rede Elétrica

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

Este projeto demonstra o uso do algoritmo de **Ford-Fulkerson** para calcular o **fluxo máximo de potência** em uma rede elétrica representada como um grafo dirigido. O exemplo é visualizado com a biblioteca `matplotlib` e implementado com `networkx`.

📁 Repositório: [github.com/vitor-souza-ime/ff](https://github.com/vitor-souza-ime/ff)

---

## 📊 Descrição

O script `main.py` cria uma rede de transmissão com nós representando **usinas, subestações e centros de carga**, e arestas com **capacidades máximas (MW)**. A partir disso, o algoritmo encontra o **fluxo ótimo de potência** da origem ("Usina") ao destino final ("Cidade").

O algoritmo usado é:

- ✅ `Ford-Fulkerson` (implementado via `networkx.maximum_flow()`)

A saída gráfica mostra:

- Arestas em **vermelho**: estão conduzindo fluxo.
- Rótulo `X/Y MW`: representa `fluxo utilizado / capacidade máxima` da linha.

---

## 📦 Requisitos

Instale as dependências com:

```bash
pip install networkx matplotlib
````

---

## ▶️ Como Executar

1. Clone o repositório:

```bash
git clone https://github.com/vitor-souza-ime/ff.git
cd ff
```

2. Execute o script:

```bash
python main.py
```

3. Um gráfico será exibido mostrando o fluxo máximo de potência entre os nós da rede.

---

## 📌 Exemplo de Saída

```bash
Fluxo máximo de potência da Usina até a Cidade: 100 MW
```

---

## 📚 Conceitos Utilizados

* **Programação de Fluxo em Redes**
* **Ford-Fulkerson**
* **Visualização de grafos**
* **Modelagem de sistemas elétricos como grafos dirigidos**

---

## 📘 Referências

* [NetworkX Documentation](https://networkx.org/documentation/stable/)
* [Algoritmo de Ford-Fulkerson - Wikipedia](https://pt.wikipedia.org/wiki/Algoritmo_de_Ford-Fulkerson)

---



Se desejar, posso gerar também o `LICENSE`, `.gitignore`, ou incluir instruções para visualização interativa via `Jupyter Notebook`. Deseja isso?
```
