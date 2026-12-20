# Auditoria operacional do NexoFlow | 03/12/2026

Este corte cruza código versionado, configuração observável, telas e evidências de execução. As sondagens externas ocorreram entre 14h20 e 14h35 de Belém. A matriz associa cada item observado à fonte e à verificação ainda necessária. Os artefatos comerciais originais e a configuração do servidor são mantidos nos canais privados da operação.

## Versões e autoridade de cada fonte

| Camada | Estado do corte | Evidência e limite |
| --- | --- | --- |
| Código padrão | `main` em `f8493ec40e91d1fd61fc06b62deb76e8278521d0`, `VERSION=1.5.64` | [Árvore auditada](https://github.com/felipetelesbarbosa/NexoFlow/tree/f8493ec40e91d1fd61fc06b62deb76e8278521d0). A branch tem 23 commits posteriores à tag 1.5.64. |
| Distribuição Windows | Release v1.5.64, publicada em 26/11 às 20h11. Tag `d521d1371c515e93f1a1ae1045cc531ad19fd664` | O SHA-256 dos dois ZIPs baixados coincide com o manifesto da release. A instalação em uso exige leitura no PC e identificação da tarefa correspondente. [Release](https://github.com/felipetelesbarbosa/NexoFlow/releases/tag/v1.5.64) |
| Interface em produção | R6.8 na v30 e R6.9 na v34 | Capturas, PDFs e recibos de 03/12. Versão da interface e revisão comercial têm ciclos diferentes. |
| Coletores FARMA | R6.9.4 em homologação e produção segundo o recibo das 13h44 | A consulta do commit `02e8b9f7ebf6b95ef8575e7d7558e0b257b15bf9` retornou HTTP 422 no repositório NexoFlow. Falta uma origem Git reproduzível com manifestos, digest e identificação de configuração por serviço. |
| Publicação comercial | v34 na evidência de produção das 13h44, revisão `2d716957-373c-5334-85f2-a23975168285` | A última conciliação daquele recibo ocorreu às 13h37. A READY corrente após esse corte exige leitura autorizada do publicador. |
| Recompra FARMA | Execução #3883 em produção em 03/12, concluída às 13h29. Resultado comercial parcial | 54 aplicações, 50 contatos com escrita na Weni, 50 inclusões, 8 remoções e 931 pendências. O sucesso técnico do n8n confirma a execução do workflow. O recibo comercial confirma quais resultados foram aceitos. |
| Ponte de Operações | Repositório privado em `1fa0bcdb5aa5ed06874cecfc48edf83c01b7745f` | A última consulta de estado encontrada no GitHub terminou em sucesso na noite de 30/11. Falta um resumo contemporâneo da v34 para verificar por essa fonte. [Operações](https://github.com/felipetelesbarbosa/NexoFlow-Operacoes) |

## Veredito Windows e nuvem

| Funcionalidade | Responsabilidade comprovada | Contingência e condição de compatibilidade |
| --- | --- | --- |
| Anúncios e leitura do Métricas FARMA | Coletores Linux e Central na VPS nos recortes dos recibos | O Windows tem coleta Meta nativa e Analytics no pacote. Uma execução Windows sobre o mesmo destino exige conferir perfil, titular da escrita e contrato da revisão. |
| Recompra FARMA | O executor em nuvem gravou na Weni e publicou confirmação em #3883 | Windows 1.5.64 oferece o aplicativo avulso e a etapa do Noturno. Antes de qualquer uso no mesmo projeto, obter o proprietário vigente da escrita, o checkpoint confirmado e a evidência de exclusão mútua entre os dois executores. |
| Chats, Transferências e Incremental FARMA | Rotinas de nuvem com evidências por período. Conferir a versão publicada de cada workflow | Modelo de integração, cadência esperada e execução efetiva são campos separados no catálogo. A leitura incremental de pedidos representa uma etapa da cadeia, com aceites próprios. |
| Analytics comercial e fechamento de 00h10 | A origem de cada escrita precisa do recibo atribuído ao processo. O material de 03/12 confirma a execução avulsa da Recompra e a revisão READY | Manter o procedimento Windows como candidato de contingência. O fechamento integral na nuvem depende do recibo de ponta a ponta, da tarefa local e da prova de exclusão mútua nos dois sentidos. |
| Planilha, Terminal, consultas, diagnósticos e conectores legados | Continuam disponíveis conforme o perfil e a instalação Windows. O inventário descreve cada modo e suas dependências | Use o comando e a revisão correspondentes para manutenção e contingência. |
| Pets Líder, Home Center, Supermercado | Código, superfícies ou escopos por segmento constam da matriz | Regras e evidências FARMA têm perímetro próprio. Exigir prova independente por segmento para leitura, automação e publicação. |

## Divergências com impacto

| ID | Divergência e efeito | Correção ou verificação | Estado neste corte |
| --- | --- | --- | --- |
| D01 | README do Hub na `main` descrevia fixtures como a operação vigente e Métricas desabilitado | Identificar esse trecho como o piloto Linux versionado e ligar o README às evidências comerciais atuais | Documentação corrigida neste PR |
| D02 | SHA da R6.9.4 ausente da consulta GitHub. Um build de `main` tem origem diferente | Exportar a árvore efetivamente implantada com configuração sanitizada, manifestos de imagens e digest. Conferir comparação com `main`, abrir PR de reconciliação e reproduzir em homologação | Acesso à árvore implantada pendente |
| D03 | Conciliação de novembro acompanhava a revisão. Existia na v28, faltou na v30 e retornou na v31 | Priorizar o mês afetado e refazer a conciliação na nova revisão. Os recibos registram retomada automática nas v32 e v34. Conferir o comportamento ao mudar de mês, retomar e repetir, observando a mesma população de anúncios e pedidos | Recuperação comprovada até v34 no recibo |
| D04 | Cinco anúncios de destino indefinido deixaram 12 dias de mídia abertos | Conferir criativo/destino com evidência da data. Quatro ações externas de aplicativo e um vídeo de alcance ficaram fora da mensageria. Destinos conflitantes continuam em revisão | 30/30 dias em novembro na v34 |
| D05 | Recompra #3426 excedeu 32 MiB temporários; #3834 perdeu a resposta depois de uma gravação | O recibo registra transferência do índice a volume privado, releitura da Weni e retomada com a mesma chave de confirmação | Escrita retomada em #3883. Pendências comerciais e rodadas posteriores em aberto |
| D06 | Contratos anunciados de janela, fila e agenda descrevem superfícies diferentes | Correlacionar recepção, fila nativa, tarefa, workflow, heartbeat e resultado comercial pelo mesmo ambiente e corte | Dados vivos dependem de acesso autenticado |
| D07 | Branches e PRs ativos têm bases encadeadas, inclusive código com deploy relatado fora de `main` | Comparar a base de cada PR com seu pai, depois com a revisão implantada. Conferir escopo e CI antes de integrar. O #46 fica separado desta auditoria | Inventário de PRs incluído |
| D08 | SHA-256 dos PDFs R6.8 avulsos diferia daquele do recibo anterior | O ZIP v30 comprova os hashes dos PDFs e capturas. A comparação binária dos avulsos anteriores confirmou o prefixo original e metadados C2PA adicionados | Resolvida para os arquivos internos |
| D09 | Há uma venda válida de R$ 149,00 sem evidência do clique que abriu a conversa | Preservar a receita em Vendas e manter a atribuição pendente até obter vínculo individual e horário elegível | Pendente em Anúncios |
| D10 | Origem de execução Windows e snapshot comercial variam por PC e perfil | Identificar executável instalado, ação da tarefa, perfil, recibo, revisão e última execução no PC. Usar a tag da distribuição para comparar binários | Instalação e tarefa em uso sem acesso direto |
| D11 | A aba **Anúncios do Delivery** passou a expor CAC do período, distinto do contrato histórico de primeira compra de outros leitores | Fixar o dicionário e conferir as duas superfícies ao atualizar API, UI ou impressão | Recibo e relatórios R6.9 comprovam o CAC do período daquela interface |
| D12 | A ajuda do Terminal omitia comandos de histórico e PostgreSQL. O menu descartava retornos de pendência e erro | Corrigir a listagem e propagar o código da última opção | [PR Windows separado](https://github.com/felipetelesbarbosa/NexoFlow/pull/47) com regressão local |
| D13 | O timestamp mais recente do bucket R2 pode ser de metadados. O snapshot Restic mais recente observável por metadados é de 01/12 | Conferir os recibos de 02 e 03/12 e testar restauração isolada por serviço e estado auxiliar | Backup nativo da VPS tem evidência própria. Restic recente e restauração contemporânea seguem sem confirmação |
| D14 | O predicado de atenção na interface versionada inclui resultados parciais. O registro operacional R6 distingue pendência recuperável e falha grave | Comparar com um recibo parcial e um erro grave na interface implantada. Conferir fila nativa e contador do recorte no mesmo instante | Código público conferido. Execução autenticada no mesmo corte pendente |

## Como ler as evidências

`GitHub` identifica o contrato que pode ser revisado. `Configuração` identifica o serviço, alvo e agenda publicados. `Execução` identifica uma tentativa real. `Resultado validado` indica a conferência do resultado técnico ou comercial, conforme o texto do registro. Um estado pode ser parcial mesmo quando todas as páginas de uma fonte foram lidas. Lacunas indicam a evidência específica ainda necessária.

O escopo inclui 760 arquivos rastreados no SHA de partida. A árvore contém 136 arquivos em `app`, 24 em `comandos`, 28 em `scripts`, 108 em `hub`, 18 em `connectors` e 44 em `integrations`. As matrizes detalham as funcionalidades extraídas da árvore e dos recibos. Contêineres, configurações por perfil e workflows ativos sem exportação autenticada ficam com limites explícitos. A consulta GitHub retornou 43 branches, 66 tags e 65 releases. Os PRs abertos foram registrados com a base e SHA de cada candidata. Contagens publicadas em cortes diferentes devem conservar suas datas.

- [Guia de operação e responsabilidades](operacao.md)
- [Dicionário de métricas e verificações](metricas.md)

## Inventário por camada

A [matriz consolidada](inventario.tsv) reúne **545 registros classificados**. Um serviço pode aparecer sob mais de uma perspectiva. A soma conta registros de auditoria. O total de serviços ou workflows ativos depende da configuração autenticada.

| Camada | Registros | Relatório e matriz |
| --- | ---: | --- |
| Windows, opcionais e paridade | 326 | [Relatório](windows.md) · [Matriz](windows.tsv) |
| Central, Hub, Métricas e site | 112 | [Relatório](central.md) · [Matriz](central.tsv) |
| n8n, agendas e filas | 47 | [Relatório](automacoes.md) · [Matriz](automacoes.tsv) |
| Dados, publicação, Recompra e LGPD | 21 | [Relatório](dados.md) · [Matriz](dados.tsv) |
| Meta Ads e atribuição | 13 | [Relatório](meta.md) · [Matriz](meta.tsv) |
| Infraestrutura, Cloudflare e entrega | 26 | [Relatório](infra.md) · [Matriz](infra.tsv) |

- [Candidatas do GitHub no corte auditado](pull-requests.tsv)
- [Verificações executadas e evidências pendentes](verificacoes.md)
