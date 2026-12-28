# Como consultar a operação e conferir acessos no Hub

Atualizado em 22/12/2026. Este guia descreve a interface Web publicada. O instalador do Windows tem um ciclo de distribuição próprio. A versão do instalador está na [página de releases do projeto](https://github.com/felipetelesbarbosa/NexoFlow/releases/latest).

## Pendências e cobertura comercial

Em **Todas**, escolha um segmento ou uma loja virtual. A seleção de uma loja direciona para E-Commerce. Líder Shopping inclui Magazan e Home Center. A disponibilidade da operação depende do perfil e da integração. Um nome igual em duas operações não concede acesso a ambas.

**Execuções → Pendências** mostra o saldo atual, inclusive ocorrências anteriores ao período selecionado. Em **Movimentos do período**, consulte novas ocorrências, tentativas e falhas tratadas. A identificação depende da evidência de cada rotina. Na fila de conferência diária PET, uma obrigação pode ter várias tentativas. Expanda a linha para acompanhar as verificações. Quando a resolução é comprovada, o ciclo sai do saldo. Se o problema voltar, começa outro ciclo.

Cada registro sem informação suficiente para reconhecer uma recorrência fica em **Sem identificação suficiente**. Pode haver repetições nessa lista. Zero no saldo identificado com registros sem chave não garante que todos os problemas foram resolvidos. Uma decisão de privacidade pendente, sozinha, fica no histórico da sincronização. Uma falha técnica continua em acompanhamento.

O painel comercial de Delivery usa a cobertura publicada de vendas do Métricas para o segmento autorizado e as datas selecionadas. Uma recuperação técnica não confirma que as vendas foram publicadas. As telas visíveis consultam a cobertura periodicamente. Se a origem estiver indisponível, consulte os avisos antes de interpretar totais. Um pedido com vínculo em conferência pode já compor o faturamento. A janela de 48 horas para procurar uma conversa não representa falha de integração.

Os eventos operacionais da Weni indicam abertura, transferência e encerramento. Um atendimento pode gerar vários registros técnicos. Dados do Weni Nexus sem chave analítica disponível não permitem afirmar o resultado da conversa.

### Como conferir diferenças no Delivery

Na FarmaLíder, compare somente dias encerrados e use o mesmo período nos dois ambientes. Uma compra ausente na consulta atual pode continuar no histórico. Para alterar sua classificação, é preciso confirmar a situação com a origem. Quando o total depende da interpretação de um desconto, a coincidência aritmética isolada não confirma a regra financeira.

No Pets, separe a conferência de vendas da identificação de contatos. Um comprador pode ter vendas válidas mesmo com o vínculo na Weni em análise. Para acompanhar o repasse de uma leitura do Noturno ao Incremental, confira os recibos de origem e de consumo da mesma geração. Um dia fechado confirma a cobertura daquele dia. Pode faltar evidência para comprovar um repasse antigo.

## Visão geral

NexoFlow Hub e Grupo Líder Hub apresentam a mesma operação com a identidade visual de cada marca. Para comparar resultados, selecione o mesmo ambiente, segmento, operação e período. Somar as duas marcas duplica os resultados.

1. Confira o ambiente no cabeçalho. Selecione o segmento e o período.
2. Em **Operação**, selecione **Todas** para acompanhar o Delivery do segmento selecionado e o E-Commerce autorizado no mesmo período. Os gráficos consolidam as execuções disponíveis. Em **Execuções** e **Eventos Weni**, cada operação tem sua própria seção. O iFood só contribui com dados quando há uma integração ativa.
3. Consulte **Exigem atenção** para investigar falhas. Abra **Pendências em aberto** para ver as obrigações identificadas de Delivery e as verificações sem chave em listas separadas.
4. Abra **Como interpretar os indicadores** para conferir os horários do Delivery e o significado das pendências. Em **Execuções**, use o histórico completo e o filtro **Falhas tratadas** para consultar a recuperação sem perder o registro da falha original.

O percentual de sucesso inclui as execuções concluídas com pendências. O gráfico exige um total positivo e contagens compatíveis no mesmo recorte. Se faltar essa confirmação, consulte o aviso junto aos indicadores.

Em **Execuções recentes**, as cinco linhas seguem o horário de início. Abra o nome de uma rotina para consultar os detalhes. Em **Execuções**, expanda uma categoria para ver o estado e os horários de cada execução. As etiquetas indicam a origem dos registros. A fila do n8n se refere às rotinas que usam esse serviço.

## Métricas de E-Commerce

O Hub abre em **Hoje** e o Métricas de E-Commerce em **Este mês**. Se o seu perfil tiver acesso à produção, confira o ambiente antes de iniciar a consulta. O botão **Atualizar** consulta os dados mais recentes disponíveis e mantém os filtros. Confira o horário da leitura.

- **Pedidos e SAC** inclui todos os pedidos consultados. Em **No período selecionado**, escolha uma situação para filtrar a lista. Um pedido com cancelamento solicitado ainda aguarda uma decisão. A situação fiscal depende das notas emitidas. Ter remessas de mais de uma loja, por si só, não caracteriza uma nota parcial.
- **Vendas** considera os pedidos aprovados que atendem ao critério comercial. Clique no título de uma coluna para ordenar a tabela. Clique novamente para inverter a ordem. A classificação da Curva ABC continua vinculada à receita.
- **Catálogo** permite consultar a disponibilidade por política comercial. **Unidades** indica a quantidade disponível para venda e **Estoque** informa quantos locais têm estoque. Use os cartões de indisponibilidade e de confirmação para localizar os itens que precisam de revisão.
- **Navegação** e **Funil de Vendas** permitem consultar o site e o aplicativo separadamente. Confira o intervalo exibido no painel de cada canal antes de comparar com os pedidos.

### Como conferir a atualização do E-Commerce

Na Central, abra **Execuções** e selecione **E-Commerce** e a loja. Em **Catálogo e estoque**, consulte a atualização das unidades por loja e depósito. Em **Pedidos e conciliação**, confira a incorporação dos dias encerrados e a revisão de pedidos de meses anteriores. Use o horário da leitura mostrado no painel para interpretar os valores. A atualização da tela mantém os filtros.

No Catálogo, a disponibilidade depende da combinação de preço, oferta e saldo na política comercial selecionada. Uma loja presente nas duas políticas entra uma vez no total. **A confirmar** indica falta de evidência para a conclusão. Estoque desconhecido não equivale a estoque esgotado.

A janela recente de pedidos prevalece quando há sobreposição com o histórico. Uma nova leitura pode incorporar cancelamentos ou atualizar a situação fiscal. Verifique a data do pedido e o período antes de comparar vendas. Se a conferência de uma carga falhar, a última leitura íntegra permanece disponível dentro do prazo de validade.

A listagem de produtos e a conferência dos detalhes avançam em etapas. Compare a situação apenas entre produtos conferidos nas duas leituras. Se a situação do produto mudar, aguarde a nova verificação das variantes antes de considerar a disponibilidade anterior. Os dois domínios representam a mesma operação.

## Catálogo de APIs

Em **Consumo de APIs → Catálogo de APIs**, busque pelo nome da integração, finalidade ou categoria. Filtre por contexto, operação e situação. Abra uma linha para consultar os detalhes. Uma mesma integração pode ter registros separados na Nuvem, no Windows e no E-Commerce.

O catálogo descreve o uso de cada tecnologia. Para conferir volumes medidos, abra **Consumo** e confira a cobertura informada. Uma integração em uso pode ainda aguardar medição. A lista de lojas do E-Commerce depende das autorizações da sessão.

## Usuários e convites

A gestão de usuários é exclusiva do Super Admin. Em **Gerenciar Usuários**, pesquise por e-mail, perfil, segmento ou loja. A aba **Convites** separa pendentes, aceitos, expirados e cancelados. A aba **Orientações de acesso** explica os critérios de entrada.

Ao preparar um convite, confira o destinatário, o perfil e os segmentos no resumo. Selecione as lojas de E-Commerce separadamente. Líder Shopping inclui Magazan e Home Center. FarmaLíder e Pets Líder têm seleções independentes. O perfil exclusivo de E-Commerce exige ao menos uma loja. O Líder Shopping está disponível para os perfis autorizados no ambiente selecionado.

O ambiente exibido identifica a sessão atual. A entrada em produção depende da autorização correspondente. O convite para o Hub não concede acesso direto às contas dos provedores externos. Trate o link de convite como confidencial.

## Hub e Elo | Revisão 186

Em Monitoramento, abra Rotinas para conferir execuções e Elo para acompanhar a qualidade. Com acesso financeiro, confira a data do saldo e selecione o período antes de avaliar gastos. Um dia ainda aberto pode ter uso registrado e custo pendente. Na Ajuda, pergunte “O que são tokens em cache?” e peça um exemplo. Em homologação, os valores de demonstração são fictícios.
