# Sistema Integrado de Atendimento e Triagem — Super Clínica São Luís (MA)

Projeto de engenharia de software, análise de dados e automação clínica desenvolvido em **Python** e **Jupyter Notebook**, replicando e expandindo uma arquitetura de gestão ambulatorial para aplicação em clínicas e hospitais de **São Luís - MA** (tendo como referência operacional a **Super Clínica**).

---

## Arquivos do Projeto

- **`super_clinica_slz.ipynb`**: Notebook principal com todas as etapas executáveis (Tabela-Verdade, Interface Gráfica `tkinter`, persistência em `JSON`/`SQLite` e gráficos `matplotlib`).
- **`painel_web_super_clinica.py`**: Painel executivo web em **Streamlit** para acompanhamento gerencial por unidade e bairro de São Luís.
- **`super_clinica_slz.json` / `super_clinica_slz.db`**: Arquivos gerados automaticamente ao cadastrar pacientes para persistência local.

---

## Arquitetura e Módulos Implementados

1. **Passo 1 — Gestão Ágil (Scrum / Kanban):**
   - Estruturação de backlog e sprints semanais para implantação por unidade (*Cohama, Centro e São Francisco*).
2. **Passo 2 — Cadastro, Validação e Estatísticas de Pacientes:**
   - Registro completo com Nome, CPF, Idade (validada entre 1 e 120 anos), Telefone `(98)`, Bairro de São Luís, Unidade, Especialidade e Convênio/SUS.
   - Cálculo automático de total de pacientes, média de idade, paciente(s) mais novo(s) e mais velho(s).
3. **Passo 3 — Lógica Booleana de Elegibilidade de Atendimento:**
   - Avaliação automática de 16 cenários possíveis ($2^4$) para **Consulta Normal** ($B \land C \land (A \lor D)$) e **Pronto-Atendimento** ($C \land (B \lor D)$).
4. **Passo 4 — Fila de Atendimento Presencial (FIFO):**
   - Controle de ordem de chegada com `collections.deque`, registro de horário e chamada sequencial para consultório.
5. **Passo 5 — Modelagem de Casos de Uso (UML / Mermaid):**

```mermaid
flowchart LR
    Recepcao(["Recepcionista / Triagem"])
    Medico(["Médico(a) Super Clínica"])

    subgraph Sistema["Sistema Super Clínica São Luís - MA"]
        UC1([Cadastrar Paciente e Bairro SLZ])
        UC2([Verificar Elegibilidade Lógica])
        UC3([Enfileirar Atendimento FIFO])
        UC4([Chamar Próximo Paciente])
        UC5([Emitir Receita / Pedido de Exame])
        UC6([Verificar Cadastro Ativo])
        UC7([Imprimir Via do Paciente])
    end

    Recepcao --> UC1
    Recepcao --> UC2
    Recepcao --> UC3
    Medico --> UC4
    Medico --> UC5

    UC2 -. "<<include>>" .-> UC6
    UC3 -. "<<include>>" .-> UC6
    UC5 -. "<<include>>" .-> UC7
```

---

## Como Executar

### 1. Instalar dependências
```bash
pip install matplotlib pandas ipykernel streamlit
```

### 2. Rodar o Jupyter Notebook (Sistema Completo + Interface + Gráficos)
1. Abra `super_clinica_slz.ipynb` no **VS Code** ou **JupyterLab**.
2. Selecione o kernel **Python 3**.
3. Execute as células sequencialmente (`Shift + Enter`).

### 3. Rodar o Painel Web Executivo (Streamlit)
```bash
streamlit run painel_web_super_clinica.py
```
