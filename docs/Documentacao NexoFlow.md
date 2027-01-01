# NexoFlow | Guia de operação

## Conferência da nuvem

Para manutenção, consulte o [roteiro de recuperação](https://github.com/felipetelesbarbosa/NexoFlow/blob/main/docs/ai/RECUPERACAO_DA_OPERACAO.md). No Hub, abra Infraestrutura com o perfil de gestão. Confira o horário, os ambientes e os incidentes em aberto antes de tentar uma nova execução. As orientações do aplicativo Windows nas seções seguintes permanecem específicas da instalação local.

## Central de Operações nas duas marcas

Na Visão geral, a página visível consulta um novo corte a cada minuto. A consulta não inicia coleta comercial. Ao abrir um detalhe, o corte fica preservado para conferência. O horário ao lado de cada origem corresponde à leitura disponível. Selecione o período e confira a cobertura antes de comparar totais. A cor da marca identifica as operações ativas com leitura. Cinza ou ausência de leitura exige conferir a disponibilidade do período.

### Monitoramento, Execuções e Eventos Weni

No Monitoramento, consulte Alertas, Rotinas ou Elo. Em Rotinas, expanda Outros fluxos e abra o segmento. O número ao lado do nome conta os fluxos do grupo. Um fluxo pode ter várias agendas. Chamadas por evento e intervalos de vários dias ficam fora dos horários diários. Confira o último recibo antes de concluir que a execução terminou. Uma rotina concluída pode ter entregas comerciais pendentes.

O horário no cabeçalho segue Belém. A atualização de um minuto consulta as leituras disponíveis enquanto a página está ativa. A origem pode ter outra frequência. Em Infraestrutura, confira a fonte indicada em Processamentos antes de comparar o número de rotinas com as agendas.

Em Execuções, abra Resumo por rotina. Planejamento de execução mostra as rotinas configuradas. No Delivery, Coletas e atividades agrupa o que apareceu no período. No E-Commerce, a relação de coletas usa as verificações da operação. Em Eventos Weni, expanda Eventos técnicos para consultar os detalhes. Uma recuperação histórica mantém a data da ocorrência, mesmo quando o Hub recebe o evento depois.

Em Consumo de APIs, confira a origem e a janela. O tráfego do painel, a execução de um fluxo e o recebimento de um webhook são medições distintas. Uma origem sem medição não comprova ausência de atividade.

### Hub e CRM nas duas marcas

Em Execuções, abra Conciliação e escolha o segmento. No E-Commerce, acesse CRM e depois Relatório. Desde a revisão 208j, o cartão de Push soma os dias com leitura válida do Firebase. Confira o intervalo e a quantidade de dias cobertos antes de comparar períodos. Para WhatsApp, a origem de recuperação da Weni sem campanha confirmada permite contar sessões. Atribuir receita exige o vínculo comercial.

### Mídia Paga em homologação

A revisão 209 introduziu uma amostra de laboratório. Na homologação operacional, confira a origem e a data de cada leitura. Use dados reais com acesso externo somente para leitura. Uma amostra de laboratório não comprova cobertura comercial. Mantenha a simulação restrita aos testes.

Em produção, diferencie o valor declarado pelas plataformas da receita faturada conciliada. O ROAS conciliado exige investimento elegível no mesmo período, destinos comprovados e vínculos válidos. Considere os valores em revisão separadamente e preserve a precisão até a apresentação. As duas marcas mostram a mesma operação.

### Visão geral do Delivery e impressão

Na FarmaLíder, na Pets Líder e no Home Center, confira os indicadores, a evolução diária, a composição e o calendário. O traço indica que o valor não foi confirmado. Zero vendas exige leitura válida. O Home Center aguarda a integração dos pedidos.

No iFood, use Imprimir para abrir a janela do navegador. Em Exportar PDF, clique em Continuar e escolha Salvar como PDF. O aviso de conexão faz parte da leitura.

### Navegação no Métricas

No Delivery de FarmaLíder, Pets Líder e Home Center, as abas ficam centralizadas em uma única linha quando há espaço. Em telas estreitas, deslize a barra para os lados ou use a tecla Tab para alcançar as demais opções.

- **Pedidos** abre Pedidos dos clientes.
- **Produtos** abre Produtos mais vendidos.
- **Conversões** abre Pedidos dos Anúncios. Para consultar as campanhas, use **Anúncios**.

Os links salvos continuam válidos. No Delivery e no E-Commerce, os botões Sobre os dados, Imprimir, Exportar PDF e Atualizar seguem o mesmo padrão em homologação e produção.

### Delivery Home Center

Escolha Delivery e Home Center. Confira Visão geral, Execuções, Eventos Weni, Consumo de APIs e Documentação. Em Sistemas e Integrações e no Catálogo de APIs, diferencie atendimentos de Chats, automações de Flows e mídia Meta. Os encerramentos de Chats estão agrupados por dia de encerramento. A leitura pode chegar até o dia anterior. Um dia sem cobertura não representa zero atendimentos. Uma execução bem-sucedida não mede a quantidade de requisições HTTP nem confirma a integração de pedidos. As marcas compartilham informações, nunca some um painel ao outro.

### Recuperação da VPS

Abra Infraestrutura com o perfil autorizado. O quadro começa recolhido, com horário de Belém, situação do cofre e saldo de pendências. Selecione **Ver detalhes** para consultar primeiro os alertas e depois os serviços, acesso, bancos, backups, leituras HML e PRD e histórico. Use **Recolher** para voltar ao resumo. A cor acompanha o texto. Verde indica confirmação, amarelo pede atenção, vermelho sinaliza falha, azul indica informação ou recuperação e cinza indica ausência de confirmação.

A consulta de pedidos do E-Commerce tem ciclo previsto de cinco minutos. Até sete minutos é normal, acima de sete até doze pede atenção, acima de doze até vinte indica atraso e acima de vinte é crítico. Confira a cobertura separadamente. Uma leitura recente pode conter catálogo parcial. No Elo, use as sugestões de Infraestrutura para conferir horários e pendências. Se o cofre estiver selado, chame o custodiante. Nunca insira chaves em chats, documentos ou painéis.

## Aplicativo Windows

O NexoFlow integra Weni e a API FarmaLíder para **FarmaLíder e Pets Líder**, mantendo dados separados por perfil. O objetivo é manter contatos e pedidos atualizados e publicar no PostgreSQL privado da VPS para o NexoFlow Métricas.

O NexoFlow identifica pedidos registrados na API **independentemente de terem sido feitos por conversa na Weni, ligação telefônica ou outro atendimento externo**. A rotina Weni faz a correspondência com os contatos e retroalimenta a base com os dados disponíveis, propondo criar os cadastros ausentes com identidade e pedido validados. Nos aplicativos individuais, a aplicação segue a revisão solicitada; no Noturno, ela é automática. O canal específico da compra só é informado quando há evidência: estar na API não prova que o pedido veio da Weni ou de uma ligação.

## Exclusões autorizadas do histórico para publicação

O comando `nexo historico --excluir-pedidos` cria uma cópia privada a partir de
backup consistente e SHA-256 declarado. Exige IDs, motivo e responsável; conserva
os registros originais e recalcula vendas e LTV. A exceção vale para essa cópia,
sem alterar a fonte bruta, a API, Weni ou Analytics legado. Veja o procedimento e
os limites em [Exclusões de publicação](EXCLUSOES%20PUBLICACAO%20HISTORICO.md).

## Escolha o aplicativo

| Aplicativo | Uso |
| --- | --- |
| **Weni** | Atualizar cadastros, pedidos e grupos; excluir duplicados confirmados após revisão. |
| **Analytics** | Atualizar a base, o histórico de pedidos e as tabelas analíticas do Sheets. |
| **Planilha** | Revalidar exports de conversas e contatos antes de atualizar Weni ou Analytics. |
| **Recompra** | Revisar e aplicar a elegibilidade das campanhas FarmaLíder D+25 e Pets Líder D+30. |
| **Noturno** | Executar Weni, Analytics e Recompra na marca escolhida sem confirmações durante a carga. |
| **Terminal** | Executar comandos, consultar dados e diagnosticar a instalação. |

## Atualização 1.5.30

Corrige o bloqueio `PASTA_OU_PERMISSOES_ALTERADAS` no histórico: a pasta das continuações é conferida pelo usuário OAuth que aprovou sua criação. A conta de serviço continua precisando editar o arquivo; sua visão de pasta não é comparada à de outra conta. A retomada também reconfere o compartilhamento privado. Mudança real de pasta, acesso removido, falha de leitura, conteúdo inesperado ou revisão alterada continuam bloqueando.

O diagnóstico do operador confirmou as três continuações na pasta aprovada, controles íntegros e todos os lotes pendentes. A recuperação foi reproduzida com dados sintéticos, usando os validadores reais e as duas autoridades do Drive. Atualize por **Preserve**, execute `--planilhas reconciliar` na **mesma revisão**, aplique um lote com `--max-lotes 1` e confira antes de continuar. Não copiar módulos, alterar assinaturas/journals ou gerar outro plano sobre a publicação WRITING. Consulte o [diagnóstico e a retomada](DIAGNOSTICO%20ACESSOS%20HISTORICO.md).

## Antes de começar

Instale pelo [Setup oficial](https://github.com/felipetelesbarbosa/NexoFlow/releases/latest), configure suas próprias credenciais Weni e da API publicadora PostgreSQL. O diretório padrão é `C:\NexoFlow`. Confira os requisitos e os campos necessários no [guia de instalação](README%20INSTALACAO.md).

Abra o mesmo aplicativo e escolha **FarmaLíder** ou **Pets Líder** antes da carga. Configure tokens Weni e a credencial PostgreSQL específica de cada perfil e ambiente. Veja [configuração dos segmentos e fluxos](SEGMENTOS%20E%20FLUXOS.md).

Abra **NexoFlow Terminal** no perfil desejado e execute:

```text
nexo diagnostico
```

Resolva as pendências de conexão ou configuração antes das cargas. Evite executar cargas simultâneas que gravem na mesma base.

## Atualização completa

| Ordem | O que executar |
| --- | --- |
| 1 | **Weni:** `comandos/atualizar_weni_carga_completa.bat`, opção **[0] 100%**; revise e confirme a aplicação. |
| 2 | **Planilha, se houver exports:** opção **[1] Atualizar Weni**, depois **[2] Atualizar Analytics no PostgreSQL**; revise cada destino. |
| 3 | **Analytics:** `comandos/executar_carga_completa.bat`, opção **[0] 100%**. |
| 4 | **Recompra:** abra o aplicativo, gere a revisão e confirme depois de conferir as pendências. |
| 5 | **Analytics:** sincronização incremental; em seguida, confira a revisão no NexoFlow Métricas. |

Com os dois exports em `importacoes/` (Farma) ou `importacoes/PET/` (Pets), `comandos/atualizar_tudo.bat` executa essa sequência e aguarda as revisões. Falha, cancelamento ou resultado parcial interrompe o fluxo.

Sem exports, execute as etapas necessárias pelos aplicativos e dispense a etapa Planilha. Para cargas em partes, siga **1 → 2 → 3 → 4** separadamente na Weni e no Analytics. Uma parte do Analytics com erro ou resultado parcial precisa ser concluída antes da próxima.

## Rotina diária

1. Execute **NexoFlow Weni** para atualizar contatos, pedidos e grupos.
2. Execute **NexoFlow Recompra** quando precisar revisar a campanha Farma D+25 ou Pets D+30.
3. Execute **NexoFlow Analytics** para refletir as alterações no Sheets.
4. Confira os dados publicados no NexoFlow Métricas.

A atualização da Recompra após a Weni pode ser habilitada na configuração; confira o resultado antes de executá-la novamente. Os [guias dos aplicativos](README.md) detalham suas opções.

## Carga por planilhas

Coloque os exports originais, sem alterar abas ou cabeçalhos, em `C:\NexoFlow\importacoes` (Farma) ou `C:\NexoFlow\importacoes\PET` (Pets):

```text
Conversas_Delivery.xlsx
Contatos_Delivery.xlsx
```

Abra **NexoFlow Planilha**. A opção 1 atualiza a Weni; a opção 2 atualiza Analytics no PostgreSQL. Cada destino tem relatório e confirmação próprios. Veja [Planilha e Delivery](README%20DELIVERY.md).

## Revisão, progresso e pendências

**Dry-run** é a simulação anterior à aplicação. Leia o relatório e confirme somente as alterações esperadas. Na carga completa Weni, digite `CARGA COMPLETA REVISADA` quando solicitado.

O log da Weni apresenta percentual, lotes de 1.000 contatos, velocidade e tempo restante. Durante esperas, há atualizações a cada 15 segundos. Bloqueios repetidos são resumidos por motivo, com detalhes no relatório privado. Enquanto o total é desconhecido, a coleta mostra a quantidade recebida.

Os resumos distinguem contatos processados, pedidos validados e alterações aplicadas. Essas contagens não equivalem a pedidos únicos. Falhas isoladas na Weni ficam para a próxima incremental; um resultado parcial do Analytics exige conferir o log e repetir a carga ou a mesma parte. Para aplicação parcial de Planilha ou Recompra, siga a retomada indicada no relatório antes de gerar outra revisão.

Os arquivos ficam em `logs/`. Para acompanhar a Weni pelo Terminal:

```text
nexo logs weni --seguir
```

## Pedidos e Recompra

A API FarmaLíder confirma os dados do cliente e do pedido. CPF válido dispensa comparação de nome, telefone ou e-mail; identificadores inválidos consultáveis exigem primeiro nome ou telefone local correspondente. Cadastros ambíguos ficam pendentes. Veja [regras de pedidos](PEDIDOS.md).

Todos os status documentados não cancelados contam como venda validada. Status 3, pagamento cancelado e pedidos oficialmente sem itens ficam fora das vendas. O Analytics reconsulta o status dos pedidos já registrados de hoje até 20 dias atrás; preserva os anteriores e continua buscando novas compras.

Na **FarmaLíder**, o recorte comercial inclui produtos para humanos. Em pedidos mistos, entram somente os itens humanos e seu valor, sem o frete do pedido inteiro. Pedidos apenas pet ou veterinários são excluídos. No **Pets Líder**, são preservados os produtos do segmento PET, sem exigência de maioridade. A listagem do segmento ajuda a reduzir consultas; o [cadastro oficial](CADASTRO%20FARMA.md) explica as validações.

A Recompra mantém o grupo para compras confirmadas entre D+0 e D+25 (Farma) ou D+0 e D+30 (Pets), bloqueando recusas de marketing. O envio ocorre no D+25/D+30 pela campanha Weni, usando `pedido_data` nos dois eventos. Veja [Recompra](README%20RECOMPRA.md).

## Publicação e conferência no NexoFlow Métricas

O Analytics publica no PostgreSQL privado da VPS. Use o NexoFlow Métricas na Central para conferir segmento, ambiente, revisão e corte. Os pedidos completos observados são preservados localmente e conciliados por ID na publicação. Preserve os logs e o histórico ao atualizar.

Uma configuração antiga de Sheets exige a ativação explícita da credencial PostgreSQL correta. Rode `nexo armazenamento postgres diagnosticar` antes de retomar, e confira o último recibo se houver falha ou resposta incerta. [Central do NexoFlow](https://central.nexoflowhub.com.br/)

## Expansão por perfis

O NexoFlow já tem arquitetura organizada por perfis para inclusão de novos departamentos e segmentos. A habilitação inclui registrar o novo perfil nos seletores e configurar organização Weni, credenciais, API autorizada, destino PostgreSQL, campos, fluxos e regras próprias, com validação antes de ativar. Os perfis operacionais disponíveis nesta versão são **FARMA** e **PET**.

## Terminal e referências

No **NexoFlow Terminal**, `nexo` abre o menu e `nexo ajuda` lista os comandos. Referência completa: [docs/README TERMINAL.md](README%20TERMINAL.md).

[Instalação](README%20INSTALACAO.md) · [Weni](README%20WENI.md) · [Planilha](README%20DELIVERY.md) · [Recompra](README%20RECOMPRA.md) · [Proxy](README%20PROXY.md) · [Documentação por assunto](README.md)

O NexoFlow é distribuído sem chaves, tokens ou credenciais. Configure seus próprios acessos e mantenha-os privados. Veja [Segurança](../SECURITY.md).

## Anúncios Meta e IA Manager

### Mídia Paga • Custo por cliente

Selecione a operação, o segmento e o período. Divida o investimento dos anúncios elegíveis pela quantidade de clientes distintos com pelo menos um pedido válido atribuído a esses anúncios no período. Inclua os clientes recorrentes. Conte a mesma pessoa uma única vez no total, mesmo que apareça em vários anúncios. Não some contagens diárias nem resultados das duas marcas.

Com R$ 200 de investimento e quatro pedidos de uma mesma pessoa, o custo por cliente é R$ 200 e o custo por pedido é R$ 50. Se dois compradores distintos fizeram os quatro pedidos, o custo por cliente cai para R$ 100. O custo por pedido continua em R$ 50.

- Confira a cobertura antes de interpretar o resultado. Uma leitura parcial pode mudar. Sem vínculo suficiente, o indicador fica em análise. Sem veiculação ou sem clientes em um recorte completo, a divisão não se aplica.
- Para identificar WhatsApp, verifique o destino e o contato oficial mesmo quando o botão diz “Pedir cotação”. Um clique, uma conversa ou uma compra declarada pela plataforma, isoladamente, não comprovam a venda.
- O custo de aquisição de clientes (CAC) pertence à Base de Clientes e a Vendas. Use o histórico para distinguir primeira compra de recompra e indique quando o resultado for estimado.


A rotina Weni reconcilia eventos CTWA nos dois segmentos, e o Analytics mantém os campos na Base_Contatos, nos pedidos e no BI_Ads do Dashboard correto. O Noturno usa as mesmas etapas. Consulte [regras e instruções de Oscarzinho e Lili](RASTREAMENTO_META.md).


### Publicador histórico — correção 1.5.23

A release 1.5.21 existe e permanece preservada. A atualização 1.5.23 corrige a
leitura do marcador oficial Google com locationType=SPREADSHEET, acrescenta
diagnóstico das origens e pré-voo antes de qualquer escrita e
mantém continuações, piloto, retomada e rollback. Após o pacote aprovado, o Work
inicia FARMA comercial com um lote e conferência, sem nova carga anual. PET
comercial permanece posterior. Consulte o [roteiro atualizado](PUBLICADOR%20HISTORICO%20SQLITE%20SHEETS.md).


## Retomada do histórico na 1.5.29

Consulte a [correção de grade e retomada 1.5.29](CORRECAO%20GRADE%20HISTORICO%201.5.29.md). Atualizar pelo Setup Preserve; manter a mesma revisão e snapshot. Zero lotes confirmados não valida o piloto; envios incertos continuam bloqueando reconciliação entre publicadores. Não apagar backups, editar assinaturas ou preparar nova coleta para contornar falhas.


## Ritmo preventivo do Sheets na 1.5.30

A publicação histórica controla a frequência HTTP, compartilha pausas por 429 entre os comandos de histórico da instalação e mantém o contrato de revisão da 1.5.29. Atualizar em Preserve; conferir o estado e retomar a mesma revisão, sem repetir a coleta. O contador HTTP não equivale a lotes confirmados. Consulte o [diagnóstico e os comandos de retomada](COTAS%20SHEETS%20HISTORICO%201.5.30.md).
