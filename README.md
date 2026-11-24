# Tutor de Estudos — Módulo 4 do ecossistema "Do diploma ao primeiro emprego"

Trabalho prático de Inteligência Artificial (IFES Serra · BSI) — **Grupo 4**:
Samiya, Tertuliano, Pedro Renã, Kaio e Heitor.

O módulo recebe as **lacunas** apontadas pelo Radar de vagas e o **currículo** do formando e produz:

- um **plano de estudos** com diagnóstico, etapas e prazos;
- um **registro de progresso** com as habilidades adquiridas e a evidência de cada uma.

Na conversa, o time de agentes dá aulas, aplica e corrige exercícios (o código do formando roda em um
processo isolado) e ajusta o plano conforme o desempenho.

## Arquitetura

| Agente | Papel | Recursos do Agno |
|---|---|---|
| Planejador | Diagnostica as lacunas e monta/ajusta o plano | Saída estruturada (Pydantic) |
| Professor | Dá aulas e propõe exercícios seguindo o plano | Tools próprias (plano e progresso) |
| Corretor | Executa e corrige exercícios, registra evidências | Execução de código isolada, tools próprias |
| Time "Tutor de Estudos" | Coordena os três agentes na conversa | Team, memória, histórico em SQLite |

Tudo é servido pelo **AgentOS** (interface gráfica) e também pode ser usado pela **linha de comando**.

```
lacunas.json + curriculo.json ─► Planejador ─► plano_estudos.json
                                       │
               conversa ◄─► Time (Professor + Corretor) ─► progresso.json
```

## Estrutura

```
tutor_estudos/
  config.py          configurações (modelo, banco, pastas)
  contratos.py       formatos JSON de entrada e saída (Pydantic)
  ferramentas/       sandbox de código, leitura/gravação de arquivos, progresso
  agentes/           planejador, professor e corretor
  time.py            time de agentes
  app.py             AgentOS (interface gráfica)
  cli.py             linha de comando
dados/exemplos/      formandos fictícios (entradas)
tests/               testes automatizados (pytest)
avaliacao/           casos de teste e script de avaliação experimental
```

## Como rodar

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows  (Linux/Mac: source .venv/bin/activate)
pip install -r requirements.txt
copy .env.example .env          # e preencha OPENAI_API_KEY
```

Gerar o plano de estudos de um formando fictício:

```bash
python -m tutor_estudos.cli gerar-plano --formando formando_01
```

Conversar com o tutor pela linha de comando:

```bash
python -m tutor_estudos.cli conversar --formando formando_01
```

Interface gráfica (AgentOS): rode o comando abaixo e conecte `http://localhost:7777` em https://os.agno.com.

```bash
python -m tutor_estudos.app
```

Validar um arquivo JSON contra os contratos:

```bash
python validar.py plano saida/formando_01/plano_estudos.json
```

Testes e avaliação:

```bash
pytest
python avaliacao/avaliar.py            # usa o modelo (precisa da chave)
python avaliacao/avaliar.py --sem-llm  # só as verificações determinísticas
```

## Regras seguidas

- **Fidelidade:** nenhum agente atribui ao formando habilidades ou experiências que ele não informou.
- **Dados fictícios:** todos os formandos em `dados/exemplos/` são inventados.
- **Contratos:** entradas e saídas são validadas com Pydantic antes de serem gravadas.
  Ao receber o kit do professor, ajuste `tutor_estudos/contratos.py` para os formatos oficiais.
