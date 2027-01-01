# Contratos operacionais preservados

## Revisão 208j

**Escopo de 29/12/2026.** A revisão 208j incorpora a 208h. Preserve estes comportamentos no Hub e no Métricas, inclusive ao reconstruir imagens, substituir arquivos ou integrar trabalho de outra frente. Compare a fonte com a versão efetivamente servida em cada ambiente. Se a base estiver atrasada, incorpore primeiro os ajustes validados que faltam. A 208j é o mínimo a preservar. Mantenha as melhorias posteriores.

### CRM do E-Commerce

- **Push.** Em CRM › Relatório, exiba a soma estimada dos dias válidos do Firebase dentro do período efetivo. Se faltar algum dia, informe “Cobertura parcial”, as datas da primeira e da última leitura e quantos dias têm dados de um total esperado. Diferencie o intervalo selecionado do intervalo que o relatório consegue consultar.
- Conte uma leitura zero como válida. Deixe dias sem leitura fora da soma e preserve a lacuna no gráfico. Conte duplicatas idênticas uma vez e descarte o dia com leituras conflitantes. Sem dias válidos, sinalize a ausência de dados. Com todos os dias válidos, indique cobertura completa.
- **WhatsApp.** Mostre as sessões de `recuperacaowenivtex` sem campanha ou meio confirmado em “Recuperação Weni · Sem campanha”, com origem no GA4. Mantenha pedidos e receita de `weniabandonedcart` na identificação comercial comprovada. A origem isolada não autoriza atribuir vendas. Preserve os filtros de rastreamento, a janela de atribuição e as regras de cálculo.

### Interface herdada da 208h

- Em Execuções, mantenha 18 px entre a divisória e o total e 20 px de espaçamento interno acima e abaixo dos títulos dos grupos. Confira FarmaLíder, Pets Líder, Home Center e E-Commerce.
- Mantenha a Conciliação em Execuções › Conciliação, com seleção por segmento, fora da Visão geral.
- O texto de “Copiar link” fica branco ao passar o mouse. No Grupo Líder Hub, preserve o ícone vermelho de Infraestrutura e o contraste nos dois temas. Respeite a identidade de cada marca.

### Conferência por marca e ambiente

Registre separadamente NexoFlow HML, NexoFlow PRD, Grupo Líder Hub HML e Grupo Líder Hub PRD. Identifique a revisão servida, o que foi testado e eventuais pendências. As marcas compartilham a operação. Nunca some os totais dos dois painéis.

- **HML.** Confira as leituras comerciais reais nas duas marcas com o mesmo período e corte de PRD. Teste links, cobertura completa, parcial, ausente, zero e duplicatas com dados sintéticos exclusivamente em laboratório. Preserve sessões sem campanha fora dos pedidos e da receita atribuída.
- **PRD.** Confira os cartões e a tabela de campanhas em leitura. Compare os valores com as fontes do mesmo período. Valide o intervalo exibido e a separação das origens. Use o corte atual, pois os totais variam a cada atualização.

## Contrato da Central · revisão 169

No Delivery, centralize as abas quando couberem e preserve o acesso às extremidades na rolagem. Em Eventos Weni e Consumo de APIs, confira o espaçamento dos avisos e da paginação. Exiba o grupo “Aguardando conexão” somente se houver opções pendentes no seletor.

- No Métricas das duas marcas, manter uma linha de abas de Delivery, com rolagem lateral quando necessário e rotas preservadas. Validar Pedidos, Produtos e Conversões nos três segmentos. Os botões de ação do Delivery e E-Commerce têm 42 px de altura, ícones de 16 px e margem zero. Usar 10 px entre botões em telas grandes e 8 px até 720 px.
- A Visão geral visível solicita novo corte a cada minuto. Não sobrepor solicitações nem trocar o corte de um detalhe aberto. Cada origem conserva sua periodicidade.
- Delivery Home Center segue a permissão do segmento na sessão. Distinguir encerramentos Weni, execuções e solicitações medidas. Não transformar lacunas em zeros ou usar outra operação para completar a série.
- Conferir o conjunto de fluxos ativos por identificador e por estado. Mudanças aprovadas alteram explicitamente a referência. Falha de inventário, timeout ou publicação incompleta preservam a pendência e a última prova válida.
- O quadro expansível de Infraestrutura e as respostas administrativas do Elo usam a mesma projeção restrita. A sinalização identifica disponibilidade, atenção, falha, recuperação ou ausência de confirmação. Não receber segredos.
- O destravamento do cofre é manual e reservado ao custodiante. Distinguir cópia, integridade, consistência, restauração e recuperação funcional. Não assumir que uma cópia geral inclui o cofre.

## Continuidade da nuvem em 27/12/2026

Acompanhe a partida no Hub em Infraestrutura com o perfil de gestão autorizado. O Elo consulta o mesmo resumo administrativo. Verifique a hora da amostra, serviços com e sem sonda, agendamentos e evidência de retorno. Uma recuperação observada não demonstra a causa nem prova uma reinicialização completa. Siga o [procedimento de conferência](RECUPERACAO_DA_OPERACAO.md).

Ponto de partida para manutenção de código, operação e distribuição. Regras extraídas do [AGENTS.md de origem](https://github.com/felipetelesbarbosa/NexoFlow/blob/569c51ff4a7403770b8d3a003c16b5a07157b162/AGENTS.md) e organizadas por tarefa. Aplicam-se aos escopos descritos e às autorizações da sessão. Consulte a [Base Mestre](../planejamento/DIRETRIZES_E_CONHECIMENTO_NEXOFLOW.md) e os contratos executáveis da revisão afetada.

## Conferência antes da entrega

- Antes de orientar ou executar um procedimento, confira os comandos e o fluxo no código e na documentação da versão em uso no ambiente alvo. Defina quais evidências demonstram a conclusão. Valide os pré-requisitos e os contratos das entradas reais que podem impedir a execução, como versão, perfil, caminhos, revisão, permissões e esquema dos dados. Antecipe verificações rápidas e de leitura quando disponíveis, especialmente antes de operações longas ou com escrita.
- Em scripts e procedimentos encadeados, interrompa a sequência diante de uma falha bloqueante, trate explicitamente os códigos de saída de comandos externos e só informe sucesso após verificar o estado ou o artefato esperado. Quando a etapa exigir auditoria ou conferência, valide o resultado da mesma tentativa.
- Na entrega, identifique o que foi executado, o que foi conferido por inspeção e o que depende de validação no ambiente alvo. Indique qualquer pré-requisito que ainda esteja sem comprovação.
- Reproduza a falha relatada com dados sintéticos e registre uma regressão que falhe antes da correção, quando houver comportamento executável alterado.
- Valide a integração da rotina afetada: argumentos da CLI, simulação, revisão, aplicação, estado persistido, códigos de saída e continuidade das etapas. Simule APIs e recursos externos; execute a lógica real de decisão e validação.
- Cubra sucesso, falha isolada, falha crítica, alteração após a revisão e retomada sem duplicidade, conforme o risco da mudança. Launchers exigem testes Windows do console e do executável distribuído.
- Confira o diff e execute lint, tipos, testes pertinentes, consistência e os checks exigidos pelo workflow. Valide o pacote instalado quando houver impacto operacional; não use apenas a contagem de testes como evidência de correção.
- Antes de anunciar publicação, confirme o sucesso do workflow do mesmo commit, a tag e os arquivos efetivamente disponibilizados no release. Preserve versões e nomes estáveis.
- Informe o que foi validado e seus limites: teste local, compilação para Windows, execução no Windows e teste do pacote são evidências diferentes. Não prometa ausência de erros nem apresente hipótese como causa confirmada.

## Contribuição e distribuição

- Sempre informar quando uma alteração exigir nova release/Setup para chegar à instalação Windows/Local. Para mudanças exclusivamente documentais ou outras que não precisem de distribuição, não emitir esse aviso. Código na main não atualiza automaticamente C:\NexoFlow.

- Use mensagens de commit curtas em português que descrevam a área ou a alteração, como `Automação`, `Documentação`, `Instalador` ou `Corrigir revisão da Recompra`. `NexoFlow 1.5.28` identifica a versão, não é uma mensagem obrigatória de commit. Separe alterações por área quando isso tornar a navegação do GitHub mais clara; não reescreva o histórico apenas para mudar os textos exibidos.

- A `main` é a única branch de trabalho do repositório. Atualize diretamente a `main`; não crie nem mantenha branches adicionais.

- Cada release deve mostrar a data da sua publicação. Não reutilize uma versão já publicada para código novo.

- Preserve as credenciais e os diagnósticos privados fora do Git e dos pacotes públicos.

- Horários operacionais usam `America/Belem` (UTC-3).

- Textos apresentados ao usuário devem usar português brasileiro (pt-BR), com acentos e cedilha. Preserve identificadores técnicos. BAT/CMD em UTF-8 sem BOM com `chcp 65001`; PowerShell em UTF-8 com BOM; HTML com `lang="pt-BR"`; metadados dos executáveis em pt-BR.

- Novas publicações exigem autorização e validação. Para cada próxima publicação de atualização/hotfix/patch, incremente uma única vez, de 1.5.65 até 1.5.99 e depois de 1.6 até 1.6.99. Não incremente por commit ou tentativa de CI da mesma entrega. Preserve tags e releases anteriores. Nunca sobrescreva uma versão anterior com um novo patch. Confira `VERSION` e `docs/VERSIONAMENTO.md`.

- Manter os próximos pacotes sem instalador Python; preservar reaproveitamento do Python existente e download oficial verificado quando necessário. Valide Preserve, Clean e rollback.

- Consulte a Base Mestre, os contratos especializados e o estado da main/release antes da tarefa. Código, testes, distribuição, instalação, implantação e aceite comercial exigem evidências próprias.

## Eficiência da publicação

- Para releases autorizadas, preferir uma única geração no commit final com `[skip release] [preparar pacotes]`, seguida de publicação com `validated_run_id` da execução aprovada do MESMO SHA. Não repetir preparação completa e publicação completa no mesmo commit. Conservar os checks obrigatórios e as quatro combinações da matriz Windows; não repetir a quinta suíte no build. Usar o monitor determinístico e reler logs somente diante de falha ou mudança relevante. Isso reduz trabalho redundante de CI e do modelo. Ver [rotina eficiente](../../docs/RELEASE%20EFICIENTE.md). O novo caminho é posterior à 1.5.33 e não modifica seus pacotes.

## Operação, ambientes e fontes

O Windows permanece autônomo. Analytics e Noturno usam o cliente Meta nativo, com regressão Windows para alterações compartilhadas. O piloto Linux da Etapa 2 em `hub/` conserva seus limites: dados sintéticos, PostgreSQL temporário, bloqueio de escrita real e nenhuma alteração de serviços, volumes ou portas da VPS por essa autorização. Mudanças operacionais dependem da autorização e do contrato do ambiente de destino. Commits do Hub usam `[skip release]`.

Nuvem usa NexoFlow Incremental para o processo anteriormente denominado Noturno. Preserve a nomenclatura do Windows, os identificadores técnicos `noturno`, contratos e checkpoints. O Noturno do Delivery observado em n8n tem execução e recibo próprios. Segregue Hub e Central por ambiente. Produção é a entrada padrão quando autorizada. Padronize workflows próprios como `Segmento · Objetivo · Produção/Homologação`, usando NexoFlow para rotinas compartilhadas. Publique somente workflows aprovados no destino correto. Preserve versões, fluxos comerciais, cadências e exclusividade de escrita Windows/Hub.

A Central apresenta consumo de APIs instrumentadas e catálogo de integrações com origem verificável. Mantenha OpenAPI/Swagger do Hub e da Central por ambiente, em leitura. Registre pendências recuperáveis como `Sucesso*`. Confira distribuição, versão instalada, perfil, ambiente, executor, fonte, recibos e publicação READY como evidências distintas. Consulte o [Hub](../../hub/README.md), a [Central](../../hub/CENTRAL.md) e a [auditoria operacional](../auditoria/README.md). A Recompra v199 permanece referência do corte de 30/11 e requer comparação com o estado instalado antes de qualquer substituição.

PostgreSQL privado é o destino de publicação e NexoFlow Métricas é o painel oficial. Preserve o importador XLSX local. Sheets, Drive e Looker ficam no contexto histórico correspondente. Confira dependências de APIs privadas e serviços antes de qualquer retirada. Use a credencial privada do destino e do perfil autorizado.

## Decisão vigente: credencial da Weni Flows (29/11/2026)

Não exigir tokens distintos de leitura/gravação no mesmo projeto Weni Flows: Felipe autorizou uma credencial compartilhada para `GET`, `POST`, `PUT` e `DELETE` quando o endpoint e a operação forem autorizados. Preserve o escopo de cada rotina, a confirmação do projeto de destino, a exclusividade de escrita Hub/Windows, a idempotência, os consentimentos e o isolamento FARMA/PET e homologação/produção. Insights OAuth e credenciais internas n8n permanecem independentes. Nunca registrar os valores dos segredos no Git. Consulte [a decisão e as regras de implementação](../../docs/planejamento/DIRETRIZES_E_CONHECIMENTO_NEXOFLOW.md#credencial-compartilhada-do-weni-flows-decisão-de-29112026). A decisão não confirma implantação nem autoriza exclusões automáticas.

**Referência para trabalhos futuros com IA Manager, agentes personalizados, Weni CLI, ferramentas Python e disparos por Flows:** consulte [a base de conhecimento Weni CLI e agentes](../../docs/WENI%20CLI%20AGENTES%20E%20FLUXOS.md). É documentação de pesquisa, não autorização para alterar agentes, fluxos ou campanhas em produção.

## Pedidos, identidade e Recompra

- Use os nomes de pagamento: 0 Cancelado, 1 Dinheiro, 2 Débito, 3 Crédito, 4 Ticket, 5 Pix por Link de Pagamento, 6 Pix no POS.

- Status de pedido: EmAberto=-2, PendenteDePagamento=-1, EmProcessamento=0, ProntoParaRota=4, EmTransito=1, Concluido=2, Cancelado=3. Estados abertos permanecem em rechecagem. Todos os estados documentados não cancelados (-2, -1, 0, 4, 1, 2) contam como venda validada; status 3 ou pagamento 0 exclui a venda. Weni, Analytics e Recompra usam a mesma regra. No Analytics, reconsultar status dos pedidos já registrados somente quando a data do pedido estiver entre hoje e 20 dias atrás (inclusive), em America/Belem. Preservar pedidos mais antigos sem reconsulta automática, mantendo a consulta por CPF para descobrir novas compras e a validação inicial de pedidos ainda não registrados.

- Pedidos cuja resposta oficial, com identidade, proprietário e data verificados, não contém itens são tratados como cancelados e ignorados em vendas, produtos do dashboard e Recompra, sem bloquear a carga. Falhas de consulta e respostas malformadas continuam sendo erros.

- Consultar primeiro CPFs válidos; depois inválidos preenchidos não zerados. Valores ausentes, inteiramente zerados ou malformados são pendências cadastrais e não autorizam consulta por CPF. Repor zeros à esquerda até 11 dígitos somente se os dígitos verificadores forem válidos. Não alterar dígitos existentes nem confundir presença na API com validade matemática.

- CPF inválido exige primeiro nome correspondente (normalizando acentos, maiúsculas e símbolos) ou número local do telefone correspondente, ignorando +55 e DDD, do mesmo cliente da Weni. Bloqueie ausência, divergência e ambiguidade; cache compartilhado de CPF não compartilha identidade/pedidos.

- Recompra mantém a política de bloqueio por recusa/Opt-Out, inclusive quando marketing_opt_in está afirmativo; campo vazio não é tratado como consentimento registrado. Novas inclusões e trocas de referência exigem evento D+25 ainda futuro, reconferido antes do POST. A passagem do horário, sozinha, não remove contatos já admitidos com a mesma referência.

- No histórico paginado, a regra autorizada na 1.5.18 mantém pedidos com divergência isolada entre lançamentos de frete (codProduto=0/descrição vazia) e frete oficial do cabeçalho. O valor financeiro vem do cabeçalho; preservar os dois valores e a diferença como aviso, sem duplicar frete ou incluir esses lançamentos em produtos/quantidades. Cancelamento, identidade, itens malformados, descontos e total explícito incompatível continuam protegidos. A política não altera automaticamente registros antigos que perderam itens/valores; exigir resposta oficial/reconciliação. Fora do histórico, preservar os validadores legados não alterados nesta entrega.

- `clientes/FARMA` pode retornar `cliente`, `ultimoPedido` e `itens`. Guardar snapshots completos e verificados em memória por CPF/ID durante a execução. Pedido/cliente/itens precisam pertencer à mesma identidade; respostas ausentes, incompletas ou ambíguas usam consulta individual, sem concluir ausência de compra, exceto na Recompra FARMA: essa rotina usa exclusivamente a consulta geral por fase e deixa evidências insuficientes pendentes, sem HTTP individual. O histórico é observado uma vez por índice carregado, inclusive fora da Recompra; falha de gravação não marca a observação como concluída. `CPF_NAO_CONFIRMADO_BASE_GERAL` e `PEDIDO_NAO_CONFIRMADO_BASE_GERAL` são pendências explícitas, nunca ausência de compra comprovada. Regra autorizada: contato no grupo com consulta incompleta é removido preventivamente quando `pedido_data` físico da Weni completa sete dias (168 horas, America/Belem); vale para FARMA e PET. Data ausente, inválida ou futura não permite inferir o prazo. Manter cadastro, campos, estado de admissões e auditoria; revalidar nas próximas cargas. Antes de remover, consultar novamente a fonte e reler o contato, bloqueando alterações posteriores à revisão. Remoção confirmada não encerra a pendência de validação. Cancelamento, pagamento inválido e recusa já comprovados na Weni continuam autorizando a remoção prevista, sem depender de consulta de pedido. Cadastro só preenche campos vazios e mantém evidência na revisão. Endereço exige correspondência única com o último pedido (CEP, cidade/UF, logradouro, número e complemento), inclusive quando o endereço correspondente não é o principal. Leituras de preparação não podem autorizar uma aplicação posterior: Recompra e deduplicação reiniciam as leituras antes do apply. O arquivo PET usado como referência de formato não alimenta a operação FARMA.

## Perfis de segmento

- Os mesmos executáveis operacionais perguntam o segmento antes de executar; o menu propaga `NEXOFLOW_PERFIL` antes dos imports. Agendamentos podem definir --perfil explicitamente. Nunca trocar perfil em um processo que já carregou configurações ou clientes.
- Preservar os mesmos contratos de auditoria, rota direta/proxy, retentativas e aplicação nos dois perfis. Credenciais Weni, logs, importações, revisões e estado devem permanecer separados. A separação entre os três destinos Sheets é um contrato das revisões históricas que os utilizavam. Revisões e manifestos copiados entre segmentos devem ser recusados.
- FARMA mantém filtro de produtos humanos e D+25. PET exige vínculo oficial PET, preserva seus itens e usa D+30, pedido_data, compra_recente e opt_in_marketing Sim/Não, sem exigência de maioridade. Pagamento da Recompra exige código documentado de 1 a 6; falhas de consulta permanecem pendentes em ambos os perfis.

- Cargas FARMA e PET podem coexistir; duas cargas do mesmo segmento continuam bloqueadas. Launchers nativos e BAT do Noturno usam o mesmo contrato Win32. Instalação/desinstalação precisam das travas global e dos dois segmentos antes de modificar arquivos. Estado, logs e destinos permanecem isolados.

- O check-up precisa passar enquanto o próprio Noturno mantém a trava do segmento, inclusive com FARMA e PET ativos. Fixtures usam nomes de trava exclusivos e somente diretórios temporários. Inspeção de PE não inicia outra carga; nenhum modo de teste pode desativar as travas operacionais. Validar essa combinação no pacote instalado.
- O check-up operacional verifica componentes Python, dependências e consistência sem executar a suíte de desenvolvimento ou scripts opcionais do instalador. Preserve perfil e rede da sessão. A suíte completa continua obrigatória no CI; `app/run_checkup_tests.py --development-tests` é explícito e mantém suas falhas visíveis. Diagnósticos de credenciais e conexões continuam nas etapas das integrações; aprovação local não comprova acesso às APIs. Não adicionar bypass de PowerShell nem remover marca de origem para aprovar o check-up.

- Percentual de falhas individuais de consulta gera aviso por lote, sem descartar contatos/pedidos válidos nem avançar o cursor parcial do Analytics. Autenticação inválida, circuito aberto e falha estrutural de armazenamento continuam bloqueantes. Guardas da Recompra comparam campos físicos da Weni; aliases analíticos de PET não representam mudanças externas.

- Uma resposta válida do cliente com `ultimoPedido: null` representa ausência de pedido, não falha de API ou de segmento. Não buscar pedido antigo da Weni para substituir esse null, criar venda, cancelamento ou admissão na Recompra. Campo omitido não comprova ausência. A identidade do CPF continua verificada; ausência de pedido não comprova vínculo cadastral com o segmento nem autoriza deduplicação/enriquecimento sem evidência própria.

- Anúncios Meta usam eventos CTWA oficiais por período, com vínculo exato à URN nativa. Texto de anúncio e simples resposta HTTP 200 não confirmam atribuição ou venda. Corrigir campos existentes somente com evento correspondente comprovado; preservar campos corretos e atribuições fora da cobertura. Pendências de evento ou gravação conservam cursor próprio para reconsulta. Título/URL não são inventados a partir de eventos que não os retornam.

- FARMA usa pedido_data (Data e hora) e ultimo_pedido (Texto com ID oficial, compatível com localizadores legados), sem exigir/escrever ultima_compra. PET mantém compra_recente. Pedidos sem segmento comprovado ou explicitamente nulos não autorizam venda/admissão/enriquecimento e não geram pendência de consulta; rede, autenticação e respostas malformadas preservam suas classificações.

- Variantes brasileiras de celular com/sem nono dígito servem somente para impedir criação duplicada. Não comprovam identidade/CPF nem autorizam fusão, exclusão ou alteração do telefone. CPF ausente/divergente e múltiplos contatos exigem reconciliação; a busca é repetida antes do POST.

- Atualização Preserve mantém secrets_config.py, credentials, logs e importacoes no lugar, inclusive no rollback. Não renomear/apagar esses dados para contornar handles de diretório; cópias do payload não os sobrescrevem. Validar no Windows com raiz/logs/credenciais/importações abertos, rollback e hashes de programa. Clean preserva suas regras próprias e aborta com dados anteriores intactos se houver bloqueio.

- PET não calcula, exige nem grava maior_de_18_anos. Idade continua informativa; o endereço cadastral usa o mesmo segmento do pedido na conferência. Não aceitar evidência de campo que não foi produzido pela política do perfil.
- Recompra incremental mantém cache e índice por segmento no estado existente. Após uma coleta completa confirmada, consultar contatos Weni modificados desde o cursor com 15 minutos de sobreposição, comparar hashes da base geral atual, reavaliar novos/alterados, prazos e pendências. O modified_on da Weni não representa atualização de pedido na API. Primeira execução, índice incompatível e --full cobrem toda a base. Dry-run não avança checkpoint; estado/recusas/guardas e resultados incertos continuam protegidos.
- Persistência de compra somente local não é POST Weni: contabilizar separadamente, acumular e salvar com checkpoint atômico. Intenção de inclusão no grupo permanece durável antes do POST. Nenhuma aceleração autoriza reaplicar admissão incerta. A janela de preparação 0..25/30 dias permanece distinta do envio D+25/30; não admitir retroativamente.
- Deduplicação por CPF válido e cliente oficial único considera conjuntos de pedidos comprovados, incluindo histórico. Preservar o contato com pedido, consolidar conjuntos iguais e manter conjuntos diferentes com nomes numerados estáveis após revisão. Sem pedido, conservar a identificação por telefone nativo único. Não apagar apenas por coincidência de nome/telefone, não transferir Opt-In e não reutilizar revisões destrutivas anteriores à nova política.

## Histórico paginado e compatibilidade

Reutilizar os planos, journals, capacidade e guardas existentes. Preservar byte a byte os dez módulos de assinatura 1.5.29/30. O workflow deve conferir os dois pacotes. Revisão manual WRITING não pode ser assumida automaticamente. Exclusões autorizadas só são reaplicadas no novo snapshot se o fato continuar idêntico; nunca apagar do SQLite original. Falhas da etapa histórica não podem avançar o checkpoint de sucesso nem declarar todas as fontes atualizadas. Publicação requer CI/CodeQL e Windows/Setup/artefatos aprovados no mesmo SHA.

## Histórico paginado autorizado

- Contrato `GET /api/Delivery/pedidos/{segmento}` recebido; implementar Windows primeiro e Hub depois da regressão. Token privado em query, sem redirecionamentos/logs sensíveis; limite ajustável, cursor inclui limite, completude por IDs antes de filtros.
- Histórico oficial usa cliente/pedido por ID, mesmo sem Weni. No novo vínculo histórico, CPF inválido exige nome e telefone ou nome e e-mail concordantes, sem ambiguidade; regra mais restritiva explicitamente autorizada. Não alterar silenciosamente validadores legados.
- Release Windows autorizado após checks; Hub somente código/homologação sem release ou escrita comercial. Datas finais/descontos não demonstrados permanecem pendentes, nunca inventar pagamento ou cobertura completa.

Instalação Windows e perfis seguem os [procedimentos documentados](../README.md#uso-dos-aplicativos).

## Hub e Elo | Revisão 186

A integração de uso e custos não mede o saldo pré-pago. Preserve a data da conferência e a última leitura válida após falhas. Uma reserva interna não comprova cobrança. Não encerre uma pendência sem evidência de recuperação.

### Paridade comercial e isolamento dos ambientes

Em todas as operações e segmentos das duas marcas, HML usa a mesma interface e os mesmos indicadores comerciais reais de PRD. Compare a fonte, o período e o corte de Belém. HML e PRD têm credenciais, permissões, bancos, filas, recibos e históricos operacionais separados. Identifique o ambiente de destino e a origem comercial em cada leitura. Nunca some resultados entre domínios ou ambientes. Substitua a mesma leitura de forma idempotente. Conte cada contato uma única vez na união de grupos.

Em HML, permita somente consultas externas de leitura. Quando indispensável, restrinja POST à autenticação técnica e a relatórios sem efeitos comerciais em destinos e operações previamente validados. Bloqueie disparos e alterações de clientes, consentimentos, grupos, modelos, pedidos, campanhas, anúncios e investimentos. Preserve as ações autorizadas de produção. Não promova leitores ou restrições exclusivos de HML.

Restrinja dados sintéticos ao laboratório. Em caso de indisponibilidade, informe a fonte e o último corte válido. Não mostre um intervalo diferente como resposta ao filtro solicitado. Mantenha os pedidos do Home Center em espera até que a integração comercial esteja disponível.
