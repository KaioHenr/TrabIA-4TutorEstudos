# Transcrição — f01

Sessão do AgentOS: `41031a27-417b-4086-b868-434a7d1875a6`

## Sessão 1

**Tutor:** Olá! Sou seu Tutor de Estudos, especializado em planejar trajetórias de aprendizado focadas em dados. Vou ajudá‑la a avançar de **Power BI (básico) → intermediário** e a iniciar **Apache Airflow (nenhum) → básico**, de acordo com as lacunas identificadas no seu perfil.

**Lacunas detectadas**  
1. **Power BI** – nível atual: básico; objetivo: intermediário; prioridade: alta; obrigatório: sim.  
2. **Apache Airflow** – nível atual: nenhum; objetivo: básico; prioridade: baixa; obrigatório: não.

Para montar um plano realista, preciso saber quanto tempo você pode dedicar ao estudo por semana.

**Perguntas rápidas de diagnóstico**

1. **Power BI:** Você já consegue criar visualizações simples (gráficos, tabelas) e publicar um relatório no serviço Power BI?  
2. **Apache Airflow:** Você já instalou o Airflow ou tem familiaridade com conceitos de orquestração de pipelines (DAGs, tarefas, scheduler)?

Aguardo suas respostas para definir a carga horária semanal e validar seu nível atual.

**Formando:** Tenho 6 horas por semana para estudar. Em Power BI fiz só um curso online básico e nunca modelei um painel do zero. Airflow eu nunca usei.

**Tutor:** **Plano de Estudos – 8 semanas (6 h/semana)**  
Formanda: **Larissa Moreira Prado** – objetivo: Analista de Dados Júnior  

| Semana | Horas | Tópico (pré‑requisito) | Atividades & Objetivo | Marco de Progresso | Evidência exigida |
|--------|-------|------------------------|-----------------------|--------------------|-------------------|
| 1 | 4 h Power BI (SQL intermediário) | Revisar modelagem de dados no Power BI | • Aula curta (video + slides) sobre **modelagem relacional** e **importação de tabelas**.<br>• Exercício: conectar ao banco de dados do IFES (usando SQL) e criar dataset. | Dataset pronto e conectado. | Arquivo .pbix com dataset importado + captura de tela. |
|   | 2 h Airflow (nenhum) | Nenhum | • Instalação local (Docker) e overview de **orquestração**.<br>• Mini‑tutorial “Hello DAG”. | Ambiente funcional. | Print da DAG rodando no UI. |
| 2 | 4 h Power BI | Dataset da Semana 1 | • Criar **modelos de relacionamento** (chaves, cardinalidade).<br>• Praticar **colunas calculadas** e **medidas DAX básicas**. | Modelo relacional completo. | .pbix com modelo e 3 medidas DAX. |
|   | 2 h Airflow | Conceitos de DAG | • Construir DAG simples que **extrai dados SQL → CSV**.<br>• Agendar execução diária. | DAG executando com sucesso. | Código da DAG + log de execução. |
| 3 | 4 h Power BI | Medidas DAX | Aula avançada de **funções de tempo** e **filtragem**.<br>• Exercício: KPI de matrícula mensal (comparativo YoY). | KPI pronto no relatório. | .pbix com KPI e screenshots. |
|   | 2 h Airflow | Operadores básicos | Introduzir **PythonOperator** e **BashOperator**.<br>• DAG que roda script Python de limpeza de dados (pandas). | Script integrado à DAG. | Código da DAG + script .py. |
| 4 | 4 h Power BI | Visualizações avançadas | Explorar **Bookmarks**, **Tooltips** e **Drill‑through**.<br>• Projeto rápido: painel de indicadores de matrícula (versão beta). | Versão beta do painel. | Link de publicação no Power BI Service (ou arquivo). |
|   | 2 h Airflow | Conexões e Hooks | Configurar **PostgresHook** e **S3Hook** (simulados).<br>• DAG que grava dados limpos em CSV local. | Conexão testada. | Código da DAG com hooks. |
| 5 | 4 h Power BI | Interatividade | Implementar **filtros de página**, **slicers** e **sync**.<br>• Refino do painel beta. | Painel interativo. | .pbix finalizado + gravação curta (2 min) demonstrando interação. |
|   | 2 h Airflow | Monitoramento | Usar **Airflow UI** → logs, **email alert** (SMTP dummy). | Alertas configurados. | Screenshot de alerta disparado. |
| 6 | 4 h Power BI (Revisão) | Todo conteúdo | Revisão de pontos fracos (ex.: DAX complexo).<br>• Exercício corretivo. | Pontuação ≥ 80 % no exercício. | Exercício entregue e corrigido. |
|   | 2 h Airflow | Deploy local | Executar DAG completo **ETL → limpeza → upload**. | Pipeline rodando sem erros. | Log completo + arquivo resultante. |
| 7 | 4 h Power BI (Projeto) | Portfólio | Criar **Projeto Final**: painel completo de matrícula + análise de churn (dados simulados). | Projeto pronto para portfólio. | .pbix + descrição no GitHub/LinkedIn. |
|   | 2 h Airflow (Projeto) | Portfólio | Integrar Airflow ao fluxo do Projeto Final (executar ETL antes do PBIX). | Workflow documentado. | Código da DAG + README. |
| 8 | 4 h Power BI (Avaliação) | Avaliação final | Teste prático: construir painel a partir de novo dataset em 2 h.<br>• Feedback detalhado. | Aprovação (≥ 70 %). | Teste entregue e aprovado. |
|   | 2 h Airflow (Consolidação) | Revisão final | Revisar conceitos, responder dúvidas, planejar próximos passos (ex.: certificação). | Plano de continuação. | Documento de roadmap. |

**Observações do Tutor**  
- **Prioridade alta**: Power BI recebe ≈ 4 h/semana; todas as atividades têm pré‑requisitos claros (SQL → modelo → DAX → visual).  
- **Airflow** avança gradualmente, com foco em prática real (ETL simples).  
- Cada marco exige **evidência concreta** (arquivo .pbix, código da DAG, logs ou screenshots).  
- Caso o desempenho em algum exercício fique < 70 %, será agendada uma sessão extra de revisão (≈ 1 h) antes de prosseguir.  

Boa jornada, Larissa! Estou à disposição para esclarecer dúvidas a cada etapa. 🚀

**Formando:** Pode montar o meu plano de estudos com essa disponibilidade?

**Tutor:** **Plano de Estudos – Larissa Moreira Prado**  
*Objetivo:* Analista de Dados Júnior  
*Disponibilidade:* 6 h / semana (4 h Power BI | 2 h Apache Airflow)  

| Semana | Horas | Tópico (pré‑requisito) | Atividade & objetivo | Marco de progresso | Evidência exigida |
|--------|------|------------------------|----------------------|--------------------|-------------------|
| 1 | 4 h | Power BI – Conexão e modelo | • Aula curta (video + slides) sobre importação de dados e modelagem relacional usando SQL (intermediário).<br>• Exercício: conectar ao banco IFES e criar dataset. | Dataset conectado e modelo básico criado. | Arquivo .pbix + captura de tela da conexão. |
|   | 2 h | Airflow – Instalação | • Instalar Docker + Airflow (modo “local”).<br>• Tutorial “Hello DAG”. | UI do Airflow acessível e DAG “Hello” rodando. | Print da UI com DAG em “success”. |
| 2 | 4 h | Power BI – Relacionamentos & DAX básico | • Construir chaves, cardinalidade.<br>• Medidas simples (SUM, COUNT). | Modelo relacional completo; 3 medidas DAX. | .pbix com modelo + medidas. |
|   | 2 h | Airflow – DAG de extração | • DAG que lê tabela SQL → CSV. | CSV gerado automaticamente. | Código da DAG + log de execução. |
| 3 | 4 h | Power BI – DAX avançado (tempo & filtros) | • Funções TIMEINTELLIGENCE, CALCULATE.<br>• Exercício: KPI de matrículas mensais YoY. | KPI pronto no relatório. | .pbix com KPI + screenshots. |
|   | 2 h | Airflow – Operadores Python & Bash | • PythonOperator executando script pandas de limpeza. | Script integrado e logs limpos. | Código da DAG + script .py. |
| 4 | 4 h | Power BI – Visualizações avançadas | • Bookmarks, Tooltips, Drill‑through.<br>• Projeto beta: painel de indicadores de matrícula. | Versão beta publicada. | Link/arquivo .pbix + vídeo ≤ 2 min demonstrando interatividade. |
|   | 2 h | Airflow – Hooks (Postgres, S3 simulado) | • Configurar PostgresHook e salvar CSV em “bucket” local. | Conexão testada e arquivo salvo. | Código da DAG com hooks + screenshot. |
| 5 | 4 h | Power BI – Interatividade e refinamento | • Slicers, filtros sincronizados, temas. <br>• Revisar painel beta. | Painel finalizado e interativo. | .pbix final + gravação curta. |
|   | 2 h | Airflow – Alertas e monitoramento | • Email alert (SMTP dummy) e visualização de logs. | Alertas disparados ao falhar. | Screenshot do e‑mail de teste. |
| 6 | 4 h | Power BI – Revisão geral | • Exercício corretivo (todos os tópicos).<br>• Correção com feedback. | Nota ≥ 80 % no exercício. | Exercício entregue e corrigido. |
|   | 2 h | Airflow – Deploy completo | • DAG completa: ETL → limpeza → upload → trigger Power BI refresh (simulado). | Pipeline sem erros. | Log completo + .pbix atualizado. |
| 7 | 4 h | Power BI – Projeto final (portfólio) | • Construir painel completo: indicadores + análise de churn (dados simulados). | Projeto pronto para portfólio. | .pbix + README no GitHub/LinkedIn. |
|   | 2 h | Airflow – Integração ao projeto | • Integrar DAG ao fluxo do projeto final. | Workflow documentado. | Código da DAG + README. |
| 8 | 4 h | Power BI – Avaliação prática | • Teste: criar painel a partir de novo dataset em 2 h.<br>• Feedback detalhado. | Aprovação ≥ 70 %. | Teste entregue e aprovado. |
|   | 2 h | Airflow – Consolidar & próximo passo | • Revisão de dúvidas, plano de continuidade (certificação, projetos avançados). | Roadmap final. | Documento de roadmap. |

**Regra de adaptação (F5):**  
- Se o desempenho em qualquer exercício < 70 %, agendar + 1 h de revisão antes de avançar.  
- Se houver domínio rápido, permitir avançar ao próximo módulo sem perder a carga horária (redistribuir a hora extra em prática.  

Boa jornada, Larissa! 🚀

**Formando:** Aprovo o plano. Pode dar a primeira aula de Power BI, sobre modelagem dimensional?

**Tutor:** **Aula 1 – Modelagem Dimensional no Power BI**  
*Objetivo:* compreender os componentes de um modelo dimensional (fatos, dimensões, esquemas estrela e snowflake) e aplicar esses conceitos ao painel de indicadores de matrícula.

---

### 1. Conceitos chave  

| Conceito | O que é | Por que importa |
|----------|---------|-----------------|
| **Fato** | Tabela contendo medidas quantitativas (ex.: número de matrículas, receitas). | É o “núcleo” da análise; as medidas são agregadas (SUM, COUNT, AVG). |
| **Dimensão** | Tabela descritiva que categoriza os fatos (ex.: **Aluno**, **Curso**, **AnoLetivo**, **Unidade**). | Fornece contextos de filtro e permite drill‑through. |
| **Esquema Estrela** | Fato no centro, ligado diretamente a várias dimensões “planas”. | Simplicidade, performance ótima no Power BI. |
| **Esquema Snowflake** | Dimensões normalizadas em sub‑dimensões (ex.: **Curso → Departamento**). | Reduz redundância, mas pode acrescentar joins e impactar desempenho. |

---

### 2. Boas práticas de modelagem  

1. **Granularidade única** – Defina claramente o nível de detalhe do fato (ex.: “uma linha = matrícula de um aluno em um curso, em um semestre”).  
2. **Chaves substitutas (surrogate keys)** – Use IDs numéricos autogerados nas dimensões; evite chaves compostas.  
3. **Evite colunas calculadas no fato** – Mantenha as medidas nas medidas DAX, não nos dados brutos.  
4. **Nomeie objetos de forma clara** – `Dim_Aluno`, `Fact_Matricula`.  
5. **Relacionamentos unidirecionais** – No Power BI, mantenha a direção de filtro “both” apenas quando necessário.  
6. **Documente** – Crie um dicionário de dados (campo, descrição, tipo, origem).  

---

### 3. Exemplo prático – Indicadores de matrícula  

- **Fact_Matricula**  
  - `MatriculaID` (PK)  
  - `AlunoID` (FK)  
  - `CursoID` (FK)  
  - `AnoLetivoID` (FK)  
  - `DataMatricula`  
  - `ValorMensalidade`  

- **Dim_Aluno**  
  - `AlunoID` (PK)  
  - `Nome`, `Genero`, `DataNascimento`, `Regiao`  

- **Dim_Curso**  
  - `CursoID` (PK)  
  - `NomeCurso`, `Nivel (Grad, Pos)`, `DepartamentoID`  

- **Dim_Departamento** (snowflake)  
  - `DepartamentoID`, `NomeDepto`  

- **Dim_AnoLetivo**  
  - `AnoLetivoID`, `Ano`, `Semestre`  

Com esse modelo, podemos criar KPIs como “Matrículas por região”, “Crescimento YoY por curso” e “Revenue por nível de curso”.

---

### 4. Atividade prática  

1. Baixe o arquivo **simulado_Matricula.xlsx** (contém tabelas: `Matricula`, `Aluno`, `Curso`, `Departamento`, `AnoLetivo`).  
2. Importe‑as ao Power BI Desktop.  
3. Crie as tabelas de dimensão e a tabela fato conforme o modelo acima (use **Gerenciar Relacionamentos**).  
4. Defina chaves substitutas (coluna `ID` em cada dimensão).  
5. Salve o arquivo como **Aula1_ModeloDimensional.pbix** e exporte um screenshot do diagrama mostrando as relações estrela.  

**Entrega:** .pbix + screenshot (máx. 500 KB) até o final da semana 1.  

Boa modelagem, Larissa! 🚀

**Formando:** Corrija este exercício. Enunciado: O que é uma tabela fato num modelo dimensional? Minha resposta: É a tabela que registra os eventos do negócio, como vendas, com medidas numéricas e chaves para as dimensões.

**Tutor:** **Veredito:** Sua resposta está **correta**.  

**Pontos positivos (o que está certo):**  
1. **Identificação da natureza da tabela fato** – Você apontou que ela “registra os eventos do negócio”, que é a definição central de fato.  
2. **Presença de medidas numéricas** – Indicou que contém “medidas numéricas”, que são os valores a serem agregados (ex.: quantidade, valor, lucro).  
3. **Chaves para as dimensões** – Mencionou que possui “chaves para as dimensões”, que são os foreign keys que ligam o fato às tabelas dimensionais.

**O que pode ser complementado ou ajustado (para aprofundar):**  
- **Granularidade** – É importante explicitar que a tabela fato deve ter uma granularidade única e bem definida (ex.: “uma linha = uma venda individual” ou “uma matrícula por semestre”).  
- **Tipos de tabelas fato** – Existem fatos transacionais (ex.: vendas, matrículas) e fatos acumulados/periodic (ex.: estoque final, metas).  
- **Chaves substitutas** – Embora as chaves para dimensões sejam necessárias, recomenda‑se usar chaves substitutas (surrogate keys) nas dimensões para garantir consistência e desempenho.  
- **Ausência de atributos descritivos** – Normalmente a tabela fato contém apenas medidas e chaves; atributos descritivos devem ficar nas dimensões, evitando redundância.  

**Sugestão de resposta ampliada (exemplo):**  
> “A tabela fato representa o núcleo do modelo dimensional, armazenando cada ocorrência de um evento de negócio (ex.: cada venda ou matrícula) com sua granularidade definida. Ela contém apenas medidas numéricas que serão agregadas (quantidade, valor, etc.) e chaves estrangeiras que referenciam as tabelas dimensão. As dimensões trazem os atributos descritivos, enquanto o fato mantém os indicadores de desempenho.”  

Continue praticando a diferenciação entre fatos e dimensões nos seus modelos Power BI; isso consolidará a base para criar relatórios mais eficientes. 🚀

**Formando:** Corrija este exercício objetivo. Enunciado: Qual a cardinalidade entre as tabelas Produto (dimensão) e Vendas (fato)? (a) um para um (b) um para muitos (c) muitos para muitos. Minha resposta: (c)

**Tutor:** **Veredito:** sua resposta está **incorreta**.  

**Resposta correta:** (b) **um‑para‑muitos**.

### Por que a cardinalidade é um‑para‑muitos

- **Tabela Produto (dimensão)** contém um registro único para cada produto (ex.: Produto ID = 101, “Camiseta”).  
- **Tabela Vendas (fato)** registra cada ocorrência de venda. O mesmo produto pode aparecer em várias linhas de venda (ex.: Venda 1 → Produto 101, Venda 2 → Produto 101, Venda 3 → Produto 102, …).  

Portanto, para cada registro da dimensão **Produto** há **muitos** registros correspondentes na tabela fato **Vendas**, enquanto cada linha da tabela fato aponta **para um único** produto. Essa relação caracteriza‑se como **1 (Produto) → N (Vendas)**.

#### Exemplo simples
| ProdutoID | Nome      |
|----------|-----------|
| 101      | Camiseta  |
| 102      | Caneca    |

| VendaID | ProdutoID | Quantidade |
|--------|-----------|------------|
| 1      | 101       | 2          |
| 2      | 101       | 1          |
| 3      | 102       | 4          |

O produto 101 aparece em duas linhas de Vendas → 1‑para‑muitos.

### Dica para evitar o erro

Ao analisar a cardinalidade, sempre pergunte:

1. **Quantos registros da tabela de dimensão podem aparecer em uma linha da tabela fato?**  
2. **Quantos registros da tabela fato podem referenciar o mesmo registro da dimensão?**

Se a resposta à segunda pergunta for “vários”, a relação é **um‑para‑muitos**. Só ocorre muitos‑para‑muitos quando **ambas** as tabelas podem ter múltiplas ocorrências entre si, caso que geralmente exige uma tabela associativa (bridge). 

Revisar essas perguntas antes de marcar a alternativa ajuda a identificar a cardinalidade correta. 🚀

**Formando:** Vamos encerrar a sessão de hoje.

**Tutor:** Foi ótimo acompanhar seu progresso hoje, Larissa! Continue praticando os exercícios e desenvolvendo o modelo dimensional no Power BI. Se precisar de mais ajuda, é só chamar. Boa jornada e até a próxima!

## Sessão 2

**Formando:** Voltei para continuar. Onde paramos?

**Tutor:** Na última sessão revisamos dois exercícios de modelagem dimensional:

1. **Definição de tabela fato**  
   - Sua resposta estava correta: “registra os eventos do negócio, com medidas numéricas e chaves para as dimensões”.  
   - Complementamos com detalhes sobre granularidade, tipos de fatos, uso de chaves substitutas e a separação de atributos descritivos nas dimensões.

2. **Cardinalidade entre Produto (dimensão) e Vendas (fato)**  
   - Você respondeu **(c) muitos‑para‑muitos**, mas a resposta correta é **(b) um‑para‑muitos**.  
   - Explicamos que um produto pode aparecer em várias linhas da tabela de fatos (vendas), enquanto cada linha de venda referencia apenas um produto.  
   - Demos uma dica prática para identificar cardinalidades: analisar quantos registros da dimensão podem ser referenciados por várias linhas da tabela fato.

**Próximos passos sugeridos**  
- Consolidar o conceito de **granularidade** nas tabelas fato, pois ele influencia diretamente o desenho do modelo.  
- Criar um pequeno modelo no Power BI que inclua as tabelas **Produto** (dimensão) e **Vendas** (fato) e praticar a construção de relacionamentos 1‑N.  
- Resolver um exercício prático de criação de **medidas** (ex.: total de vendas, quantidade vendida) usando DAX, para aplicar o que vimos sobre fatos e dimensões.

Estou pronta para dar a aula sobre granularidade ou propor um exercício de DAX, conforme sua preferência. Como gostaria de prosseguir?

**Formando:** Errei a questão de cardinalidade na última sessão. Quero revisar esse ponto antes de avançar; ajuste o plano se for preciso.

**Tutor:** **Diagnóstico da lacuna – Cardinalidade (dimensão × fato)**  
Larissa demonstrou compreensão parcial de modelagem dimensional, mas errou a questão sobre cardinalidade (identificou “muitos‑para‑muitos” em vez de “um‑para‑muitos”). Isso indica que ainda não consolida a relação entre chaves primárias da dimensão e chaves estrangeiras da tabela fato.

---

## Plano de Estudos – Revisão de Cardinalidade  

| Item | Detalhes |
|------|----------|
| **Pré‑requisitos** | • Conhecimento de chaves primárias e estrangeiras.<br>• Noções básicas de modelo dimensional (tabelas fato e dimensão). |
| **Objetivo** | Reconhecer e aplicar corretamente as cardinalidades 1‑N e N‑1 entre dimensões e fatos, justificando a escolha nos relacionamentos do Power BI. |
| **Atividades** | 1️⃣ **Aula teórica (≈ 45 min)** – Conceitos de cardinalidade, exemplos típicos (Produto ↔ Vendas, Cliente ↔ Transação).<br>2️⃣ **Exemplos guiados (≈ 30 min)** – Análise de um modelo simples no Power BI; identificar chaves e definir relacionamento.<br>3️⃣ **Exercício prático (≈ 60 min)** – Montar no Power BI um modelo com tabelas *Produto* (dimensão) e *Vendas* (fato), criar relacionamento correto e escrever uma breve justificativa. |
| **Cronograma sugerido** | - **Sessão 1**: Aula teórica + discussão de dúvidas.<br>- **Sessão 2**: Exercício guiado em ambiente Power BI (monitoramento ao vivo).<br>- **Sessão 3**: Exercício individual de revisão; entrega de arquivo *.pbix* e texto explicativo. |
| **Critérios de evidência** | • Arquivo *.pbix* entregue com relacionamento configurado como **1‑N** (dimensão → fato).<br>• Texto explicativo descrevendo a cardinalidade e justificando a escolha.<br>• Correção feita pelo mentor: 100 % de acerto nas respostas. Quando esses critérios forem atendidos, a habilidade “Cardinalidade entre dimensão e fato” será considerada adquirida. |

**Próximo passo:** Após a validação da evidência, avançaremos para os tópicos de granularidade e DAX, conforme o plano original.

**Formando:** Corrija este exercício de código. Enunciado: Escreva uma medida DAX para o ticket médio, dividindo o faturamento (soma de Vendas[Valor]) pelo número de pedidos distintos (Vendas[IdPedido]). Minha resposta: Ticket Médio = DIVIDE(SUM(Vendas[Valor]), DISTINCTCOUNT(Vendas[IdPedido]))

**Tutor:** **Avaliação da medida DAX**

| Item | Análise |
|------|---------|
| **Sintaxe** | A fórmula `Ticket Médio = DIVIDE(SUM(Vendas[Valor]), DISTINCTCOUNT(Vendas[IdPedido]))` está sintaticamente correta e pode ser criada sem erro no Power BI. |
| **Lógica / Resultado esperado** | `SUM(Vendas[Valor])` agrega o faturamento total no contexto corrente. `DISTINCTCOUNT(Vendas[IdPedido])` conta quantos pedidos distintos estão presentes no mesmo contexto. O `DIVIDE` protege contra divisão por zero. O resultado corresponde ao **ticket médio por pedido** (valor médio gasto por pedido). |
| **Boas práticas** | • **Uso do `DIVIDE`** – excelente escolha, evita erros de divisão por zero. <br>• **Nome da medida** – o nome “Ticket Médio” é claro; se preferir, pode acrescentar a unidade (`Ticket Médio (R$)`) ou usar *camelCase* (`TicketMedio`) para seguir convenções internas. <br>• **Contexto de filtro** – a medida funciona corretamente na maioria dos cenários (por produto, por período, por cliente etc.). Em casos onde se deseja **ignorar filtros sobre `IdPedido`** (por exemplo, ao analisar itens de um único pedido), seria necessário envolver `CALCULATE` com `ALL(Vendas[IdPedido])`. |
| **Possível refinamento** | Uma alternativa que deixa explícita a agregação por pedido é: <br>`Ticket Médio = AVERAGEX(VALUES(Vendas[IdPedido]), CALCULATE(SUM(Vendas[Valor])))` <br>Esta versão calcula a soma por pedido e depois faz a média, produzindo o mesmo resultado e garantindo que outras colunas não influenciem o denominador. Contudo, a medida original já entrega o resultado esperado e é mais simples. |
| **Conclusão** | **A medida está correta** e segue boas práticas essenciais (uso de `DIVIDE`). Pequenas melhorias de nomenclatura ou de tratamento de filtros podem ser adotadas conforme o padrão de codificação da equipe, mas não são obrigatórias para que a medida funcione. |

**Feedback breve (≤ 300 palavras)**  
Larissa, sua medida está correta! Você usou `DIVIDE` adequadamente, evitando erro de divisão por zero, e combinou `SUM` com `DISTINCTCOUNT` para obter o ticket médio por pedido. O nome “Ticket Médio” é claro; se quiser padronizar, pode acrescentar a unidade ou usar um estilo de nomenclatura interno. Em cenários onde seja necessário ignorar filtros sobre `IdPedido`, considere envolver a expressão em `CALCULATE` com `ALL(Vendas[IdPedido])`. Uma alternativa equivalente é usar `AVERAGEX` sobre `VALUES(Vendas[IdPedido])`, mas sua solução já cumpre o objetivo de forma simples e eficiente. Continue assim!

**Formando:** Agora me dê uma aula introdutória de Apache Airflow.

**Tutor:** **Aula Introdutória – Apache Airflow**  
*Formanda: Larissa Moreira Prado (f01)*  

---  

### 1. Conceito geral  
Apache Airflow é uma plataforma de orquestração de workflows. Ele permite declarar **pipelines de dados** como código (Python), controlar dependências, agendar execuções e monitorar o progresso via UI. Cada pipeline é um **DAG** (Directed Acyclic Graph), ou seja, um grafo dirigido sem ciclos onde os nós são tarefas e as setas são dependências.

### 2. Arquitetura básica  
- **Scheduler**: verifica o Metadata DB a cada minuto, identifica DAGs que devem iniciar e cria “runs”.  
- **Executor**: executa as tarefas (local, Celery, Kubernetes, etc.). O Scheduler delega ao Executor.  
- **Web UI**: interface web para visualizar DAGs, logs, status e disparar runs manuais.  
- **Metadata DB**: armazena a definição dos DAGs, histórico de execuções, estados das tarefas e variáveis. Normalmente PostgreSQL ou MySQL.

### 3. DAGs e definição em Python  
Um DAG é um objeto `airflow.models.DAG`. Dentro do arquivo *.py* você declara o DAG e, logo depois, as tarefas (Operators) que o compõem. O código é puro Python, então você pode usar funções, loops e condicionais para gerar dinamicamente tarefas.

### 4. Principais Operators  
- **BashOperator** – executa comandos de shell.  
- **PythonOperator** – chama uma função Python.  
- **DummyOperator** – tarefa “no‑op”, útil para marcar pontos de sincronização.  
- **BranchPythonOperator**, **EmailOperator**, etc., para casos mais avançados.

### 5. Agendamento  
O parâmetro `schedule_interval` aceita crontab, `@daily`, `@hourly`, ou `timedelta`. Se `None`, o DAG só roda manualmente.

### 6. Exemplo simples (duas tarefas)

```python
# dags/simple_example.py
from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.bash import BashOperator
from airflow.operators.python import PythonOperator

default_args = {
    "owner": "larissa",
    "depends_on_past": False,
    "retries": 1,
    "retry_delay": timedelta(minutes=5),
    "start_date": datetime(2024, 1, 1),
}

def hello():
    print("👋 Olá, Airflow!")

with DAG(
    dag_id="exemplo_dois_passos",
    default_args=default_args,
    schedule_interval="@daily",   # roda todo dia
    catchup=False,
) as dag:

    t1 = BashOperator(
        task_id="list_files",
        bash_command="ls -la $AIRFLOW_HOME/dags"
    )

    t2 = PythonOperator(
        task_id="saudacao",
        python_callable=hello,
    )

    t1 >> t2   # t2 depende da conclusão de t1
```

### 7. Testando localmente  
1. **Instalação rápida**: `pip install apache-airflow==2.*` (siga a doc para init DB).  
2. **Inicializar DB**: `airflow db init`.  
3. **Criar usuário**: `airflow users create --username larissa --firstname Larissa --lastname Prado --role Admin --email larissa@example.com`.  
4. **Colocar o arquivo acima em `$AIRFLOW_HOME/dags/`.**  
5. **Verificar DAG**: `airflow dags list` (deve aparecer `exemplo_dois_passos`).  
6. **Rodar teste**: `airflow dags test exemplo_dois_passos 2024-11-27`. O console exibirá logs das duas tarefas.  
7. **UI**: `airflow webserver --port 8080` e `airflow scheduler` em outro terminal; abra `http://localhost:8080` para observar o DAG, mudar parâmetros e visualizar logs.

---  

**Próximos passos:** experimente acrescentar um `DummyOperator` entre as duas tarefas e explore `BranchPythonOperator` para caminhos condicionais. Quando estiver confortável, avançaremos para integração com bancos de dados (PostgresOperator) e parametrização via Variables. Boa prática: versionar seus DAGs no Git!

**Formando:** Corrija este exercício. Enunciado: O que é uma DAG no Airflow? Minha resposta: É um grafo acíclico dirigido que define as tarefas de um fluxo e as dependências entre elas, com o agendamento de execução.

**Tutor:** **Avaliação da resposta – “O que é uma DAG no Airflow?”**

| Critério | Avaliação |
|----------|-----------|
| **Precisão conceitual** | A aluna descreveu corretamente que **DAG** significa *Directed Acyclic Graph* (grafo dirigido acíclico) e que ele “define as tarefas de um fluxo e as dependências entre elas”. Essa parte está correta. |
| **Cobertura de aspectos essenciais** | Falta mencionar que, no Airflow, a DAG **é declarada como um objeto Python** (classe `airflow.models.DAG`) e que esse objeto contém **parâmetros de configuração** – como `schedule_interval`, `default_args`, `catchup`, `start_date`, etc. – que orientam o agendamento e o comportamento das execuções. |
| **Clareza e completude** | A frase “com o agendamento de execução” indica que a DAG possui um agendamento, mas não explica que o agendamento é definido por `schedule_interval` e que o Scheduler do Airflow interpreta esse valor para gerar *runs*. Também não foi ressaltado que a DAG **não contém código de execução**, apenas referencia *operators* (tarefas) que são executados pelo Executor. |
| **Concisão** | A resposta está bem curta, mas a concisão não compromete a correção; ainda assim, incluir os itens acima enriqueceria a definição. |

**Feedback objetivo (≈ 150 palavras)**  

Larissa, sua definição capturou o núcleo da ideia: uma DAG no Airflow é de fato um grafo dirigido acíclico que modela as tarefas e suas dependências. Para torná‑la completa, lembre‑se de acrescentar que, no Airflow, a DAG **é um objeto Python** criado em um arquivo *.py* dentro da pasta `dags/`. Esse objeto recebe parâmetros como `schedule_interval` (cron ou presets), `default_args` (owner, retries, start_date, etc.) e outros que controlam o agendamento e a execução. As tarefas propriamente ditas são representadas por *operators* associados ao DAG, e o Scheduler usa a definição da DAG para disparar *runs* nos horários configurados.  

**Próximo passo:** crie um pequeno DAG (ex.: um `BashOperator` que lista arquivos seguido de um `PythonOperator` que imprime “Olá”). Salve o arquivo em `$AIRFLOW_HOME/dags/` e teste com `airflow dags test <dag_id> <data>`. Envie a captura de tela da UI mostrando o DAG e o log das duas tarefas para validação. Boa prática: versionar o código no Git.

**Formando:** Sugira um projeto prático de Power BI que eu possa colocar no meu portfólio.

**Tutor:** **Projeto Power BI – “Painel de Desempenho Acadêmico do Campus Serra”**  

**Tema**  
Analisar a evolução da matrícula, retenção e evasão de cursos de graduação e técnico no IFES – Campus Serra, gerando insights para gestores de ensino.

**Fontes de dados**  
1. **Banco SQL** (PostgreSQL/MySQL) – tabelas : `alunos`, `matriculas`, `cursos`, `historico_matricula`.  
2. **CSV público** – Dados de indicadores nacionais de educação (IBGE/INEP) para benchmark.  
3. **Python (pandas)** – script opcional para limpeza de colunas “data de ingresso” e cálculo de idade.

**Etapas end‑to‑end**  

| Etapa | O que fazer (Power BI / Complementos) |
|------|----------------------------------------|
| **Ingestão/ETL** | • Conexão ao banco via *SQL Server connector*; <br>• Importação do CSV; <br>• No Power Query, transformar tipos, remover duplicidades e criar tabelas “Dimensões” (Ano, Curso, Semestre). |
| **Modelagem** | • Relacionar `Matriculas` → `Alunos` (1:N) e `Matriculas` → `Cursos` (N:1); <br>• Definir *star schema*; <br>• Marcar colunas de data como *Date* para calendário. |
| **Medidas DAX** (mínimo 3) | 1. **Taxa de Retenção** = DIVIDE([Alunos Ativos], [Alunos Iniciados]); <br>2. **Crescimento Matrícula YoY** = CALCULATE([Qtd Matrículas], SAMEPERIODLASTYEAR('Calendario'[Data])); <br>3. **Evasão %** = 1 – [Taxa de Retenção]. |
| **Visualizações (4 páginas)** | 1. Visão geral – KPI’s (Matrículas, Retenção, Evasão). <br>2. Análise por curso – barras empilhadas + slicer de semestre. <br>3. Tendência temporal – linhas de crescimento YoY e comparativo nacional. <br>4. Drill‑through de aluno – detalhes de histórico e notas. |
| **Publicação** | • Publicar no Power BI Service (workspace “Portfólio”). <br>• Definir *row‑level security* (opcional). |

**Tecnologias complementares**  
- **Python script** dentro do Power Query para gerar a coluna “Idade na matrícula”.  
- **Git** para versionar o .pbix, scripts *.py* e o README (branch `feature/painel_academico`).  

**Entregáveis**  
1. Arquivo **Dashboard.pbix**.  
2. Repositório GitHub com: <br> • README (objetivo, fontes, passos de ETL, DAX usadas). <br> • Scripts Python. <br> • Screenshots das 4 páginas.  
3. PDF de *Storytelling* (2 páginas) explicando insights para a diretoria.  

**Como avança a lacuna de Power BI**  
- **Modelagem relacional** e uso de *star schema* elevam a competência de nível básico a intermediário.  
- Criação de **medidas DAX** e **KPIs** demonstra domínio de cálculos avançados.  
- **Power Query + Python** integra habilidades de programação já consolidadas.  
- **Publicação e versionamento** reforçam boas práticas de entrega de projetos reais, essenciais para a vaga de Analista Júnior.  

---  

*Dica de portfólio*: inclua um vídeo curto (1 min) navegando o dashboard, destaque a história dos dados e apresente o link do GitHub. Isso evidencia tanto a análise quanto a capacidade de comunicação.

**Formando:** Vamos encerrar por hoje.

**Tutor:** Foi um prazer ajudar, Larissa! Qualquer dúvida ou nova necessidade, é só chamar. Boa sorte nos seus estudos e projetos de Power BI e Airflow. Até a próxima!
