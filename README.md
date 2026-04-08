# T3-ProblemaCarteiroChines

# Problema do Carteiro Chinês – Eulerização e Circuito Euleriano

##  Integrantes

* EMANUEL ALVES MELO
* BRUNO DA SILVA CAVALCANTE
* EVANDRO DE MAGALHÃES NOBRE
* TIAGO GOES BEZERRA

---

##  Vídeo Explicativo

Link do vídeo:
https://drive.google.com/file/d/15sqanFOcSJHZTSY6lG5iIa0ZQtCJp8GK/view?usp=drive_link

---
##  Descrição do Trabalho

Este trabalho tem como objetivo resolver uma instância do **Problema do Carteiro Chinês**, que consiste em encontrar um percurso de menor custo que percorra todas as arestas de um grafo.

Para isso, foi realizada a **eulerização do grafo**, tornando possível a aplicação de um algoritmo que encontra um **circuito euleriano**.

---

##  Eulerização Realizada

Inicialmente, foi analisado o grafo original e identificados os **vértices desbalanceados**, ou seja, aqueles em que o grau de entrada é diferente do grau de saída.

A partir dessa análise, foram escolhidas arestas para duplicação com base nos **menores custos disponíveis**, buscando equilibrar os vértices com o menor impacto possível no custo total.

As principais modificações realizadas foram:

* Duplicação de arestas entre vértices que estavam desbalanceados;
* Priorização de caminhos com menor peso;
* Ajustes até que todos os vértices ficassem com grau de entrada igual ao de saída.

O resultado dessa etapa está no arquivo `entrada_eulerizada.txt`.

---

## Execução do Projeto

Para executar o projeto, basta rodar o arquivo principal:

```bash
python main.py
```

O programa irá:

* Ler o grafo a partir do arquivo `entrada_eulerizada.txt`;
* Verificar se o grafo está balanceado;
* Aplicar o algoritmo de Hierholzer para encontrar um circuito euleriano;
* Exibir o caminho encontrado e o custo total do percurso.

---

## ✅ Conclusão

Após a eulerização, o grafo tornou-se balanceado, permitindo a aplicação do algoritmo de Hierholzer.

Dessa forma, foi possível encontrar um circuito euleriano válido, que percorre todas as arestas do grafo com um custo total calculado pelo programa.

