# Como consultar a operação e conferir acessos no Hub

Atualizado em 20/12/2026. Este guia descreve a interface Web publicada. O instalador do Windows tem um ciclo de distribuição próprio. A versão do instalador está na [página de releases do projeto](https://github.com/felipetelesbarbosa/NexoFlow/releases/latest).

## Pendências e cobertura comercial

Em **Todas**, escolha um segmento ou uma loja virtual. A seleção de uma loja direciona para E-Commerce. Líder Shopping inclui Magazan e Home Center. A disponibilidade da operação depende do perfil e da integração. Um nome igual em duas operações não concede acesso a ambas.

**Execuções → Pendências** mostra o saldo atual, inclusive ocorrências anteriores ao período selecionado. Em **Movimentos do período**, consulte novas ocorrências, tentativas e falhas tratadas. A identificação depende da evidência de cada rotina. Na fila de conferência diária PET, uma obrigação pode ter várias tentativas. Expanda a linha para acompanhar as verificações. Quando a resolução é comprovada, o ciclo sai do saldo. Se o problema voltar, começa outro ciclo.

Cada registro sem informação suficiente para reconhecer uma recorrência fica em **Sem identificação suficiente**. Pode haver repetições nessa lista. Zero no saldo identificado com registros sem chave não garante que todos os problemas foram resolvidos. Uma decisão de privacidade pendente, sozinha, fica no histórico da sincronização. Uma falha técnica continua em acompanhamento.

O painel comercial de Delivery usa a cobertura publicada de vendas do Métricas para o segmento autorizado e as datas selecionadas. Uma recuperação técnica não confirma que as vendas foram publicadas. As telas visíveis consultam a cobertura periodicamente. Se a origem estiver indisponível, consulte os avisos antes de interpretar totais. Um pedido com vínculo em conferência pode já compor o faturamento. A janela de 48 horas para procurar uma conversa não representa falha de integração.

Os eventos operacionais da Weni indicam abertura, transferência e encerramento. Um atendimento pode gerar vários registros técnicos. Dados do Weni Nexus sem chave analítica disponível não permitem afirmar o resultado da conversa.

## Visão geral

NexoFlow Hub e Grupo Líder Hub apresentam a mesma operação com a identidade visual de cada marca. Para comparar resultados, selecione o mesmo ambiente, segmento, operação e período. Somar as duas marcas duplica os resultados.

1. Confira o ambiente no cabeçalho. Selecione o segmento e o período.
2. Use **Operação** para escolher entre as opções disponíveis no seu perfil. Delivery apresenta as rotinas conectadas. A indicação de integração pendente do iFood e o selo **Em breve** do E-Commerce informam o estágio de cada painel.
3. Consulte **Exigem atenção** para investigar falhas. Abra **Pendências em aberto** para ver as obrigações identificadas de Delivery e as verificações sem chave em listas separadas.
4. Abra **Como interpretar os indicadores** para conferir os horários do Delivery e o significado das pendências. Em **Execuções**, use o histórico completo e o filtro **Falhas tratadas** para consultar a recuperação sem perder o registro da falha original.

O percentual de sucesso inclui as execuções concluídas com pendências. O gráfico exige um total positivo e contagens compatíveis no mesmo recorte. Se faltar essa confirmação, consulte o aviso junto aos indicadores.

## Catálogo de APIs

Em **Consumo de APIs → Catálogo de APIs**, busque pelo nome da integração, finalidade ou categoria. Filtre por contexto, operação e situação. Abra uma linha para consultar os detalhes. Uma mesma integração pode ter registros separados na Nuvem, no Windows e no E-Commerce.

O catálogo descreve o uso de cada tecnologia. Para conferir volumes medidos, abra **Consumo** e confira a cobertura informada. Uma integração em uso pode ainda aguardar medição. A lista de lojas do E-Commerce depende das autorizações da sessão.

## Usuários e convites

A gestão de usuários é exclusiva do Super Admin. Em **Gerenciar Usuários**, pesquise por e-mail, perfil, segmento ou loja. A aba **Convites** separa pendentes, aceitos, expirados e cancelados. A aba **Orientações de acesso** explica os critérios de entrada.

Ao preparar um convite, confira o destinatário, o perfil e os segmentos no resumo. Selecione as lojas de E-Commerce separadamente. Líder Shopping inclui Magazan e Home Center. FarmaLíder e Pets Líder têm seleções independentes. O perfil exclusivo de E-Commerce exige ao menos uma loja e mantém o acesso reservado enquanto o painel estiver em preparação.

O ambiente exibido identifica a sessão atual. A entrada em produção depende da autorização correspondente. O convite para o Hub não concede acesso direto às contas dos provedores externos. Trate o link de convite como confidencial.
