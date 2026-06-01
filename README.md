Projeto acadêmico em Python que calcula a **média ponderada** de alunos e determina sua situação final (aprovado, recuperação ou reprovado), com testes automatizados usando `pytest`.

---

## 🧠 Regras de Negócio

| Critério | Valor |
|---|---|
| Peso de N1 | 1 |
| Peso de N2 | 1 |
| Peso de N3 | 2 (dobro) |
| Fórmula da Média | `(N1 + N2 + 2 × N3) / 4` |
| Aprovado | Média ≥ 7.0 |
| Recuperação | 4.0 ≤ Média < 7.0 |
| Reprovado | Média < 4.0 |
| Intervalo válido de nota | 0.0 a 10.0 |

---

## 📁 Estrutura do Projeto

```
calc-notas/
├── calculadora.py        # Funções principais (calcula_media, situacao)
├── test_calculadora.py   # Testes automatizados com pytest
├── requirements.txt      # Dependências do projeto
└── README.md             # Este arquivo
```

---

## ⚙️ Como configurar o ambiente

### 1. Clone ou baixe o projeto

```bash
git clone https://github.com/seu-usuario/calc-notas.git
cd calc-notas
```

### 2. Crie e ative o ambiente virtual

**Windows:**
```bash
python -m venv .venv
.venv\Scripts\activate
```

**Mac/Linux:**
```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

---

## ▶️ Como usar

### Rodando os testes

```bash
pytest test_calculadora.py -v
```

### Rodando com relatório de cobertura

```bash
pytest test_calculadora.py --cov=calculadora --cov-report=term-missing
```

### Exemplo de saída esperada

```
test_calculadora.py::test_media_simples               PASSED
test_calculadora.py::test_aluno_aprovado              PASSED
test_calculadora.py::test_aluno_em_recuperacao        PASSED
test_calculadora.py::test_aluno_reprovado             PASSED
test_calculadora.py::test_nota_acima_de_10_e_invalida PASSED
test_calculadora.py::test_nota_negativa_e_invalida    PASSED
test_calculadora.py::test_notas_nos_limites_validos   PASSED
7 passed in 0.12s
```

---

## 📦 Dependências

| Pacote | Versão | Finalidade |
|---|---|---|
| `pytest` | 9.0.3 | Execução dos testes automatizados |
| `pytest-cov` | 7.1.0 | Relatório de cobertura de testes |

> Todas as dependências estão listadas em `requirements.txt`.

---

## 👨‍💻 Autor

Desenvolvido como projeto acadêmico de introdução a testes automatizados em Python.
