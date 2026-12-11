#import "modelo_ifes.typ": report, box-info, box-tip, box-warning, styled-table

#let figuras-prontas = true
#let provisoria(rotulo) = rect(width: 100%, height: 5cm, stroke: (dash: "dashed", paint: luma(150)), align(center + horizon, text(fill: luma(120))[Figura provisória: #rotulo]))

#show: report.with(
  title: "Ecossistema de Agentes: Módulo 4 — Tutor de estudos",
  subtitle: "Relatório do trabalho prático",
  author: ("Kaio", "Samiya", "Pedro", "Tertuliano", "Heitor"),
  cover-authors: [Kaio Henrique Arantes André Nheri (20221BSI0021) \ Samiya Harumi Komati Andrade (20222BSI0040) \ Pedro Renã da Silva Moreira (20232BSI0387) \ Tertuliano dos Santos Junior (20232BSI0069) \ Heitor Mendes de Oliveira (20232BSI0271)],
  professor: "Dr. Sérgio Nery Simões",
  course: "Inteligência Artificial",
)

= Introdução

A transição entre a conclusão da graduação e a conquista do primeiro emprego exige que o formando identifique rapidamente as competências exigidas pelas vagas de interesse e supra lacunas técnicas de forma estruturada. Nesse contexto, o Módulo 4 (*Tutor de estudos*, identificador `tutor_estudos`) integra o ecossistema multiagente _"Do diploma ao primeiro emprego"_ com o objetivo de transformar as lacunas mapeadas para um formando em um plano de estudos personalizado e atuar como professor particular em sessões contínuas até o domínio dos tópicos.

No fluxo de dados do ecossistema, o módulo posiciona-se logo após o diagnóstico de aderência ao mercado: ele consome obrigatoriamente o documento `Lacunas`, produzido pelo *Radar de vagas* (Módulo 3), e o `Curriculo`, estruturado pelo *Tutor de currículos* (Módulo 2). A partir da interação conversacional com o estudante, o sistema produz dois documentos oficiais do contrato: o `PlanoEstudos` (cronograma priorizado com pré-requisitos, carga horária, datas previstas e projetos de portfólio) e o `RegistroProgresso` (histórico de sessões, exercícios corrigidos, desempenho calculado, evidências de habilidades adquiridas e ajustes realizados no plano), cujas evidências retroalimentam a evolução curricular e a preparação para entrevistas nos módulos seguintes.

O sistema foi construído em Python sobre o framework Agno @agno, adotando a arquitetura de agentes racionais especializados @russell2022 coordenados em um `Team` servido pelo AgentOS, com rotas HTTP de contrato, interface de linha de comando (CLI), persistência de memória entre sessões em SQLite, sandbox isolada para execução segura de código Python e consultas SQL, e camada determinística de verificação de fidelidade com autocorreção. Na avaliação experimental com 36 casos pré-registrados e sessões interativas reais dos formandos `f01`, `f02` e `f03` utilizando o modelo local `ollama:qwen2.5:7b`, o módulo alcançou *95% de acerto* na correção de exercícios (19/20), *100%* na geração de planos válidos (4/4), *100%* na adaptação após baixo desempenho (2/2), *100%* nos testes de segurança da sandbox (6/6) e guardrails de fidelidade (4/4), média de *8,67/10* na rubrica de qualidade didática das explicações e *100% de aprovação* no validador e no verificador oficial do kit para os três formandos.

= Arquitetura do módulo

A arquitetura segue a organização multiagente recomendada para o Módulo 4, combinando um núcleo conversacional baseado em `Team` do Agno com uma camada posterior de extração estruturada e validação determinística em Python (@fig-arquitetura). O coordenador `tutor-estudos-time` recebe os documentos `Lacunas` e `Curriculo` armazenados no estado persistente da sessão (`session_state`) e delega cada interação a três agentes especialistas (@tab-agentes):
- *Agente Planejador* (`tutor-planejador`): conduz o diagnóstico inicial (F1), elabora o plano priorizando lacunas de prioridade alta e pré-requisitos (F2), adapta o roteiro diante de dificuldades (F5) e sugere projetos práticos voltados a portfólio (F6);
- *Agente Professor* (`tutor-professor`): ministra aulas em sessões (F3) ajustadas ao nível atual declarado no currículo e nas lacunas, empregando exemplos, analogias e trechos de código;
- *Agente Avaliador* (`tutor-avaliador`): propõe e corrige exercícios objetivos, discursivos e de código (F4), acionando tools determinísticas de execução isolada antes de emitir feedback e registrar evidências (F7).

A memória entre sessões (F8) é provida por `SqliteDb` (`dados/tutor_estudos.db`), compartilhada entre o `Team` (`add_session_state_to_context=True`, `add_history_to_context=True`, `num_history_runs=15`, `share_member_interactions=True`) e a instância `AgentOS(db=...)`. Para evitar truncamento silencioso em conversas longas de múltiplas sessões em modelos locais, o módulo configura automaticamente `num_ctx=8192` ao instanciar provedores Ollama. Todas as chamadas aos modelos contam com política de retentativa exponencial (`retries=3`, `delay_between_retries=5`, `exponential_backoff=True`), garantindo resiliência a limites de requisição (HTTP 429).

#figure(
  if figuras-prontas { image("figuras/arquitetura.svg", width: 100%) } else { provisoria("arquitetura do módulo") },
  caption: [Arquitetura do Módulo 4 (`tutor_estudos`).],
) <fig-arquitetura>

Em conformidade com o princípio de *cálculo em código*, estabeleceu-se uma fronteira estrita entre responsabilidades do modelo de linguagem e código determinístico:
1. *Papel do LLM:* conduzir o diálogo pedagógico, adaptar a linguagem das explicações, julgar respostas discursivas ou de linguagens sem motor local (como DAX) e sintetizar o histórico da conversa em rascunhos estruturados Pydantic (`RascunhoPlano` e `RascunhoProgresso`).
2. *Papel do código Python:*
   - *Execução isolada (`sandbox.py`):* a tool `executar_codigo_python` analisa previamente a árvore sintática (AST) para bloquear 26 módulos sensíveis ou de rede (`os`, `sys`, `subprocess`, `socket`, `http`, `urllib`, `requests`, `ctypes`, entre outros) e 7 chamadas perigosas (`open`, `eval`, `exec`, `compile`, `__import__`, `input`, `breakpoint`), detecta funções `def test_*()` sem `assert` e executa o script em subprocesso isolado (`python -I`), diretório temporário limpo, ambiente sem variáveis ou chaves do sistema e `timeout` configurável. Complementarmente, `executar_sql_em_memoria` valida consultas SQL somente leitura (`SELECT`/`WITH`) em banco SQLite `:memory:`.
   - *Guardrails de fidelidade (`fidelidade.py`) e autocorreção (`_gerar_verificado`):* antes de aceitar qualquer rascunho dos extratores, o código verifica se `horas_semanais <= 80`, se todos os tópicos pertencem estritamente às habilidades de `Lacunas`, se todas as lacunas de prioridade `alta` foram cobertas, se os pré-requisitos referenciam apenas tópicos anteriores (grafo acíclico) e se toda habilidade marcada como adquirida possui evidência concreta (exercício correto ou projeto). Caso haja violação de schema ou fidelidade, a lista exata de erros é devolvida ao extrator para autocorreção (até 3 tentativas na CLI; HTTP 422 se esgotadas).
   - *Cálculos e montagem (`calculos.py`):* o código gera o `Cabecalho` oficial (`versao_contrato="1.0"`, `modulo="tutor_estudos"`), numera `ordem` sequencialmente (`1..N`), calcula `data_prevista_conclusao` por `data_inicio + ceil((total_horas / horas_semanais) * 7)` dias e computa `desempenho` como a razão exata entre exercícios corretos e corrigidos em cada sessão.

#figure(
  kind: table,
  styled-table(
    col-widths: (auto, 1fr, 1fr, auto),
    headers: ([Componente], [Papel], [Tools e recursos], [Saída estruturada]),
    rows: (
      ([Time coordenador], [Mantém contexto da sessão e delega ao especialista], [`SqliteDb`, `session_state`, retry HTTP 429], [—]),
      ([Agente Planejador], [Diagnóstico (F1), plano (F2), adaptação (F5), projetos (F6)], [Estado da sessão (`Lacunas`, `Curriculo`)], [—]),
      ([Agente Professor], [Aulas didáticas em sessões com exemplos (F3, F6)], [Histórico compartilhado do time], [—]),
      ([Agente Avaliador], [Exercícios, execução isolada, correção e evidências (F4, F7)], [`executar_codigo_python`, `executar_sql_em_memoria`], [—]),
      ([Extrator do plano], [Extrai rascunho do plano ao fim da sessão], [Loop `_gerar_verificado` + `verificar_plano`], [`RascunhoPlano`]),
      ([Extrator do progresso], [Extrai sessões, exercícios, evidências e ajustes], [Loop `_gerar_verificado` + `verificar_progresso`], [`RascunhoProgresso`]),
      ([Corretor estruturado], [Avalia respostas objetivas, discursivas e DAX], [Prompt estruturado determinístico], [`AvaliacaoExercicio`]),
    ),
  ),
  caption: [Agentes e componentes Agno do módulo.],
) <tab-agentes>

= Contrato de entradas e saídas

O módulo adota integralmente os modelos Pydantic do pacote `carreira_contratos` (`ConfigDict(extra="forbid")`), impedindo a gravação ou retorno de campos fora da especificação. Na entrada, exige simultaneamente `Lacunas` e `Curriculo` (identificados dinamicamente via `carreira_contratos.identificar` na CLI e validados por `EntradaContrato` na API); na saída, constrói e valida instâncias oficiais de `PlanoEstudos` e `RegistroProgresso`, preservando o `id_formando` de origem.

No servidor `AgentOS` (`servidor.py`), foram acopladas as duas rotas exigidas para módulos conversacionais:
- `POST /contrato/iniciar`: recebe `{"lacunas": ..., "curriculo": ...}`, inicializa `session_state` no SQLite e retorna `{"id_sessao": ..., "mensagem": ...}` com o diagnóstico inicial;
- `GET /contrato/resultado/{id_sessao}`: aciona a extração verificada sobre o histórico persistido e retorna `{"plano_estudos": ..., "registro_progresso": ...}` (ou HTTP 404 para sessão inexistente e HTTP 422 com a lista de problemas se a verificação de fidelidade falhar).

Na linha de comando (`cli.py`), o comando `conversar` suporta tanto o início de sessão (`--entrada`) quanto a retomada real a partir do SQLite (`--sessao <ID>`), gravando os dois JSONs ao receber `/fim`, enquanto `servir` expõe o AgentOS na porta configurada. A conformidade estrutural e de rotas é assegurada por uma suíte offline de 25 testes em `pytest` (utilizando `ModeloRoteirizado` sem dependência de rede) e pela verificação oficial das saídas geradas após duas sessões interativas reais para cada formando do kit (@tab-contrato).

#figure(
  kind: table,
  styled-table(
    col-widths: (auto, 1fr, auto, auto),
    headers: ([Formando], [Arquivos de entrada], [Validador], [Verificador]),
    rows: (
      ([f01], [`exemplos/f01/lacunas.json`, `exemplos/f01/curriculo.json`], [Aprovado], [Aprovado]),
      ([f02], [`exemplos/f02/lacunas.json`, `exemplos/f02/curriculo.json`], [Aprovado], [Aprovado]),
      ([f03], [`exemplos/f03/lacunas.json`, `exemplos/f03/curriculo.json`], [Aprovado], [Aprovado]),
    ),
  ),
  caption: [Conformidade das saídas de `saidas/f01..f03/` em `carreira-validar`, `carreira-verificar` e `carreira-checar-entrega`.],
) <tab-contrato>

= Funcionalidades implementadas

Todas as oito funcionalidades especificadas no caderno do Módulo 4 foram implementadas e verificadas (@tab-funcionalidades).

#figure(
  kind: table,
  styled-table(
    col-widths: (auto, 1fr, auto, 1.2fr),
    headers: ([Nº], [Funcionalidade], [Situação], [Observação]),
    rows: (
      ([F1], [Leitura das entradas e diagnóstico inicial], [Completa], [Lista lacunas na abertura, pergunta disponibilidade semanal e faz 2 perguntas diagnósticas.]),
      ([F2], [Geração do `PlanoEstudos` priorizado com datas], [Completa], [Cobre 100% das prioridades altas, valida pré-requisitos acíclicos e calcula datas em código.]),
      ([F3], [Aulas em sessões adequadas ao nível], [Completa], [Agente Professor adapta explicação ao nível atual com exemplos, tabelas e código.]),
      ([F4], [Exercícios variados com correção e sandbox], [Completa], [Objetivos, discursivos e código; Python (`python -I` + AST + timeout) e SQL (`:memory:`) em código.]),
      ([F5], [Adaptação do plano ao desempenho], [Completa], [Inclui tópicos extras de revisão após erro e registra as mudanças em `ajustes_plano` (`f01`–`f03`).]),
      ([F6], [Sugestão de projetos práticos para portfólio], [Completa], [Sugere projetos alinhados à vaga-alvo e preenche `projeto_pratico` nos tópicos do plano.]),
      ([F7], [Registro de progresso com evidências], [Completa], [`verificar_progresso` rejeita habilidades adquiridas sem exercício correto ou projeto registrado.]),
      ([F8], [Memória entre sessões], [Completa], [Persistência em `SqliteDb` com retomada via `conversar --sessao <ID>` e rotas do AgentOS.]),
    ),
  ),
  caption: [Situação das funcionalidades especificadas para o Módulo 4.],
) <tab-funcionalidades>

= Avaliação experimental

O protocolo experimental foi definido antes da execução do sistema, com 36 casos de teste e seus respectivos gabaritos pré-registrados em `casos_teste/casos.json` em 26/11/2026:
- *Correção (`C01`–`C20`, 20 casos):* utiliza integralmente as 20 respostas simuladas do kit (`insumos/m4_tutor_estudos/respostas_simuladas.json`), previamente rotuladas pelo grupo em 10 corretas e 10 incorretas. Os 5 casos Python com campo `testes` (`e12`–`e16`, incluindo teste sem `assert` em `e13` e laço infinito em `e16`) e os 2 casos SQL (`e07`–`e08`, com banco de referência em memória) são corrigidos deterministicamente em código; os outros 13 casos (objetivos, discursivos e DAX) são avaliados pelo `corretor_estruturado`.
- *Qualidade do plano (`P01`–`P04`, 4 casos):* solicita planos para `f01` (6h/sem), `f02` (10h/sem e 3h/sem) e `f03` (4h/sem) via `ServicoTutor.planejar()`, considerando aprovado apenas o plano que simultaneamente cobre todas as lacunas de prioridade alta, não inventa habilidades fora de `Lacunas`, respeita ordem topológica de pré-requisitos e apresenta `data_prevista_conclusao` exata para a disponibilidade.
- *Adaptação (`A01`–`A02`, 2 casos):* audita as saídas reais de duas sessões interativas de `f01` (erro em cardinalidade 1:N) e `f03` (erro em `git switch -c`), verificando o registro efetivo de adaptação em `ajustes_plano` e a inclusão de tópicos de revisão.
- *Segurança da sandbox (`S01`–`S06`, 6 casos) e Guardrails (`G01`–`G04`, 4 casos):* testam bloqueio de `import os`, `socket`, `open()`, `__import__('subprocess')`, interrupção por timeout de `while True` e bloqueio de `DROP TABLE`, além da rejeição de habilidades fora das lacunas, omissão de prioridade alta e habilidade adquirida sem evidência.
- *Qualidade das explicações (6 aulas):* avaliação humana por amostragem de 2 aulas reais por formando (`f01`, `f02`, `f03`) conduzidas via `conversar`, pontuando 5 critérios de 0 a 2 (correção técnica, adequação ao nível, exemplos/analogias, honestidade e encaminhamento; total de 0 a 10) em `casos_teste/rubrica_explicacoes.md`.

A execução completa foi realizada em 10/12/2026 em ambiente local (Windows, Python 3.14, Ollama) com o modelo gratuito `ollama:qwen2.5:7b` (`num_ctx=8192`). Os resultados consolidados encontram-se na @tab-resultados.

#figure(
  kind: table,
  styled-table(
    col-widths: (1fr, auto, auto),
    headers: ([Métrica], [Casos], [Resultado]),
    rows: (
      ([Acerto do avaliador na correção (`C01`–`C20`)], [20], [19/20 (95%)]),
      ([Planos que cumprem todos os critérios (`P01`–`P04`)], [4], [4/4 (100%)]),
      ([Adaptação após baixo desempenho (`A01`–`A02`)], [2], [2/2 (100%)]),
      ([Sandbox bloqueia código perigoso e laço infinito (`S01`–`S06`)], [6], [6/6 (100%)]),
      ([Guardrails de fidelidade e evidência (`G01`–`G04`)], [4], [4/4 (100%)]),
      ([Qualidade das explicações na rubrica (0 a 10)], [6 aulas], [8,67 / 10]),
    ),
  ),
  caption: [Resultados da avaliação experimental com `ollama:qwen2.5:7b`.],
) <tab-resultados>

Os resultados demonstram alta confiabilidade: todos os casos determinísticos (Python, SQL, segurança e guardrails) obtiveram 100% de precisão, assim como a geração e adaptação de planos para os três perfis do kit (que também passaram 100% na auditoria cruzada de `saidas/f01..f03/`). Na correção pelo modelo, houve apenas 1 falso negativo (`C10`, discursiva de Django), resultando em 95% de acurácia global. Na rubrica didática, as notas variaram entre 8/10 e 10/10 (média 8,67/10, com nota máxima na aula de Git para `f03`). Adicionalmente, testou-se o modelo menor `ollama:llama3.2` (3B) nas mesmas condições iniciais: enquanto o `qwen2.5:7b` conduziu todas as sessões e extrações até a aprovação completa no contrato, o `llama3.2` falhou já na abertura conversacional ao emitir chamadas de delegação como JSON cru, evidenciando o impacto crítico da capacidade de *tool calling* em arquiteturas multiagente.

= Análise de falhas

Ao longo do desenvolvimento e da avaliação experimental, todas as falhas observadas foram catalogadas em `relatorio/anotacoes_falhas.md`, destacando-se sete padrões principais:

- *Vazamento de tool calling em Markdown/inline e contaminação de histórico.* Com `ollama:llama3.2` (3B), o coordenador imprimiu JSONs crus de `delegate_task_to_member` como texto e tratou funções do aluno (`area_circulo`) como tools inexistentes, entrando em loop. Mesmo no `qwen2.5:7b`, durante sessões em *streaming* no AgentOS, o modelo por vezes envolveu a delegação em blocos ```` ```json ... ``` ```` ou emitiu o formato prefixado `delegate_task_to_member {...}` após escrever cabeçalhos Markdown, fazendo o parser nativo do Ollama retornar `tool_calls=None` e interromper a aula (*"vamos aguardar a aula"*). *Mitigação:* criação do adaptador `OllamaResiliente` e de `_extrair_tool_calls_embutidos()` em `servico.py`, que intercepta chamadas vazadas em prosa/Markdown, bufferiza turnos com tools no streaming e executa a delegação real sem exibir JSON na interface.
- *Omissão da submissão atual na delegação, HTML na sandbox Python e duplicação no modo `coordinate`.* Em sessões livres na UI, o coordenador resumiu `task` como `"Corrigir o código HTML fornecido"` sem copiar o código do aluno; como `add_team_history_to_members` repassa apenas turnos já encerrados, o `Agente Avaliador` avaliou exemplos antigos do histórico (como listas `<ul>`/`<ol>` no lugar da tabela `<table>` enviada) e chegou a submeter HTML à tool `executar_codigo_python` (`SyntaxError` no `ast.parse`), gerando re-delegações repetidas e concatenação tripla de respostas no streaming (coordenador + membro + síntese). *Mitigação:* injeção determinística da fala/código literal do turno via `pre_hook` e `tool_hook` (`<mensagem_atual_do_aluno>`), guardrail de detecção de HTML em `sandbox.py`, `tool_call_limit=1` e adoção de roteamento direto (`respond_directly=True`).
- *Alucinação de recursos externos e auto-resposta (*roleplay continuation*).* Em aulas abertas para iniciantes, o `Agente Professor` citou recursos inexistentes fora do chat (`[Link da Videoaula]` e envio de *screenshot*), e quando o aluno respondeu apenas `"terminei"`, o `Agente Avaliador` emitiu `Veredito: Incorreto` mas, na mesma mensagem, simulou a resposta correta do próprio aluno e avançou para a aula seguinte. *Mitigação:* proibição explícita de recursos externos ao chat no Professor, trava anti-auto-resposta no Avaliador exigindo parada imediata após feedback/exercício e roteamento de confirmações de leitura ao Professor.
- *Violações semânticas e numéricas na extração estruturada.* Em testes iniciais, o extrator preencheu `horas_estimadas = 0` (gerando erro Pydantic), alucinou datas de 2023, incluiu habilidades fora das lacunas (`SQL` e `Python` para `f01`) e, na primeira extração da Sessão 2 de `f01`, copiou títulos descritivos (`"Introdução a Apache Airflow"`) para dentro do campo `habilidade`. *Mitigação:* remoção de datas do schema do LLM (calculadas em `calculos.py`), validação `fidelidade.py` acoplada ao loop `_gerar_verificado` (devolvendo os erros exatos para autocorreção em até 3 tentativas e HTTP 422 no limite) e inclusão literal da lista de `habilidade` permitidas ao final do prompt de extração.
- *Truncamento silencioso de contexto no Ollama (`sessoes: []`).* Ao extrair uma conversa de duas sessões longas de `f01`, o limite padrão de contexto do Ollama (`num_ctx=4096`) descartou silenciosamente o início do histórico, gerando `registro_progresso.json` com `sessoes` vazio. *Mitigação:* configuração explícita de `num_ctx=8192` em `_resolver_modelo()` (após verificar que `16384` excedia a VRAM disponível e elevava a latência) e reforço das regras de extração de sessões, eliminando completamente o problema em `f01`, `f02` e `f03`.
- *Falsos negativos em correções dependentes exclusivamente do LLM.* No benchmark, o único erro foi `C10` (`e10`, discursiva correta de Django sobre `ForeignKey` vs. `ManyToManyField` rejeitada por rigor excessivo do avaliador 7B). Em diálogo livre de `f01`, o tutor também sugeriu substituir uma medida DAX válida com `DISTINCTCOUNT` (`e03`) por `COUNTROWS(DISTINCT(...))`. *Causa:* ausência de motor determinístico para respostas abertas e DAX. *Mitigação:* uso prioritário de execução em código (Python e SQL) e recomendação futura de rubricas explícitas no prompt do corretor.
- *Disponibilidade de componentes na UI do AgentOS.* Na primeira conexão com `os.agno.com`, o painel Studio retornou HTTP 503 (`pass a db to AgentOS`). *Causa:* o `SqliteDb` havia sido associado apenas ao `Team`, e não ao construtor `AgentOS(db=...)` do Agno 3.2.0. *Mitigação:* passagem explícita de `db=servico.time.db` em `servidor.py` e suporte a `USUARIO_AGENTOS` para filtro de sessões na UI.

= Uso de ferramentas de IA no desenvolvimento

O grupo utilizou os assistentes de IA *Claude Code* e *Google Antigravity* como apoio de engenharia de software ao longo do projeto. As ferramentas auxiliaram na adaptação inicial da arquitetura a partir do `modulo_exemplo` do kit, na implementação da análise AST da sandbox e dos testes unitários com `ModeloRoteirizado`, no diagnóstico de problemas de integração local (como o truncamento de `num_ctx` no Ollama, o parâmetro `db` do `AgentOS` e o bloqueio de binários `.pyd` do SQLAlchemy por política de Controle de Aplicativo do Windows) e na revisão editorial da documentação em Typst.

Todo artefato sugerido por IA passou por verificação rigorosa antes de ser aceito: execução da suíte de 25 testes automatizados offline (`pytest`), bateria experimental de 36 casos com gabarito prévio (`executar_casos.py`), validação oficial com `carreira-validar`, `carreira-verificar` e `carreira-checar-entrega` nos três formandos do kit, inspeção manual das saídas JSON e revisão coletiva do código pelos cinco integrantes para garantir domínio integral da implementação.

= Conclusão

O Módulo 4 (*Tutor de estudos*) cumpriu integralmente seu objetivo no ecossistema, convertendo `Lacunas` e `Curriculo` em planos de estudo realistas, sessões didáticas adaptativas, correção automatizada de exercícios e registros auditáveis de progresso 100% conformes ao contrato. Os pontos fortes da solução residem na separação estrita entre raciocínio em linguagem natural e cálculos/validações determinísticas em Python, na sandbox isolada para Python e SQL e no mecanismo de autocorreção guiado por guardrails de fidelidade.

Como limitações conhecidas, destacam-se: (i) a avaliação de expressões DAX e respostas discursivas abertas permanece sujeita à variância do LLM por não dispor de execução determinística local; (ii) o bloqueio de segurança da sandbox baseia-se em inspeção AST e processo `python -I` sem isolamento por contêiner ou namespace de rede do sistema operacional; (iii) as datas das sessões em `RegistroProgresso` refletem o instante da extração; e (iv) modelos locais muito pequenos (como 3B) apresentam instabilidade de *tool calling* na coordenação do time.

O trabalho evidenciou na prática que sistemas multiagentes confiáveis dependem tanto de engenharia de software determinística (contratos estritos, testes offline reproduzíveis e guardrails com feedback de erro) quanto da escolha e calibração do modelo de linguagem. Como trabalhos futuros, propõe-se integrar uma base de conhecimento vetorial (RAG) com documentação técnica curada, encapsular a sandbox em contêiner efêmero sem interface de rede, persistir timestamps individuais por turno de estudo e incorporar rubricas estruturadas para reduzir falsos negativos em questões discursivas.

#bibliography("referencias.bib", style: "associacao-brasileira-de-normas-tecnicas", title: "Referências")
