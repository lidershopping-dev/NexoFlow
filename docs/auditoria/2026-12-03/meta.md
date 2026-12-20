# Anúncios e atribuição na Weni

## Versões e alcance

Em 03/12/2026 às 13h44min43s de Belém, o recibo agregado identifica a interface R6.9, os coletores R6.9.4 em homologação e produção e a publicação comercial FarmaLíder v34, UUID `2d716957-373c-5334-85f2-a23975168285`. Os cortes de mídia de novembro e dezembro foram às 13h27min38s e 13h28min19s. A conciliação comercial de novembro terminou às 13h37min36s. A execução de Recompra às 13h29 pertence a outra rotina. O recibo discrimina 46 regressões aprovadas e um ensaio de 100 consultas concorrentes com integridade SQLite por ambiente. A integridade dos anexos e os cálculos abaixo foram conferidos na auditoria. Os ensaios nas imagens foram informados pelo recibo.

O GitHub devolveu HTTP 422 para o SHA completo `02e8b9f7ebf6b95ef8575e7d7558e0b257b15bf9` tanto no NexoFlow quanto no NexoFlow-Operacoes. O pacote descreve o deployment, mas o código dessa versão não pôde ser reproduzido a partir dos dois repositórios consultados. O PR #46, candidato `77237b4`, documenta o catálogo e a extração de destinos por cartão, com 23 testes locais de cartões, destinos e atribuição aprovados no Linux. A CI do PR apresentava quatro verificações falhas e a versão implantada R6.9.4 precisa ser confrontada com sua árvore e imagem exatas. O catálogo de referência está incorporado ao repositório privado de operações pelo PR #2. [PR de código](https://github.com/felipetelesbarbosa/NexoFlow/pull/46) · [Catálogo privado](https://github.com/felipetelesbarbosa/NexoFlow-Operacoes/pull/2)

## Marca, canal e destino

Os hashes dos dois XLSX coincidiram com a referência privada. Os filtros internos cobrem 22/11/2024 a 03/12/2026. O inventário datado da conta relaciona 1.055 campanhas, 1.252 conjuntos, 1.388 anúncios e 1.379 criativos distintos ligados a esses anúncios. O cruzamento usa o nome e o ID oficial em texto compatível com o arredondamento do Excel. Dez campanhas só apareceram na consulta explícita a arquivadas/excluídas. Todos os anúncios têm campanha e conjunto no catálogo. Para 15 campanhas a consulta não trouxe anúncio e, para sete, não trouxe conjunto. O catálogo de metadados em 03/12 precisa de evidência datada para explicar mudanças históricas.

| Página autora da peça | Anúncios no catálogo |
| --- | ---: |
| Supermercados Líder | 408 |
| Líder Home Center | 305 |
| FarmaLíder | 216 |
| Magazan e Magazan Casa | 153 e 90 |
| Pets Líder | 100 |
| Nutri Líder | 37 |
| Clínica Líder Saúde | 35 |
| Óticas Líder | 31 |
| Égua Tá Barato e Líderzan Saúde e Benefícios | 5 e 4 |
| Sem página comercial identificada | 4 |

Essas quantidades descrevem a autoria dos anúncios na conta. A habilitação do Hub é por segmento, canal e ambiente. A conciliação comercial comprovada neste capítulo é a do Delivery FarmaLíder. No catálogo, 1.032 campanhas têm marca sustentada por página ou destino segundo a consolidação operacional, seis têm indicação apenas no nome e 17 seguem em conferência. A triagem anterior tem 1.033 classificadas e 22 em revisão. A conciliação das duas listas por ID segue aberta. Quatro campanhas têm duas páginas comerciais. Na Corrida Líder, sete anúncios são da página do supermercado e um da farmácia. O gasto da campanha e as dez conversas não fornecem o rateio por marca.

O destino explícito de conjunto identifica 27 Direct, dez WhatsApp, seis Messenger e 33 combinações de mensageria. Há também destinos de perfil do Instagram, página, site, conteúdo de vídeo e outros. A leitura dos cartões de três criativos encontrou oito links com telefone explícito, quatro da farmácia, dois de Pets e dois da clínica. Os números oferecidos nesses cartões diferem das cinco linhas relacionadas aos projetos Delivery no catálogo. O destinatário efetivo requer o canal receptor do evento Weni da data. Nome, CTA genérico, clique de saída, página autora e nome da campanha podem orientar a busca. Para criativos com destino indefinido, o coletor exige compatibilidade entre criativo e destino na data. A conferência de cinco casos históricos separou quatro ações de aplicativo e um vídeo de alcance sem botão de conversa ou clique no link. Isso resolveu doze dias de mídia em novembro. Evidência contraditória ou insuficiente continua em revisão.

A amostra antiga de uma campanha com página autora FarmaLíder e mensagem de entrega tem início configurado em 26/11/2024 às 18h46 no fuso da conta, término indicado em 01/12/2024, R$ 7,82 e 884 impressões no relatório integral. Essa é evidência de veiculação dentro do intervalo da campanha, sujeita ao escopo do XLSX. A consulta histórica de um único dia no conector não trouxe o campo de impressões. A primeira impressão exata e a cobertura mensal completa desde o primeiro anúncio permanecem sem prova.

## Da mídia ao pedido atribuído

O coletor agrupa o investimento elegível no WhatsApp, Direct e Messenger e soma o multicanal uma única vez por fato de anúncio e dia. A Meta fecha o dia em America/Noronha. O relatório exibe o corte em America/Belem. A Weni fornece a conversa iniciada pelo clique, e a FarmaLíder fornece o pedido oficial válido da mesma pessoa. O intervalo máximo é de 168 horas do clique até a emissão. O mês da atribuição acompanha o clique e o do faturamento acompanha a emissão. A releitura semanal do WhatsApp, de 25/10 até o corte de 03/12, encontrou 86 referências e incluiu todas as 71 da conferência anterior. Direct e Messenger seguiram por leitura individual, segundo o recibo. A conciliação associa cobertura, período e revisão ao mesmo resultado.

| Cartão de produção | 01–30/11 · v34 | 01–03/12 · v34 |
| --- | ---: | ---: |
| Investimento do Delivery | R$ 433,86 | R$ 0,00 até o corte |
| Multicanal já incluído no investimento | R$ 433,86 | R$ 0,00 |
| Conversas iniciadas informadas pela Meta | 93 | 0 até o corte |
| Pedidos confirmados | 2 | Em análise |
| Receita confirmada | R$ 312,20 | Em análise |
| Compradores distintos no filtro | 1 | Sem denominador confirmado |
| CPA do período | R$ 216,93 | Não se aplica no corte |
| ROAS | 0,72× | Não se aplica no corte |
| CAC do período | R$ 433,86 | Sem cliente confirmado até o corte |

Novembro tem 30 de 30 dias de mídia e 480 de 480 candidatos de compra com atendimento lidos. Candidato é uma combinação distinta de contato e momento de compra. A amostra permite refazer as duas diferenças entre clique e emissão, 71,930 e 151,159 horas. Os valores de R$ 130,90 e R$ 181,30 somam R$ 312,20. A venda de R$ 149,00 consta no faturamento de 02/11 e segue sem clique individual comprovado. O CPA divide o investimento por dois pedidos. O ROAS divide a receita atribuída pelo investimento. O CAC exibido divide o investimento por um comprador distinto com pedido atribuído no filtro, inclusive cliente recorrente. A métrica de aquisição exclusivamente de clientes novos tem outra definição. Os cartões de razão de novembro indicam “Preliminar” enquanto a janela de cliques mais recentes amadurece. A influência indireta permanece fora da atribuição comprovada.

Em dezembro dois dias estão fechados e o terceiro estava aberto às 13h28 de 03/12. O PDF mostra “Sem anúncios até a última leitura” e pedidos/receita “Em análise”. A virada de novembro para dezembro admite pedidos em dezembro de cliques de novembro. A explicação desse caso aparece no relatório. As duas vendas da amostra não cruzam a virada. Setembro, outubro, uma janela inteira de um único dia no painel e um caso real que atravesse dois meses não têm recibos da mesma revisão no pacote conferido.

## Continuidade da publicação

| READY de produção | Situação comprovada |
| --- | --- |
| v28 | Novembro tinha dois pedidos, um comprador e R$ 312,20, conforme o recibo R6.8 e o histórico da v34. |
| v30 | Faltou a linha comercial do mês para essa revisão. Mídia e conversas ficaram visíveis, 18 dos 30 dias conferidos e pedidos em análise. O PDF R6.8 apresenta esse estado. |
| v31 | A releitura recuperou dois pedidos conforme o histórico da v34. |
| v32 | A retomada automática reconfirmou os dois às 12h31 de Belém, segundo o histórico do recibo. |
| v33 | Os cartões mostravam dois pedidos e 296 compras ainda a conferir às 13h27. |
| v34 | Nova revisão com reconciliação automática de novembro às 13h37, 480/480 candidatos e 30/30 dias. |

Os recibos de mídia somam 30 dias, 19 linhas anúncio/dia e zero duplicações em novembro, três dias observados, zero linhas e zero duplicações em dezembro, tanto em HML quanto em produção. Produção registrou os UUIDs `3d766797-37fb-48ad-900c-e3ab35bfab4d` e `e859d375-a84a-46ca-85bf-fb745dc82082`. A agenda informada é horária, no minuto 25 em HML e 45 em produção. Os identificadores n8n de cada revisão intermediária e recibos posteriores à v34 não acompanham o pacote.

## Integridade dos relatórios

Nos dois ZIPs, o CRC foi aprovado e SHA-256 coincidiu para os quatro PDFs, três PNGs de R6.8 e um JPG de R6.9.4 listados nos respectivos recibos. Cada PDF tem duas páginas A4 com texto nas duas. Nenhuma caixa de palavra extraída ultrapassou os limites da página. Os quatro documentos correspondem a novembro ou a 01–03/12, com data de corte e ambiente. Os valores exibidos mostram a diferença real entre v30 e v34. Um PDF avulso com o mesmo nome pode pertencer a outra versão. O UUID da READY não aparece no texto extraído dos PDFs v34. Para provar qual revisão gerou um arquivo, use o SHA-256 com seu recibo. O recibo relata a verificação do botão “Ver detalhes” em larguras de 390 e 1.280 px. O JPG registra a expansão. Uma imagem estática não mede navegação por teclado, mudança de tema ou interação no navegador atual.

| Versão | Novembro · SHA-256 | Dezembro · SHA-256 |
| --- | --- | --- |
| R6.8 | `bc11d0f0d1b99beeef4c71d15dd23a243f3c0505d1c91e291a8735a2c9bf2ddd` | `57e96ea9426dea0c12edc1a5650fb88bd9e209d29da7dbf36094ffc33c651b2c` |
| R6.9.4 | `d6e3337bf695f5a7d3afc52b5ef59343d688a62c2a32c828eff8384b3f3fce50` | `7d5aaafcc2190aef47a9c21d8f27752ed6cd5092d8046cd0aed21e09c3b290cc` |
