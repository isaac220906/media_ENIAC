# 📊 Sistema de Cálculo de Notas

Este é um programa simples em **Python** que calcula a **média final de um aluno** com base em dois modos de avaliação:

* 📘 **Prova**
* 🧩 **Projeto (sprints)**

O usuário escolhe o tipo de avaliação e informa as notas solicitadas. O sistema calcula automaticamente a média e informa se o aluno **foi aprovado ou ficou de DP**.

---

# 🚀 Funcionalidades

✔ Escolha entre dois tipos de avaliação
✔ Cálculo automático de médias
✔ Tratamento de erros para entradas inválidas
✔ Mensagem automática de aprovação ou reprovação

---

# 🧮 Como funciona

## 1️⃣ Modo Prova

O programa solicita:

* 8 notas de **exercícios**
* 1 nota da **prova**
* 1 nota do **portfólio**

A média final é calculada com os seguintes pesos:

| Componente | Peso |
| ---------- | ---- |
| Exercícios | 20%  |
| Prova      | 50%  |
| Portfólio  | 30%  |

**Fórmula:**

```
Média = (Portfólio × 0.3) + (Prova × 0.5) + (Média Exercícios × 0.2)
```

---

## 2️⃣ Modo Projeto

O programa solicita as notas de **3 sprints**.

Cada sprint possui um peso diferente:

| Sprint   | Peso |
| -------- | ---- |
| Sprint 1 | 10%  |
| Sprint 2 | 20%  |
| Sprint 3 | 70%  |

**Fórmula:**

```
Projeto = (Sprint1 × 0.1) + (Sprint2 × 0.2) + (Sprint3 × 0.7)
```

---

# ✅ Resultado

Após o cálculo:

* Se a nota **for maior ou igual a 6** → aluno aprovado 🎉
* Se a nota **for menor que 6** → aluno fica de **DP** 📚

---

# 🛠 Tecnologias usadas

* **Python 3**
* Entrada de dados via `input()`
* Tratamento de erros com `try / except`

---

# ▶ Como executar

1. Instale o **Python 3**
2. Baixe o arquivo `sistema_nota.py`
3. Execute no terminal:

```bash
python sistema_nota.py
```

4. Escolha o tipo de avaliação:

```
Digite 1 para Projeto
Digite 2 para Prova
```

5. Digite as notas solicitadas.

---

# 📂 Estrutura do código

Funções principais do sistema:

* `inicio()` → menu inicial
* `prova()` → cálculo da média por prova
* `projeto()` → cálculo da média por sprints
* `mensagem()` → mostra aprovação ou DP

---

# 👨‍💻 Autor

Projeto desenvolvido para fins **educacionais**.
