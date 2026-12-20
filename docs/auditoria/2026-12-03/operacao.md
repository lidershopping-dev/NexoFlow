# Diagnóstico, retomada e passagem de responsabilidade

Use o [resultado da auditoria](README.md) para identificar o corte. Para cada consulta, registre ambiente, segmento, intervalo, fuso, executor, versão do código, imagem ou pacote, versão publicada do workflow, publicação READY e último recibo. A mesma data pode ter várias revisões.

## Fluxos de dados

```mermaid
flowchart LR
  FL[API FarmaLíder] --> CO[Coleta e conciliação]
  WE[Weni Flows Chats e Datalake] --> CO
  MA[Meta Ads] --> CO
  WIN[Windows por perfil] --> PU[API publicadora]
  CO --> PU
  PU --> PG[(PostgreSQL revisão READY)]
  PG --> LE[Leitores autorizados]
  LE --> CE[Central e Métricas]
  LE --> LS[Looker via Apps Script]
  WIN --> SL[Sheets legado quando configurado]
```

A rota efetiva depende do perfil e do ambiente. A revisão READY funciona como ponteiro comercial. A Central lê fatos e projeções. O n8n agenda, dispara e registra tentativas. Publicação, conciliação comercial e confirmação de envio Weni têm recibos e pontos de falha próprios.

```mermaid
flowchart TD
  A[Aquisição no ambiente autorizado] --> B{Fonte completa ou retomável}
  B -->|Página pendente| C[Guardar cursor cobertura e causa]
  C --> D[Retomar o mesmo recorte e deduplicar]
  D --> B
  B -->|Conferida| E[Preparar revisão e manifesto]
  E --> F{Confirmação autoritativa}
  F -->|Confirmada| G[READY consultável no Métricas]
  F -->|Resposta perdida| H[Reconsultar UUID manifesto recibo e ponteiro]
  H --> F
  F -->|Divergente| I[Revisão necessária]
```

```mermaid
flowchart LR
  A[Registrar dono atual e checkpoint] --> B[Ensaiar em homologação]
  B --> C[Windows ocupa trava e Hub confirma bloqueio]
  C --> D[Hub ocupa trava e Windows confirma bloqueio]
  D --> E[Conferir retomada e recibo após perda de resposta]
  E --> F[Operação confirma transferência]
  F --> G[Ativar um executor por destino e segmento]
```

## Acessos e responsabilidades

| Responsabilidade | Fonte para conferir | Escopo esperado |
| --- | --- | --- |
| Operador Windows | Terminal do perfil e Agendador de Tarefas local | Instalação, comando, conta de execução e recibos daquele PC. |
| Operação Nuvem | Central **Execuções**, n8n **Executions**, ponte privada autorizada | Saúde e recibos por ambiente. Mudança de cadência, promoção e reversão seguem o procedimento de cada serviço. |
| Pessoa administradora da Central | **Gerenciar usuários** e configuração do provedor de acesso | Conferir papéis e concessões efetivas por ambiente e segmento. |
| Auditor de dados | Revisão e projeções por leitura no ambiente autorizado | Conferir totais, cobertura e chaves técnicas sanitizadas. |
| Operador PostgreSQL | Publicador, banco e backup autorizados | Conferir proprietário, migrações, confirmações e recuperação. |
| Responsável Weni | Projeto e versões publicadas de agenda, fluxo e template | Conferir edição, aceite, entrada em grupo e evidência de envio separadamente. |

## Conferir sem disparar carga

1. No Terminal Windows, use `nexo versao` e `nexo armazenamento postgres diagnosticar`. Registre o executável chamado, a revisão observada e o ambiente. No Agendador, consulte tarefa, última execução, resultado e próxima rodada. Para a Recompra e o Noturno, confirme também o checkpoint, o proprietário da escrita e a última tentativa.
2. Na Central, selecione ambiente e segmento, abra **Execuções**, filtre pelo período e obtenha o recibo. Diferencie `Sucesso*` com pendência recuperável de uma falha que deve aparecer em **Exigem atenção**. Use as rotas de leitura e o contrato OpenAPI publicados no mesmo ambiente.
3. No n8n, abra a execução correspondente. Correlacione modo de disparo, início do workflow, corte consultado, fim e recibo do Hub. Compare o acionador publicado com o JSON versionado. Se o histórico for descartado, use o evento sanitizado de execução e o recibo da aplicação.
4. Consulte a READY pelo publicador autorizado. Confira revisão, versão, manifesto e recibo. Se uma resposta de escrita tiver sido perdida, releia a confirmação autoritativa e, na Recompra, reconcilie o grupo e os campos na Weni antes de retomar. Preserve reservas, estados e confirmação anterior.
5. Compare o mesmo recorte na API e no Métricas. Na impressão, confira títulos, cobertura, legibilidade, número de páginas e hash do PDF final. Dados privados ficam na operação. O Git registra referências e evidências agregadas.

## Reversão e restauração

- Preserve imagem, Compose, configuração montada, volume, checkpoint e último recibo. A reversão troca o componente afetado pelo digest anterior já registrado. Verifique compatibilidade de contrato e schema no ambiente de teste antes da troca.
- Restaure banco e estado auxiliar em ambiente isolado com acesso ao destino comercial desligado. Confira manifesto, hashes, migração, integridade SQLite/PostgreSQL, cardinalidade, revisão ativa e retomada do cursor. O teste deve ser registrado por componente e data.
- Reabra apenas a etapa necessária, sob a trava do destino. Para falhas de origem, use o cursor da primeira página incompleta e o orçamento da própria rotina. Reserve casos ambíguos e obtenha novo recibo antes de afirmar que a carga avançou.
- Consulte os roteiros de cada projeto. [Windows/VPS](../../OPERACAO_WINDOWS_VPS.md) · [Hub](../../../hub/README.md) · [Operações](https://github.com/felipetelesbarbosa/NexoFlow-Operacoes)
