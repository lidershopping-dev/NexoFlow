# Catálogo de componentes do NexoFlow

## Nuvem · revisão 169

No Delivery, centralize as abas quando couberem e preserve o acesso às extremidades na rolagem. Em Eventos Weni e Consumo de APIs, confira o espaçamento dos avisos e da paginação. Exiba o grupo “Aguardando conexão” somente se houver opções pendentes no seletor.

| Componente | O que consultar | Limite da leitura |
| --- | --- | --- |
| Hub e Elo | Infraestrutura → Recuperação da VPS, pelo gestor. Cabeçalho recolhível, detalhes por categoria, perguntas sobre disponibilidade e recuperação. | Uma porta acessível não atesta sucesso comercial. |
| Métricas Delivery | Pedidos, Produtos e Conversões em uma linha de abas com rolagem horizontal quando necessário. | Conversões mostra pedidos dos anúncios. Anúncios mantém a visão de mídia. |
| Delivery Home Center | Visão geral, Execuções, Eventos Weni, Consumo de APIs, manual, Sistemas e Integrações e Catálogo de APIs. | Chats por encerramento, Flows e Meta têm coberturas distintas. Sem medição não equivale a zero. |
| Mídia Pets | Conferir leitura, recibo, publicação e Métricas por ambiente. | Exigir duas coletas naturais consecutivas depois de uma mudança. |
| E-Commerce | Conferir origem, horário e cobertura de pedidos, preços, estoque e catálogo. | Compartilhamento autorizado de leitura não autoriza escrita cruzada. |

## Outras referências

Para recuperação e isolamento dos ambientes, consulte o [roteiro da nuvem](RECUPERACAO_DA_OPERACAO.md). As auditorias de datas anteriores documentam o histórico. A operação vigente exige conferir a revisão instalada, o inventário privado e a última leitura válida.

Guia de entrada para desenvolvimento e operação. Revisado em 15/12/2026. Confirme a revisão e o ambiente antes de aplicar procedimentos. A [Base Mestre](../planejamento/DIRETRIZES_E_CONHECIMENTO_NEXOFLOW.md) reúne decisões e a [auditoria operacional](../auditoria/README.md) dá acesso aos cortes datados. O repositório privado de operações mantém o inventário instalado e os recibos restritos.

| Componente | Código e contrato | Onde conferir e quem atua |
| --- | --- | --- |
| Windows e instalador | [Aplicativos](../../app), [comandos](../../comandos), [instalador](../../installer), [testes](../../tests/README.md) e [guia Windows](../README%20INSTALACAO.md). | Desenvolvimento confere CI, pacote e regressão. TI confere perfil, versão instalada, check-up e reversão no Windows. |
| Pedidos, clientes e identidade | [Contratos](CONTRATOS_E_EXCECOES.md), [pedidos](../PEDIDOS.md) e [histórico](../../hub/HISTORICO.md). | Desenvolvimento cruza regras por segmento, fonte oficial, vínculo, paginação, valores e cobertura. Operação consulta recibos e fila. |
| Recompra e Weni | [Recompra](../README%20RECOMPRA.md), [Weni](../README%20WENI.md) e [webhook em HML](../../hub/WEBHOOK_WENI_HML.md). | Operação confere a agenda no n8n, a elegibilidade, a gravação e o recibo de envio na fonte pertinente. |
| Hub, fila e processamento | [Serviço](../../hub/nexoflow_hub), [piloto Linux](../../hub/README.md), [migrações](../../hub/migrations) e [referências n8n](../../hub/n8n). | Dev e TI conciliam imagens, arquivos montados, configuração e schema. Compare a tarefa com o executor ativo e o recibo. |
| Central e Métricas | [Web](../../hub/central-web), [contrato da Central](../../hub/CENTRAL.md) e [dicionário de métricas](../auditoria/2026-12-03/metricas.md). | Operação confere ambiente, segmento, publicação no PostgreSQL, revisão servida e cobertura. |
| PostgreSQL, implantação e recuperação | [Auditoria de infraestrutura](../auditoria/2026-12-03/infra.md) e contratos privados de operação. | TI e operador autorizado conferem versão, READY, digest, mounts, permissões, backup, restauração e reversão. |
| iFood | Iniciativa futura registrada. A localização do frontend, a infraestrutura e a integração exigem evidências no inventário privado. | Produto e TI definem o escopo antes de qualquer ativação. |

```mermaid
flowchart TD
  A["Weni e API oficial"] --> B["Windows ou executor na VPS"]
  C["Agenda e execução no n8n"] --> B
  B --> D["PostgreSQL privado"]
  D --> E["NexoFlow Métricas"]
  B --> F["Recibos na Central"]
```

O executor e o escritor dependem do destino e do escopo da rotina. Consulte o [roteiro de auditoria estrutural](AUDITORIA_ESTRUTURAL.md) para confirmar a atribuição por segmento e ambiente. Artefatos históricos e o contrato do piloto mantêm seus próprios recortes.

## Hub e Elo | Revisão 186

Hub Web · Monitoramento → Elo reúne o acompanhamento administrativo e a qualidade das respostas. O assistente do Métricas usa o contexto da operação. Esta revisão se limita à Web.
