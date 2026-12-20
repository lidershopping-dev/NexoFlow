# Documentação do NexoFlow

O **NexoFlow Windows** atende **FarmaLíder e Pets Líder**, com aplicativos operacionais autônomos e dados separados. Confira [segmentos, campos e fluxos](SEGMENTOS%20E%20FLUXOS.md).

Comece pela [instalação](README%20INSTALACAO.md) e pelo [guia de operação](Documentacao%20NexoFlow.md).

Para conferir o destino, a agenda e o responsável de uma rotina, abra o [índice de auditorias](auditoria/README.md). O PostgreSQL privado recebe as publicações e o [NexoFlow Métricas](https://central.nexoflowhub.com.br/) é o painel oficial. Use o [guia do perfil FARMA](OPERACAO_WINDOWS_VPS.md) com a [decisão vigente da Base Mestre](planejamento/DIRETRIZES_E_CONHECIMENTO_NEXOFLOW.md#diretriz-vigente-em-15122026).

[Base Mestre de conhecimento e diretrizes](planejamento/DIRETRIZES_E_CONHECIMENTO_NEXOFLOW.md): arquitetura, contratos, estados, pendências e passagem Codex/Work.

O [catálogo de componentes](ai/CATALOGO_COMPONENTES.md) indica os pontos de entrada para Dev e TI. Para agentes, consulte o [contexto comum](ai/PROJECT_CONTEXT.md) e os [contratos operacionais](ai/CONTRATOS_OPERACIONAIS.md).

## Uso dos aplicativos

| Assunto | Guia |
| --- | --- |
| Rotina automática durante a madrugada | [NexoFlow Noturno](NOTURNO.md) |
| Contatos, pedidos e grupos na Weni | [NexoFlow Weni](README%20WENI.md) |
| Agentes de IA, Weni CLI, IA Manager e Flows (referência futura) | [Base de conhecimento Weni CLI e agentes](WENI%20CLI%20AGENTES%20E%20FLUXOS.md) |
| Importação de conversas e contatos | [NexoFlow Planilha](README%20DELIVERY.md) |
| Campanhas Farma D+25 e Pets D+30 | [NexoFlow Recompra](README%20RECOMPRA.md) |
| Comandos e diagnóstico | [NexoFlow Terminal](README%20TERMINAL.md) |

## Dados e integrações

- [Pedidos](PEDIDOS.md), [campos Weni](PEDIDOS%20WENI.md), [API FarmaLíder](FARMALIDER%20API.md) e [cadastro](CADASTRO%20FARMA.md).
- [Localização](geografia.md), [deduplicação Weni](deduplicacao_weni.md) e [Google Ads](GOOGLE%20ADS.md).

## Referências históricas de Sheets e Looker

Os guias abaixo documentam contratos e estados de suas versões. Para operação e aceite atuais, consulte Métricas e o PostgreSQL privado.

- [Ritmo HTTP e retomada da publicação 1.5.30](COTAS%20SHEETS%20HISTORICO%201.5.30.md).

- [Configuração do Google Sheets](GOOGLE%20SETUP.md) e [divisão em três arquivos](planilhas_separadas.md).
- [Continuações automáticas e capacidade do Sheets](CONTINUACOES.md).
- [Criação e retomada de continuações vazias](CORRECAO%20CRIACAO%20CONTINUACOES.md), incluindo a revisão pendente sob 1.5.25.
- [Fontes e indicadores do Data Studio](DATA%20STUDIO.md).

[Relatório técnico da otimização 1.5.12](RELATORIO%20OTIMIZACAO%201.5.12.md) — causas, benchmarks e limites da validação.

## Suporte e desenvolvimento

O código fica em `app/`, as rotinas em `comandos/` e os modelos em `configuracao/`. Instalação, empacotamento e validação ficam em `installer/`, `scripts/` e `tests/`.

[Proxy e rede](README%20PROXY.md) · [Antivírus](ANTIVIRUS%20E%20CONFIANCA.md) · [Ambiente de desenvolvimento](README%20VSCODE.md) · [Testes](../tests/README.md) · [Histórico de mudanças](../CHANGELOG.md) · [Versionamento](VERSIONAMENTO.md)

## Operação atual e planejamento

Consulte a [auditoria operacional Windows, nuvem e Métricas de 03/12/2026](auditoria/2026-12-03/README.md) para estados por componente, evidências, testes e lacunas.

A [integração Meta nativa](META%20ADS%20NATIVO.md) consulta as contas autorizadas diretamente no Analytics e no Noturno quando habilitada no perfil. [Webhook Weni](WENI%20WEBHOOK.md) e [webhook de pedidos](WEBHOOK%20PEDIDOS%20FUTURO.md) mantêm seus estados e requisitos específicos.

Use o [catálogo de planejamento](planejamento/README.md) para cronogramas e propostas, incluindo o plano de [histórico, atribuição e LTV](planejamento/HISTORICO_PEDIDOS_ATRIBUICAO_LTV.md). O [dicionário de métricas do Delivery](auditoria/2026-12-03/metricas.md) reúne as fórmulas conferidas na interface de produção.

A fonte do guia de operação é `docs/Documentacao NexoFlow.md`; seu [HTML](Documentacao%20NexoFlow.html) é gerado por `python scripts/build_documentation.py`. Edite o Markdown e regenere o HTML.

- [Diagnóstico somente leitura de pastas e permissões do histórico](DIAGNOSTICO%20ACESSOS%20HISTORICO.md): diferencia as autoridades OAuth/serviço sem substituir a instalação 1.5.27.

- [Analytics e histórico automático 1.5.31](ANALYTICS%20HISTORICO%20AUTOMATICO.md)

- [Otimização de intervalos do histórico — desenvolvimento posterior à 1.5.31](OTIMIZACAO%20INTERVALOS%20HISTORICO.md).

- [BI_Itens FARMA: APIs privadas, PostgreSQL e Data Studio](BI%20ITENS%20POSTGRESQL%20FARMA.md): contrato, testes e passagem ao Work; ativação pendente.

- [Prompt do Work: implantação e homologação BI_Itens PostgreSQL](PROMPT%20WORK%20BI%20ITENS%20POSTGRESQL.md).

- [Relatório técnico da integração BI_Itens PostgreSQL](RELATORIO%20BI%20ITENS%20POSTGRESQL.md).

- [Correção da visão API de doze campos, preservando Metabase](CORRECAO%20VISAO%20API%20BI%20ITENS.md).

## Histórico do backend PostgreSQL e do Data Studio

- [Migração Windows/PostgreSQL e comandos](MIGRACAO%20WINDOWS%20POSTGRESQL%20DATA%20STUDIO.md)
- [Catálogo de tabelas e fluxos](ESTRUTURA%20POSTGRESQL%20DATA%20STUDIO.md)
- [Relatório técnico](RELATORIO%20BACKEND%20DATA%20STUDIO.md)
- [Roteiro para o Work](PROMPT%20WORK%20POSTGRESQL%20DEFINITIVO.md)
