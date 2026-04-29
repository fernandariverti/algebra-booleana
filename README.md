# Gerador de Tabela Verdade em Python

Este projeto implementa um gerador automático de tabela verdade a partir de expressões lógicas.

## Objetivo

Aplicar conceitos de álgebra booleana na prática utilizando Python.

## Como funciona

O programa:

- Recebe uma expressão lógica (ex: (A and B) or C)
- Identifica variáveis proposicionais
- Gera todas as combinações possíveis de 0 e 1
- Avalia automaticamente cada linha da tabela verdade

## Tecnologias

- Python
- itertools

## Exemplo

Entrada:
(A and B) or C

Saída:
(0, 0, 0) | 0  
(0, 0, 1) | 1  
(1, 1, 1) | 1  

## Aprendizados

- Lógica booleana
- Manipulação de strings
- Estruturas de repetição
- Geração de combinações
