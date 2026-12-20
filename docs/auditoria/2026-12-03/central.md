# Central, Hub, site e Métricas

Corte da verificação pública em **03/12/26 às 14:26 de Belém**. No repositório oficial a `main` apontava para `f8493ec40e91d1fd61fc06b62deb76e8278521d0`. Há evidência de Métricas em produção com a interface R6.9, coletores R6.9.4 e revisão financeira v34. A `main` sozinha reproduz uma interface mais antiga. O GitHub do projeto devolveu HTTP 422 para o commit `02e8b9f7ebf6b95ef8575e7d7558e0b257b15bf9` informado pelo recibo. A reprodução exata requer o commit acessível, o manifesto dos assets e os digests dos serviços. [Main auditada](https://github.com/felipetelesbarbosa/NexoFlow/tree/f8493ec40e91d1fd61fc06b62deb76e8278521d0) · [Central na main](https://github.com/felipetelesbarbosa/NexoFlow/blob/f8493ec40e91d1fd61fc06b62deb76e8278521d0/hub/CENTRAL.md)

## O que abriu

| Superfície | Resultado direto desta conferência | Alcance |
| --- | --- | --- |
| nexoflowhub.com.br | 308 para www.nexoflowhub.com.br, que respondeu 200 e contém link para a Central | Site institucional público. O favicon apontado no HTML respondeu 200, Content-Type image/png e assinatura de arquivo PNG válida. |
| Central de produção e de homologação | Em ambas, seis GETs de leitura retornaram 302 para o login do Cloudflare Access | Raiz, favicon da Central, caminho do Swagger, sessão e JSON dos contratos de Hub e Central. A aplicação por trás do Access requer uma sessão individual com escopo. |
| Sessão autenticada de produção | O recibo de 03/12 às 13:44:43 vincula a captura de detalhes e os documentos de Anúncios à READY v34 | Evidência entregue pelo operador. Nesta auditoria não houve acesso a dados autenticados da VPS ou das aplicações. |
| Participação na implantação | PRs #16 e #17 tratam de convites e papéis, #21 das abas e busca, #22 da separação Delivery/iFood e #44 da integração operacional. Permaneciam abertos durante a consulta. | Um PR aberto não identifica qual revisão de um componente está em execução. |

[Site](https://www.nexoflowhub.com.br/) · [Central](https://central.nexoflowhub.com.br/) · [Homologação](https://central-hml.nexoflowhub.com.br/) · [Papéis](https://github.com/felipetelesbarbosa/NexoFlow/pull/17) · [Abas](https://github.com/felipetelesbarbosa/NexoFlow/pull/21) · [Delivery e iFood](https://github.com/felipetelesbarbosa/NexoFlow/pull/22) · [Integração com a READY](https://github.com/felipetelesbarbosa/NexoFlow/pull/44)

## Aplicações, papéis e fronteiras de escrita

Na `main`, a Central oferece Visão geral, Execuções, Eventos Weni, Consumo de APIs, Infraestrutura, Documentação, Minha Conta, Gerenciar Usuários, aceite de convite e entrada no Métricas. Conta/sessão individual e papel atribuídos no backend determinam operações permitidas. A produção exige permissão adicional por ambiente e segmento. O painel usa leitor dedicado. O ingresso Weni requer token próprio para uma ocorrência de fluxo. O Hub tem credencial de serviço distinta por segmento. Os operadores do painel, os coletores e o publicador da revisão são executores diferentes.

| Papel ou segmento | O que é sustentado | Lacuna operacional |
| --- | --- | --- |
| Super Admin | Administração de usuários, convites, revogação e concessões. Recibo de 02/12 registra sessão nos dois ambientes com FARMA e PET. | Revalidar as operações atuais com identidades de teste em homologação e trilha de auditoria. |
| Admin | Central e Métricas da FARMA com leitor habilitado. Repasse de 29/11 descreve acesso nominal de administrador e exportação de avaliações. | Verificar o escopo efetivo, papel e bloqueio para outros segmentos no artefato atual. |
| Convidado do Hub | Leitura operacional dos segmentos atribuídos; administração exige super_admin. | Sem sessão deste papel na presente rodada. |
| Convidado do Métricas | Somente Métricas autorizado, com valores agregados e restrição nominal. | Testar em HML consulta direta de endpoint nominal e bloqueio de exportação privativa. |
| FarmaLíder | Métricas em produção, números conferidos para Anúncios, clientes e histórico nos recibos. | Leitura de tela não permite atribuir ao operador a escrita no PostgreSQL. |
| Pets Líder | Estrutura e seleção em produção registradas; sem dados ou sinal de worker no corte de 30/11. | Sem evidência de nova ativação comercial PET. |
| Home Center e Supermercado | Opções de seleção no PR #22. O contrato de autenticação e dados da main autoriza FARMA/PET. | Exigir fonte e recibo do próprio segmento. Seleção de marca ou catálogo de anúncios não comprova consulta ou publicação. |
| iFood | Candidata #22 disponibiliza navegação de Visão geral, Vendas, Pedidos e Estoque. | Cada página requer prova de execução, origem e habilitação efetivas. |

## APIs, Swagger e telemetria

A criação local dos apps com configuração sintética de homologação e sem conexão ao PostgreSQL gerou **OpenAPI 3.1.0, 11 operações no Hub e 3 operações no Swagger da Central**. A Central dessa versão registra 14 operações HTTP, das quais 11 usam `include_in_schema=False`. Cada método e caminho estão inventariados no TSV, inclusive consulta/alteração de nome da conta, convites, revogação e leitura de vendas. O Swagger distribuído desativa execução de operações e a persistência da autorização. A interface de listagem reconhece métodos GET e POST. Um PUT de conta existe no backend fora do catálogo.

O recibo de 02/12 registra **5 operações do Hub em produção e 14 em homologação; 29 operações da Central em cada ambiente**. A main monta o catálogo do Hub a partir de configurações sintéticas com webhook e a função é armazenada em cache. A diferença evidencia deriva entre o código disponível e o contrato observado. Para comprovar equivalência atual, o operador pode exportar os quatro documentos de OpenAPI pelas abas de Documentação nos respectivos ambientes. Comparar conjuntos de método/caminho, parâmetros, operação, autenticação, resposta e versão, removendo host privado, exemplos comerciais e credenciais. O número de endpoints, por si só, não fecha o contrato. [Código do backend](https://github.com/felipetelesbarbosa/NexoFlow/blob/f8493ec40e91d1fd61fc06b62deb76e8278521d0/hub/nexoflow_hub/central.py) · [Interface de documentação](https://github.com/felipetelesbarbosa/NexoFlow/blob/f8493ec40e91d1fd61fc06b62deb76e8278521d0/hub/central-web/src/documentacao.tsx)

O código de Consumo contém agregados de tráfego, série, detalhes, paginação e filtro de erros para Hub e webhook Weni. O recibo de 02/12 registrou uma requisição individual HML `GET /tarefas`, HTTP 200 em 113 ms. Zero requisições em produção na janela de 24 h daquele recibo não esclarece o consumo de rotas fora da instrumentação. Na main há sete integrações apresentadas como aguardando instrumentação individual, listadas separadamente no inventário. O snapshot de infraestrutura tem coletor de VPS próprio. [Telemetria](https://github.com/felipetelesbarbosa/NexoFlow/blob/f8493ec40e91d1fd61fc06b62deb76e8278521d0/hub/nexoflow_hub/api_observability.py)

A fila nativa usa tarefas elegíveis por segmento. Prontas já alcançaram `disponivel_em`, aguardando horário ainda não alcançaram o instante programado e leases expirados contam tarefas executando com prazo vencido. Última conclusão é o último encerramento de uma tarefa concluída desse segmento. A disponibilidade do worker usa o último ciclo com limiar de 30 s nessa versão. O cartão “Em andamento ou fila” na main filtra por data de criação na janela e estados `pendente/executando/aguardando` entre até 50 tarefas carregadas. “Exigem atenção” conta `parcial/falhou/revisao_necessaria`. A fila do n8n, a quantidade de rotinas listadas e a quantidade de automações habilitadas exigem fontes diferentes. Os exemplos 3/0 e 14/11 não puderam ser recalculados no mesmo instante de produção. Um caso confirmado de diferença técnica/comercial é #3883, que retornou `success` no n8n com `parcial` e 931 pendências comerciais. A legenda e a continuidade de “Sucesso*” exigem teste na versão servida. [SQL da fila](https://github.com/felipetelesbarbosa/NexoFlow/blob/f8493ec40e91d1fd61fc06b62deb76e8278521d0/hub/migrations/004_up.sql) · [Janela da Central](https://github.com/felipetelesbarbosa/NexoFlow/blob/f8493ec40e91d1fd61fc06b62deb76e8278521d0/hub/central-web/src/resumo.ts)

## Recibos do Métricas e impressão

| Corte comprovado | Tela ou relatório | Resultado |
| --- | --- | --- |
| R6.8 v28, 03/12 09:45 | Anúncios novembro; LTV histórico | O recibo avulso registra R$ 433,86, 93 conversas, 2 pedidos e R$ 312,20. LTV médio de R$ 733,01. |
| R6.8 v30, 03/12 11:22:32 | Anúncios novembro/dezembro; Meus clientes e Base | O vínculo comercial de novembro nessa revisão estava ausente. PDF apresenta “Em análise”. Meus clientes de novembro tinha 1.025 compradores, 836 recorrentes, 189 em análise, média R$ 316,57. Entre 01 e 03/12 tinha 56 compradores, 57 pedidos e média R$ 231,03. Base histórica com 39.516 compradores e LTV R$ 733,06. |
| R6.9, coletor R6.9.4, READY v34 em 03/12 13:44:43 | Anúncios e detalhes de novembro | R$ 433,86 de mídia; o multicanal já está incluído. 30/30 dias, 480/480 candidatos e 93 conversas. Dois pedidos de um comprador, R$ 312,20. Cálculo independente: 433,86 / 2 = 216,93 (CPA); 433,86 / 1 = 433,86 (CAC); 312,20 / 433,86 = 0,719… (ROAS exibido 0,72). Os cliques satisfazem 168 h e os pedidos alcançaram a mesma pessoa segundo o recibo. |
| Mesma v34, 01–03/12, corte da mídia 03/12 13:28:19 | Anúncios dezembro | R$ 0,00 até a leitura, 2 dos 3 dias fechados. Pedidos, receita, CPA/CAC/ROAS podem permanecer nulos, inclusive para um clique de novembro que amadureça em dezembro. |
| Evidência anterior da v20 e repasses de 29–30/11 | ABC, Pedidos por cliente, Avaliações e Atendimentos | 25 pares conciliados, 2.019 produtos, 5.460 unidades e R$ 319.929,42 em 01–29/11. Em 22–28/11, 708 avaliações, 651 positivas e média 4,44/5. XLSX de 27–28/11 contém uma planilha A1:E80, incluindo cabeçalho. Não foi consultada nenhuma linha nominal. |

A R6.8 v30 cita `app-weni-7134c3c21cf4c0c3.js` com SHA-256 declarado `7134c3c21cf4c0c335b674f95a641a19c40d4ecbb7ce6deb2cb4f48d599f783b`. A R6.9 informa o nome com prefixo `43fd02be03ec7bb7`. O pacote de evidência não entrega o bundle compilado. A conferência direta de hash abrange PDFs e capturas incluídos nos ZIPs.

Os quatro PDFs de Anúncios têm duas páginas cada. Os SHA-256 recalculados dos quatro, das três capturas R6.8 e da captura R6.9 coincidiram com os respectivos manifestos. Os valores principais e “Como contamos as vendas” aparecem no texto dos PDFs. O teste de coordenadas de palavras com Poppler encontrou zero palavras além dos limites das oito páginas; não mede sobreposições entre palavras ou legibilidade de elementos gráficos. Os indicadores de versão/revisão aqui vêm do recibo e do hash de cada arquivo. Os textos extraídos não contêm o rótulo literal R6.8/R6.9. No recibo R6.9 a comparação do botão “Ver detalhes” foi feita em 390 e 1280 px.

| Versão e seção | SHA-256 recalculado do PDF |
| --- | --- |
| R6.8 v30, novembro | `bc11d0f0d1b99beeef4c71d15dd23a243f3c0505d1c91e291a8735a2c9bf2ddd` |
| R6.8 v30, dezembro | `57e96ea9426dea0c12edc1a5650fb88bd9e209d29da7dbf36094ffc33c651b2c` |
| R6.9 v34, novembro | `d6e3337bf695f5a7d3afc52b5ef59343d688a62c2a32c828eff8384b3f3fce50` |
| R6.9 v34, dezembro | `7d5aaafcc2190aef47a9c21d8f27752ed6cd5092d8046cd0aed21e09c3b290cc` |

No front da main, “Imprimir” e “Exportar PDF” disparam `window.print()`. A impressão por seção/11 seções, margens e semântica da autorização de XLSX constam de repasse anterior. As abas além de Vendas estão presentes em candidatas; #21/#22 ainda incluem prévias para algumas páginas que recibos posteriores descrevem como operacionais. O manual local do Windows e seus diagramas não provam que a aba “Manual do NexoFlow”, seus exemplos, FAQ ou download do manual estejam visíveis numa sessão da Central. A marca na barra lateral da main é imagem/texto sem link; o destino do clique na interface publicada precisa ser conferido.

## Como reproduzir

1. Comparar `main`, PRs, tag Windows e recibos pelo SHA de cada componente. No checkout de `f8493ec`, com as dependências do Hub e da Central instaladas: `PYTHONPATH=hub:app python -m pytest -q hub/tests/test_central.py`. Nesta rodada os **39 testes passaram**, com um aviso de depreciação no cliente de teste. O build TypeScript passou, assim como os 5 testes unitários Node e 19/19 testes Chromium (20,9 s) em fixtures dessa main. Esses ensaios são independentes da implantação R6.9. A construção em memória do OpenAPI não abre conexões de banco.
2. Abrir a Documentação no host correto com conta de homologação autorizada e exportar cada OpenAPI. Confrontar o conjunto de métodos/caminhos e papéis permitidos com os itens do inventário. Não acionar métodos de escrita no Swagger. Repetir as consultas de leitura para PET e para um segmento sem fonte; validar se o estado de indisponibilidade preserva o isolamento.
3. Para o Manual, comparar navegação junto de “API da Central”, figura, FAQ e tabela; usar um exemplo fictício e o download direto. Para Métricas, comparar a mesma seção/filtros em 390 e 1280 px, temas claro e escuro, navegação por teclado, paginação, ordenação e busca antes da paginação. Conferir o modal de seção atual e 11 seções, página a página, e o bloqueio nominal para o convidado.
4. Ao comparar uma tela financeira, guardar segmento, papel, filtro de emissão ou clique, fuso da fonte, revisão e hora da leitura. Comparar os centavos sem misturar frete, vendas por emissão, receita atribuída e LTV acumulado. As amostras entregues de novembro e dezembro têm cobertura delimitada; setembro, outubro e cada dia avulso não estão homologados por estes recibos. Faltam na versão atual as provas transversais de todos os relatórios, de permissões e de sessões por segmento.

Fontes operacionais privadas: recibo `FarmaLider_Hub_2026-12-02.md`, recibo R6.8 avulso v28, `FarmaLider_R68_Validacao_2026-12-03.zip` v30, `FarmaLider_Anuncios_Recompra_R694.zip` v34 e repasses sanitizados de 29–30/11. O inventário discrimina por item a comprovação de tela/arquivo, o que existe somente no código e as leituras internas que faltam.
