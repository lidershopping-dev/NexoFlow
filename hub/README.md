# NexoFlow Hub

## Estado operacional auditado em 03/12/2026

Os recibos da FarmaLíder registram a Central e o Métricas em produção, coletores de Anúncios R6.9.4 em homologação e produção, publicação comercial READY v34 e Recompra produtiva executada pelo Hub com resultado parcial. O código instalado citado no recibo ainda precisa ser reconciliado com o GitHub. O fechamento comercial das 00h10 e a tarefa do Windows têm aceite próprio. Consulte a [auditoria operacional](../docs/auditoria/2026-12-03/README.md) para verificar cada executor, agenda e ambiente.

## Referência do núcleo Linux versionado

As instruções a seguir descrevem o piloto isolado da branch auditada. Use esse guia para o ensaio sintético local.

O núcleo desta referência usa `0.1.0.dev0` e fontes sintéticas. O ambiente de teste disponibiliza API, worker e persistência com guardas de homologação. O Windows tem [distribuição própria](../releases/README.md).

## Central de Operações

A [Central de Operações em homologação](CENTRAL.md) reúne tarefas do Hub e eventos que um fluxo envia ao webhook FARMA. O backend aplica o escopo do leitor. O frontend técnico tem acesso de consulta. No Compose inicial, o Métricas vinha desabilitado por padrão. Os recortes conferidos em produção estão na auditoria acima.

## Arquitetura implementada

- `nexoflow_hub/api.py`: API FastAPI interna, tokens diferentes por FARMA/PET, autenticação de gerenciamento e prontidão. `/saude` só informa liveness/modo; não expõe dados. Sem Swagger público.
- `store.py`: PostgreSQL, transações, fila, eleição por segmento, `FOR UPDATE SKIP LOCKED`, leases de 30s, token de proprietário e fencing. Uma tarefa por segmento por vez; segmentos diferentes podem coexistir.
- `worker.py`: processo Linux sem GUI, retoma etapas confirmadas, backoff limitado, heartbeat, SIGTERM/SIGINT e resultados parciais. Conexão/statement/lock têm prazo; steps desta fase só executam operações locais limitadas.
- `orders.py`: contrato **interno normalizado**, sem presumir o JSON/endpoint histórico. Confere identidade, proprietário, data, segmento, itens, frete, valores e pagamento; valores monetários usam Decimal. Política de marketing e calendário são compartilhados com o Windows.
- `core.py`: constrói fixtures fechadas. A API não recebe pedidos/clientes, URLs de fontes ou credenciais. Só aceita um cenário sintético enumerado.
- `migrations/`: schema Hub próprio e versionado. API/worker não migram ao iniciar. Migração explícita e atômica, com trava; repetição da versão existente é idempotente. Rollback de schema recusa qualquer tarefa/cobertura existente.

O PostgreSQL do n8n não é utilizado. A configuração só aceita nomes `nexoflow_hub_hml` ou `nexoflow_hub_hml_<sufixo>`. Não apontar nem executar migrações na VPS nesta etapa. Esse nome é uma guarda adicional; não substitui conferir host, banco, papel e autorização.

### Regras reutilizadas e limites

Reutilização direta: `pedido_utils`, `business_identity`, `business_recompra`, detector Meta `ad_attribution`, `urn_utils` e classificação explícita `is_animal_product`. As funções extraídas mantêm as interfaces Windows e são cobertas pela regressão existente. O Hub não troca `NEXOFLOW_PERFIL` durante uma execução; recebe o segmento explicitamente em cada tarefa.

CPF inválido preenchido só passa com identidade independente e vínculo único; ausente/zerado, divergente ou ambíguo permanece pendente. Pedido null e segmento não comprovado são ignorados; omissão de itens/dados não equivale a ausência de compra. Itens vazios só são interpretados depois da confirmação de identidade, fonte e data. Frete de item código zero sem descrição exige soma igual ao frete oficial; não duplica produtos/receita. Pagamento 0/status cancelado excluem venda; estados documentados não cancelados seguem o Windows.

D+25 FARMA/D+30 PET: mesma função pura de calendário, sem retroativos; recusa e Opt-Out prevalecem. Ausência de opt-in não vira recusa. PET não calcula nem grava maioridade. O núcleo ainda não migra todo o enriquecimento cadastral/guardas de escrita dos aplicativos: essas operações não estão habilitadas no Hub. Nenhum resultado desta API autoriza aplicação em Weni.

O detector de anúncio reconhece evidência estruturada; conversa/clique não comprovam venda. Não há coleta Google Ads nem ativação comercial. O histórico/LTV observado está disponível com fonte HTTP simulada nesta fase. `cobertura` prepara persistência, mas não recebe declarações de completude sem contrato. O contrato histórico paginado foi recebido e implementado em homologação; veja [histórico](HISTORICO.md). O tamanho de página é ajustável, sem teto fixo de 100. Os conectores futuros não inventam rotas nem compartilham tokens Windows/Meta.

## Contrato da API / n8n

Rotas: `GET /saude`, `GET /prontidao`, `POST /tarefas`, `GET /tarefas`, `GET /tarefas/{id}`, `GET /tarefas/{id}/resultado`, `GET /tarefas/{id}/erros`. Gerenciamento/prontidão exigem `Authorization: Bearer <chave do segmento>`. Uma chave FARMA não consulta tarefas PET (404) nem cria PET (403). Listagens são limitadas a 100.

Corpo de homologação (não contém dados reais):

```json
{"segmento":"FARMA","origem":"n8n","chave":"ensaio-001","cenario":"normal"}
```

Resposta 202 somente após commit no banco. Repetir segmento+origem+chave com o mesmo cenário devolve a mesma tarefa; cenário divergente retorna 409. A origem é declarada pelo cliente autorizado, não uma prova criptográfica de provedor. O limite do corpo é 4 KiB; campos extras são recusados e erros de schema não ecoam entrada.

Estados: `pendente → executando → concluida/parcial/falhou/revisao_necessaria`; falha transitória vai a `aguardando`. Até três tentativas, backoff 2/4s (limite 60s), sem mudança automática de rota. Resposta incerta bloqueia reexecução automática. Crash recupera lease vencida e retoma checkpoint; fencing recusa o proprietário antigo. Resultado concluído não é selecionado novamente.

Os JSON em `n8n/` ficam **inativos**, com trigger manual, credenciais referenciadas por placeholder e prazo de 120s para polling. Configure no n8n uma credencial Header Auth por segmento, sem inserir tokens no JSON. Eles usam `http://hub-api:8000`, acessível apenas depois de preparar uma rede interna de homologação. A mudança de rede de um n8n existente exige conferência operacional; não execute isso automaticamente. A importação/execução do motor n8n real na VPS continua para o Work; o contrato HTTP e a estrutura dos arquivos são testados aqui. n8n não valida pedidos nem calcula receita.

### NexoFlow Incremental FARMA em homologação

Nome funcional na nuvem desde 30/11/2026. O Windows mantém o nome Noturno; o nome técnico `noturno`, a rota, a fila, os checkpoints e rótulos internos dos nós continuam compatíveis. Não reexecute o checkpoint comercial v199 nem ative a cadeia completa sem validar a migração e o responsável único por escritas. A agenda alvo é horária para Weni, Analytics e Anúncios; coleta de transferências a cada 5 min, conciliação a cada 30 min, Recompra diária e fechamento 00h10 (Belém). A cadeia integral permanece em homologação; esse cronograma não comprova ativação em produção. [Base Mestre](../docs/planejamento/DIRETRIZES_E_CONHECIMENTO_NEXOFLOW.md).

O [fluxo do NexoFlow Incremental FARMA](n8n/noturno-farma-hml.json) enfileira uma execução e mostra no canvas a Atualização Weni, o Analytics, a publicação PostgreSQL, a Recompra e o Analytics final. Cada bloco consulta a etapa gravada pelo worker. O nó final abre o resultado da mesma execução. Na Central, abra **Execuções** e selecione **NexoFlow Incremental** para conferir os estados por etapa. A migração **006** acrescenta essa leitura ao banco operacional da homologação.

Importe o JSON no n8n de homologação e vincule a credencial privada **Hub HML FARMA**. O modo inicial é manual. A chave padrão usa a data de Belém e reutiliza a execução em disparos repetidos no mesmo dia. Para um ensaio independente, ajuste a chave em **Enfileirar Noturno FARMA**. O intervalo de espera e o prazo total podem ser editados no canvas. O Hub mantém a sequência e os checkpoints caso a janela de acompanhamento do n8n termine.

O resultado identifica as fontes e os recibos como sintéticos. Com `cenario: 'dados_incompletos'`, a publicação e a Recompra simuladas terminam e a pendência de anúncios é registrada para a próxima carga. Com `resposta_incerta`, o worker encerra em revisão necessária na publicação. Com `fonte_essencial_incompleta`, encerra antes da publicação. Use chaves diferentes para comparar esses ensaios e confirme os estados no n8n e na Central antes de configurar o agendamento.

Para interromper a homologação, desative o workflow e preserve os checkpoints. A migração 006 mantém os dados anteriores. Se precisar voltar a um binário que exige o schema 005, use um backup restaurado em banco isolado para testar a reversão. O comando de reversão de schema vazio recusa bancos com execuções.

## Executar em Linux

Python 3.12+, Docker/Compose. Dependências completas e transitivas estão fixadas em `requirements.lock`; ferramentas de teste em `requirements-dev.lock`. Não atualizar pip ou pacotes automaticamente. O módulo usa também as funções puras do diretório `app` do mesmo commit; não há suporte a um wheel Hub isolado nem dependência do Setup Windows.

```sh
python3 -m venv /caminho/privado/venv-hub
/caminho/privado/venv-hub/bin/python -m pip --disable-pip-version-check install -r hub/requirements.lock -r hub/central-requirements.lock -r hub/requirements-dev.lock
PYTHONPATH=hub:app /caminho/privado/venv-hub/bin/python hub/tests/run_docker_hml.py --build --pytest
```

O ensaio cria um projeto Docker com UUID, PostgreSQL 18.6, usuário de aplicação sem superuser, API/worker sem privilégios, rede interna e nenhuma porta publicada. Gera segredos aleatórios em diretório privado temporário. Testa migração/reversão vazia, HTTP autenticado, interrupção real, lease/retomada, reinício de processos/PostgreSQL, persistência e healthchecks. No final, remove **somente** contêineres/rede/volume rotulados com o UUID criado pelo ensaio, nunca recursos da VPS. Não aceita nome de projeto externo.

Imagens Python/PostgreSQL estão fixadas por digest. CA corporativa opcional é montada só durante o build via segredo BuildKit `proxy_ca`; não usar `verify=False`, bypass de proxy ou inserir certificados/tokens em camadas. O helper mantém a rota autorizada e fixa o daemon Docker local; não usa um contexto salvo que possa apontar à VPS.

### Operação manual do Compose de homologação

`compose.homologacao.yaml` é **um projeto novo, isolado**, não uma extensão pronta da VPS. Defina `HUB_SEGREDOS_DIR` para um diretório privado com os arquivos `admin_password`, `runtime_password`, `dsn`, `farma` e `pet`. Gere senhas/chaves aleatórias; tokens distintos com pelo menos 32 caracteres. O diretório externo deve ser 0700, acessível só ao operador; os arquivos montados precisam ser legíveis pelos UIDs dos contêineres, sem conceder acesso a outros usuários pelo diretório externo.

`dsn` contém conexão PostgreSQL com banco `nexoflow_hub_hml`, papel `hub_hml` e host `postgres-hml`; sua senha deve coincidir com `runtime_password`. Esse papel não tem superuser/createdb/createrole e só possui o banco de homologação. É dono do schema para executar as migrações desta fase; antes de produção, separar papel migrador do papel runtime com grants CRUD explícitos.

Depois de build, inicie somente `postgres-hml`, confira a prontidão, execute explicitamente `compose run --rm migracao` e então suba `api worker`. Todos os comandos usam `docker compose -f hub/compose.homologacao.yaml` com os segredos e o projeto conferidos. Não executar `down -v`; parar serviços preserva o volume. A API manual fora do Docker deve usar loopback `127.0.0.1`, nunca bind público.

Configuração: `HUB_AMBIENTE=homologacao`, `HUB_ESCRITA_REAL=false`, `HUB_DSN_FILE`, `HUB_FARMA_TOKEN_FILE`, `HUB_PET_TOKEN_FILE`. Arquivos privados são externos ao repositório. Modo real é recusado e não existe adaptador de escrita habilitado. Logs estruturados contêm somente execução, segmento, evento e tentativa; não incluem corpos/CPFs/tokens/DSN. stdout/stderr dos subprocessos do ensaio não são reproduzidos em falhas.

## Preparar homologação na VPS — execução posterior pelo Work

Materiais revisados: PDF e ZIP da Etapa 1 de 06/11/2026; scripts inspecionados sem execução. O relatório aprova infraestrutura **com ressalvas**, não aplicação Python. Não foi acessada/modificada a VPS nesta implementação.

Preservar o projeto `nexoflow` e a ordem atual: `compose.yaml`, `compose.n8n.yaml`, `compose.runners.yaml`, `compose.cloudflared.yaml`, `compose.n8n-url.yaml`, `compose.operations.yaml`. O helper `/usr/local/sbin/nexoflow-compose` já combina os seis; não alterá-lo nem anexar este Compose cegamente. O ZIP não fornece os seis arquivos efetivos, nomes de redes/volumes/usuários ou grants do PostgreSQL real.

Antes de criar qualquer extensão operacional, o Work deverá conferir `nexoflow-compose config` sem exibir valores privados, redes, papéis e configuração efetiva. Preparar banco/usuário próprios do Hub separados do n8n, segredos em `/srv/nexoflow/configuracoes/hub-hml`, dados de homologação em `/srv/nexoflow/dados/hub-hml` e código por SHA. Não reutilizar credenciais administrativas/n8n. Não executar migração no banco atual nem compartilhar volume PostgreSQL com outro servidor.

Para o primeiro ensaio, usar o projeto isolado com UUID e fontes sintéticas. Não anexar Tunnel, DNS, ingress ou portas; não ativar workflows comerciais. Verificar recursos disponíveis antes do build/ensaio e os alertas existentes. O backup natural de 07/11 às 03:30 America/Belem, kernel, retenção destrutiva e varredura Monarx são pendências da Etapa 1, não resolvidas por estes testes.

### Backup e rollback

Novos dados: banco Hub (tarefas, idempotência, tentativas, checkpoints, auditoria e cobertura), segredos externos e configuração de implantação. O backup existente já declara dumps dos bancos elegíveis e `/srv/nexoflow/{infra,configuracoes,dados}`; o Work deve comprovar inclusão do novo banco/papel e caminhos, sem mudar política de retenção ou apagar snapshots. Testar restauração em outro banco **de homologação** sem egress, antes de ligar workers.

Rollback de aplicação: parar API/worker Hub e voltar ao SHA anterior, preservando banco/volume/segredos. Não reiniciar banco, n8n ou Tunnel por rotina. O rollback de schema é explícito por `python -m nexoflow_hub.migrate --rollback-schema-vazio`, somente no banco temporário conferido e sem dados. Com dados, recusa; usar backup/restauração isolada e um plano aprovado, sem DROP destrutivo.

## Limites de coordenação / ativação futura

Locks PostgreSQL protegem **somente participantes Hub**. Win32 não participa desse contrato. A escrita real do Hub permanece bloqueada mesmo com lease; Windows continua autônomo. Antes de migração comercial: definir proprietário único por destino/segmento, revisão/aplicação equivalente ao Windows, reconciliação de respostas incertas, identidade e direitos dos conectores, observabilidade e rollback; só então solicitar ativação específica. Nenhum lock local ou PostgreSQL sozinho garante exclusividade Windows/VPS.

## Marco histórico

Contrato e migração 002 implementados após a regressão Windows: [histórico paginado](HISTORICO.md). A API aceita tarefas históricas parametrizadas de homologação, sem credenciais/destinos comerciais.

### Investigação de falhas FARMA no n8n

Importe [Investigação FARMA](n8n/investigacao-farma-hml.json) no projeto de homologação. Vincule a credencial HTTP Header Auth **Hub HML FARMA** aos dois nós de leitura. Confira que o endereço interno da API coincide com o usado pelo NexoFlow Incremental de homologação. Execute manualmente e abra o nó **Resumo da investigação**. O fluxo consulta até 10 execuções que exigem atenção na lista recente do Hub. A saída mostra a execução, o estado, a última etapa concluída, a primeira etapa em aberto quando disponível e a próxima verificação. Uma resposta incerta orienta a conferir o recibo antes de repetir. Se as etapas não estiverem disponíveis, o resumo conserva essa lacuna. A execução depende apenas de consultas GET e a configuração de retenção dispensa salvar os dados de execução no n8n.

Valide com os ensaios `dados_incompletos` e `resposta_incerta` do Incremental. Confira que o primeiro orienta a reconsulta de Anúncios e o segundo aponta para o recibo e a etapa de publicação. O diagnóstico registra a próxima verificação. O responsável confirma a causa, testa a correção e comprova a implantação antes de encerrar o caso.

### Ensaio Meta FARMA (paridade 1.5.64)

Os cenários manuais do Incremental `meta_recuperacao` e `meta_consulta_direta_falha` usam dados fictícios de 07 e 09/11/2026. O worker executa `app/meta_ads_recovery.py` (mesma rotina usada por `meta_ads_native.sync_native_meta`) com um cliente de fixture sem rede, e guarda os resultados no checkpoint Analytics do banco operacional de homologação. A resposta direta omite impressões e mantém CTR e CPM indisponíveis; a falha de leitura preserva o fato anterior e registra pendência de anúncios. As demais etapas e os recibos de publicação continuam sintéticos. Não ativa o cliente Meta comercial nem grava no destino oficial.

### Alcance do avaliador sintético e da CI

Em `nexoflow_hub/core.py`, a evidência sintética passa por `orders.evaluate_order`. A soma inclui todos os itens do pedido exceto o lançamento de frete, contado uma vez pelo cabeçalho. A elegibilidade por produto para Recompra exige algum item humano na FARMA. PET mantém seus itens. O teste `test_pedido_integral_e_elegibilidade_independente` cobre as três composições nos dois perfis. Este contrato do piloto não atesta a projeção comercial instalada.


### Contratos da Central e do Noturno

A sessão autenticada inclui ambientes, permissão de gestão, papel e disponibilidade do Hub. A prova HTTP compara os campos exatos de administrador e convidado. O resumo do Noturno parcial deve expor apenas os motivos previstos na migração 007. No adaptador sintético, a releitura antes da aplicação exige o UUID revisado. Ausência ou troca interrompe o ensaio antes da aplicação ou publicação. Referência de testes no commit 74429b6, adaptada à base 8f351bf.
