# 🗳️ Sistema de Votação em Python

Este projeto é um exercício prático em Python com o objetivo de consolidar o uso de **dicionários**, **estruturas de repetição**, **condições** e o método **`.get()`**, simulando um sistema simples de votação.

O programa permite que usuários registrem votos em opções numeradas de 1 a 5 e, ao final, exibe um resumo completo da votação.

---

## 🎯 Objetivo do Exercício

- Aplicar dicionários como **estruturas de contagem**
- Evitar repetições de código usando **regras gerais**
- Trabalhar com validação de entradas do usuário
- Analisar dados armazenados em um dicionário

---

## 🧠 Conceitos Trabalhados

- Dicionários (`dict`)
- Método `.get()`
- Laço `while`
- Condicionais (`if / else`)
- Funções
- Soma de valores com `sum()`
- Busca de maior valor com `max()`
- Organização e clareza de código

---

## ⚙️ Como o Programa Funciona

1. O sistema solicita que o usuário registre um voto:
   - Opções válidas: **1 a 5**
   - Digitar **0** encerra a votação
2. Cada voto é armazenado em um dicionário, onde:
   - A **chave** representa a opção votada
   - O **valor** representa a quantidade de votos daquela opção
3. Ao finalizar a votação, o programa:
   - Mostra o total de votos computados
   - Exibe quantos votos cada opção recebeu
   - Informa qual opção teve o maior número de votos

---

## 🧩 Estrutura de Dados Utilizada

Exemplo do dicionário ao final da execução:

```python
{1: 3, 2: 5, 4: 1}

Onde:

1, 2, 4 → opções votadas
3, 5, 1 → quantidade de votos
```
## 🔑 Por que usar .get()?

O método .get() permite acessar uma chave do dicionário com segurança, evitando erros caso ela ainda não exista.

Exemplo usado no projeto:

```python
votos[op] = votos.get(op, 0) + 1
```
Isso significa:

Se a opção já existir → soma 1

Se não existir → começa do zero e soma 1

Ideal para sistemas de contagem.

## ▶️ Como Executar

Certifique-se de ter o Python 3 instalado

Salve o arquivo como `votacao.py`

Execute no terminal ou na IDE:
```bash
python votacao.py
```
## 📌 Possíveis Melhorias Futuras

- Tratar o caso de empate entre opções
- Exibir porcentagem de votos
- Permitir mais opções de voto
- Salvar os resultados em arquivo

## 👨‍💻 Autor

**Elias Rodrigues**

Projeto desenvolvido para estudo e prática em Python.

## 📄 Licença

Este projeto é livre para uso educacional e pessoal.