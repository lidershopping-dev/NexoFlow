# Auditoria estrutural do NexoFlow

Preparado em 15/12/2026. Este é um roteiro de execução; não atesta que a infraestrutura foi auditada ou alterada. Use `America/Belem` nos recortes operacionais e registre fuso nos timestamps.

## 1. Objetivo, acesso e preparação

Identificar contradições, deriva de configuração e duplicações que prejudiquem compreensão, manutenção, diagnóstico ou integridade. Organizar por responsabilidade e contrato, preservando diferenças legítimas e redundância operacional intencional.

1. Leia `docs/ai/PROJECT_CONTEXT.md`, os `AGENTS.md` aplicáveis, a Base Mestre canônica e os contratos atuais de mudança/implantação. Confirme conteúdo e revisão; um link não comprova leitura.
2. Registre repositórios, branches, SHAs, alterações locais de terceiros, ambientes e componentes envolvidos. Confirme o estado atual antes de reutilizar uma evidência histórica.
3. Codex Cloud pode usar o terminal da VPS pelo Tailscale já autorizado. Codex e Work podem atuar em infraestrutura conforme suas capacidades e permissões vigentes. Work complementa inspeção de interfaces e operação; não há passagem obrigatória de toda ação de infraestrutura para ele.
4. Divida tarefas por componente, evitando edição simultânea do mesmo recurso. Registre responsável, revisão base e próximo passo. Um segundo agente não equivale a outra aprovação humana.
5. Comece por leitura. Continue com correções e ensaios já autorizados; uma dependência de acesso não deve interromper tarefas independentes. Não amplie acesso, altere credenciais ou envie mensagens a terceiros por inferência.
6. Mantenha segredos, identificadores pessoais e evidências sensíveis nos sistemas privados. Exporte apenas configurações sanitizadas, referências e resultados agregados.

## 2. Classificação obrigatória dos achados

| Classe | Como reconhecer | Tratamento |
| --- | --- | --- |
| Cópia intencional | Réplica, artefato gerado, contingência ou distribuição com finalidade e origem identificadas. | Documentar sincronização, responsável e validade; não remover pela semelhança. |
| Diferença legítima | Comportamento distinto por ambiente, segmento, contrato, plataforma ou obrigação operacional. | Tornar a diferença explícita e testar sua preservação. |
| Duplicação acidental | Duas implementações ou rotinas cumprem o mesmo contrato sem razão comprovada. | Demonstrar equivalência, escolher a fonte canônica e migrar consumidores gradualmente. |
| Contradição | Duas orientações ou configurações aplicáveis ao mesmo escopo exigem resultados incompatíveis. | Identificar autoridade, precedência e impacto antes de resolver. |
| Deriva de configuração | Declarado, versionado e instalado divergem sem mudança reconciliada. | Preservar o instalado, recuperar a fonte e explicar o diff antes de substituir. |
| Falta de evidência | Não foi possível confirmar origem, intenção, ativação ou resultado. | Registrar o limite da prova e o próximo diagnóstico; não declarar falha nem conformidade. |

Semelhança textual não comprova equivalência funcional. O estado instalado é evidência, não autorização para reescrever uma política. Uma regra mais recente também precisa ter autoridade e escopo compatíveis.

## 3. Matriz de auditoria

Preencha uma linha por achado, relacionando ocorrências da mesma causa. Use um identificador local; ele não obriga criar ticket.

| Campo | Conteúdo necessário |
| --- | --- |
| Identificação e escopo | ID local; componente; responsabilidade; ambiente; segmento; repositório/caminho ou recurso. |
| Contrato esperado | Comportamento e fonte canônica; política vigente; autoridade; exceções legítimas. |
| Fontes comparadas | SHAs, digests, hashes, versão de configuração/schema/workflow e data de coleta. |
| Declarado versus aplicado | O que cada fonte diz e o que foi observado; precedência efetiva quando houver sobreposição. |
| Classificação | Classe da seção 2; fato verificado, inferência ou ponto pendente. |
| Evidência | Procedimento reproduzível, resultado sanitizado, data/fuso e limite da prova. |
| Impacto e duração | Disponibilidade, integridade, segurança, manutenção ou custo; criticidade; recorrência; necessidade de acompanhamento longo. |
| Correção proposta | Fonte a preservar, consumidores afetados, responsável, dependências e lote de mudança. |
| Verificação e recuperação | Cenários, critérios de sucesso, artefato anterior, compatibilidade de dados e reversão. |
| Estado e vínculo | Preparado, validado em ensaio/HML, implantado, confirmado em operação ou pendente; PR/commit/documento; Jira apenas quando elegível. |

## 4. Sequência executável

1. **Inventariar:** localizar pontos de entrada, código, documentação, scripts, pipelines, serviços, agendas, bancos, publicações, rotas e backups. Usar busca por arquivos/referências e metadados antes de coletar conteúdo sensível.
2. **Reconciliar:** comparar fonte Git, artefato construído e instalação real. Incluir arquivos montados, argumentos de inicialização e sobreposições de configuração; o digest da imagem sozinho não revela um bind mount divergente.
3. **Agrupar por responsabilidade:** relacionar quem recebe, decide, agenda, executa, grava, publica e observa cada fluxo. Procurar duplicação de efeito e de autoridade, além de código parecido.
4. **Classificar:** preencher a matriz, separar fato de hipótese e priorizar impacto real. Registrar controles existentes antes de propor sua troca.
5. **Preparar correção pequena:** apresentar diff, origem/destino, dependências, teste e reversão. Separar movimentação de arquivos de mudança de regra de negócio sempre que possível.
6. **Validar:** usar cópias privadas, fixtures e fontes simuladas, com agendas e saídas comerciais bloqueadas. Confirmar que a cópia não compartilha banco, volume ou destino de escrita indevido.
7. **Aplicar quando autorizado:** respeitar gates e aprovações vigentes por ação, componente, SHA e validade. Uma revisão nova exige reconferir o alcance da aprovação; nunca contornar a ponte operacional existente.
8. **Observar e documentar:** conferir resultado técnico, publicação e efeito de negócio separadamente. Atualizar fonte canônica e referências no mesmo lote. Preservar lacunas abertas e evidências anteriores.

## 5. Conferência por área

### Código e fronteiras

- Mapear módulos, imports, pontos de entrada e consumidores. Comparar funções repetidas, validadores, clientes HTTP, modelos, configuração e scripts operacionais pelo contrato que executam.
- Verificar caminhos dinâmicos, plugins, empacotamento Windows e uso operacional antes de excluir algo sem referências estáticas. Arquivo gerado deve apontar para fonte e comando de geração.
- Centralizar comportamento comprovadamente equivalente. Preservar políticas específicas; não impor nova linguagem, microsserviços, monorepo ou ferramentas duplicadas para obter uma árvore visualmente uniforme.

### Contratos de negócio e publicação

- Confrontar origem, regras, persistência, consultas e telas para pedidos, itens, frete, cancelamentos, identidade, consentimento, atribuição, repasses e Recompra. Manter FARMA D+25 e PET D+30 como políticas distintas.
- Conferir grão, chaves e janelas; receita de cabeçalho/frete não pode ser multiplicada pelos itens. Comparar totais e cancelamentos na mesma revisão publicada e no mesmo recorte.
- Preservar última READY válida, escritor único, checkpoints, recibos e histórico. Ausência de fonte não autoriza substituir dados válidos por vazio nem declarar cobertura completa.
- Verificar o percurso coleta → análise → conciliação → publicação → leitura no Métricas. Incremental, Noturno e fila de pendências devem seguir o contrato vigente; sucesso de execução não comprova publicação.

### Repositórios, instruções e CI/CD

- Inventariar `AGENTS.md`, overrides, regras globais/de equipe, adaptadores de IA e documentos canônicos. Identificar escopo, carregamento real e imports cruzados; repetição de instruções não aumenta sua autoridade.
- Examinar gatilhos, filtros de caminhos, jobs ignorados, nomes de checks, permissões, runners, artefatos e scripts de release. Um push documental não pode provocar distribuição Windows ou deploy indevido.
- Conferir que checks, artefatos e autorização correspondem à revisão candidata. Preservar histórico e mudanças de terceiros; não resolver divergência sobrescrevendo branch, release ou instalação sem reconciliação.
- Verificar plano, permissões e responsáveis reais antes de exigir recursos de proteção. Registrar limitações; não mudar visibilidade, contratar plano ou inventar revisores.

### n8n e agendamentos

- Catalogar workflow ID, versão, estado ativo, gatilho, agenda/fuso, chamadas, destino, referência de credencial e dono da responsabilidade. Comparar n8n, cron, systemd timers, worker e Windows para localizar disparos sobrepostos.
- Distinguir réplica de execução intencional de cópia ativa acidental. Preservar IDs, URLs de webhook e estado; renomear uma rotina não deve criar outra emissora comercial.
- Verificar exportações sanitizadas, dados fixados e credenciais embutidas. Confirmar edição/versão/licença antes de adotar source control nativo ou queue mode.

### Worker, filas e efeitos externos

- Comparar admissão, concorrência, leases/fencing, timeout, tentativas, retomada e responsabilidade de escrita. A fila pode repetir entregas; o consumidor deve respeitar idempotência e recibos.
- Em resposta externa incerta, reconciliar antes de repetir o efeito. Simular queda após gravação, resposta perdida, lease expirada, reinício, replay e cancelamento em recursos privados.
- Ao trocar uma versão escritora, definir transferência de posse e destino das tarefas em andamento. Impedir sobreposição antiga/nova e preservar checkpoints, recusas, admissões e pendências.

### Docker e VPS

- Registrar projetos Compose efetivos, ordem de arquivos combinados, nomes de recursos, redes, volumes, mounts, permissões, portas, imagens/digests e variáveis por referência. Não imprimir segredos ao inspecionar configuração resolvida.
- Mover uma pasta pode mudar o nome padrão do projeto. Mapear e preservar a identidade dos volumes/redes antes de renomear; recursos antigos não são descartáveis apenas por parecerem órfãos.
- Conferir isolamento de ambientes, portas realmente expostas, prontidão, encerramento gracioso, recursos, retenção de logs e deriva manual. Preservar decisões autorizadas de credenciais compartilhadas quando aplicáveis.

### PostgreSQL e migrações

- Confrontar migrações registradas, schema efetivo, constraints, índices, transações, chaves de idempotência e contratos dos leitores/escritores. Diferenciar redundância útil de índices duplicados sem benefício comprovado.
- Planejar compatibilidade durante a transição e consistência das cargas. Voltar a imagem não reverte schema nem dados; não substituir banco por uma cópia para facilitar a refatoração.
- Verificar contenção, locks, conexões e consultas pelos sintomas observados. Alteração de índices, retenção ou estrutura exige evidência do impacto e recuperação compatível.

### Cloudflare, DNS, Tunnel, Access e origem

- Mapear hostname/path → DNS/proxy → túnel → ingress → Access → regras de transformação/cache → serviço interno. Registrar configuração declarada, aplicada e resultado observado por ambiente.
- Confirmar autoridade local ou remota do túnel (`config_src`/fonte equivalente). Um YAML local não configura um túnel gerenciado remotamente. Réplicas de `cloudflared` podem ser intencionais; conferir se encaminham para destinos coerentes.
- Revisar CNAME/A/AAAA, alvos, proxy e registros órfãos por evidência. DNS e túnel são independentes; múltiplos A/AAAA não são automaticamente duplicação indevida. Não remover registros fora do escopo.
- Em ingress local, conferir primeira correspondência, catch-all e configuração por origem. Usar validação de sintaxe e teste de correspondência suportados pela versão. Correspondência por path não remove prefixo; revisar rewrites também no edge e proxy.
- Conferir aplicações Access por hostname/caminho, precedência de aplicações mais específicas, ordem/ações das políticas e exceções. Não presumir herança nem resolver integração quebrada ampliando Bypass/Everyone.
- Avaliar cache por rota e resposta: login, API e dados privados, cookies, cache key, TTL, Page Rules, Cache Rules, Workers e transformações aplicáveis. A última Cache Rule correspondente pode sobrescrever um ajuste anterior; testar a política efetiva.
- Confrontar protocolo da origem, Host, SNI, certificado/CA, `originServerName`, `matchSNItoHost`, verificação TLS e timeouts nas várias camadas. Não desabilitar verificação de certificado para ocultar incompatibilidade.
- Preservar origem e acesso administrativo privados. Conector saudável ou login Access não comprovam proteção de todos os caminhos nem resultado funcional. Distinguir simulação de regras de tráfego observado, sem expor tokens ou cabeçalhos sensíveis.

### Backup e recuperação

- Comparar timers, scripts, locks, fontes, destinos, retenção e credenciais por referência. Preservar agenda e snapshots existentes; não disparar backup redundante ou limpeza para provar organização.
- Separar execução encerrada, snapshot encontrado, integridade verificada e restauração funcional. `restic check` padrão não lê integralmente os dados; definir alcance e custo da verificação.
- Ensaiar restauração privada com consistência do PostgreSQL, configurações e material de recuperação autorizado, mantendo automações inativas e saídas bloqueadas. Medir recuperação sem apresentar RTO/RPO não acordados como garantia.

## 6. Critérios para corrigir e concluir

- Existe evidência do problema, fonte/contrato a preservar, escopo delimitado e responsável. Incerteza não é resolvida por exclusão ou padronização forçada.
- O diff preserva estado e regras válidas; mudanças funcionais estão explícitas. Testes proporcionais verificam o risco real, incluindo efeitos externos incertos quando afetados.
- Antes de produção, o retorno é executável dentro das autorizações vigentes. Se rollback exige aprovação própria, preparar essa decisão junto da implantação, respeitando ação, SHA e validade.
- Documentação, artefato, revisão instalada e resultado estão reconciliados ou apresentam diferença registrada. Um teste sintático não equivale a implantação validada.
- Classificar a entrega por componente/ambiente: preparado; validado em ensaio; validado em HML; implantado; confirmado em operação; pendente/bloqueado. Sem acesso ou evidência, manter a validação correspondente pendente.

## 7. Jira e acompanhamento

No épico **SIS0013-390**, registrar somente problemas **CRÍTICOS que realmente exijam acompanhamento de longo prazo**, incluindo questões estruturais somente quando atenderem a esse critério. Criticidade e duração são critérios separados. Ajustes pontuais ficam no PR, commit e documentação; não criar tickets por lote, arquivo, checklist ou achado já resolvido sem pendência duradoura.

Antes de criar ou vincular algo, procurar acompanhamento aberto equivalente e confirmar autorização/status. Registrar causa, impacto, responsável, dependências e critério de encerramento. Tickets **Concluídos** e **Cancelados** são apenas consulta: não comentar, editar, reabrir ou alterar status. Uma nova necessidade elegível usa acompanhamento aberto, com referência ao histórico quando útil.

## 8. Referências oficiais

- [Docker: Compose em produção](https://docs.docker.com/compose/how-tos/production/) e [identidade do projeto](https://docs.docker.com/compose/how-tos/project-name/).
- [n8n: source control e ambientes](https://docs.n8n.io/source-control-environments/).
- [Cloudflare: fonte da configuração do túnel](https://developers.cloudflare.com/api/tunnels/config/methods/get/), [ingress local](https://developers.cloudflare.com/tunnel/features/locally-managed-tunnels/configuration-file/) e [roteamento](https://developers.cloudflare.com/tunnel/concepts/routing/).
- [Cloudflare: aplicações Access por caminho](https://developers.cloudflare.com/cloudflare-one/access-controls/policies/app-paths/), [políticas](https://developers.cloudflare.com/cloudflare-one/access-controls/policies/), [precedência de cache](https://developers.cloudflare.com/cache/how-to/cache-rules/order/) e [parâmetros da origem](https://developers.cloudflare.com/tunnel/reference/origin-parameters/).
- [Google SRE: monitoramento](https://sre.google/sre-book/monitoring-distributed-systems/) e [OWASP: logs](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html).
- [Restic: verificação](https://restic.readthedocs.io/en/stable/045_working_with_repos.html) e [restauração](https://restic.readthedocs.io/en/stable/050_restore.html).
