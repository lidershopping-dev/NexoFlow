# Histórico das instruções e releases

Os registros abaixo foram extraídos do [AGENTS.md da revisão de origem](https://github.com/felipetelesbarbosa/NexoFlow/blob/569c51ff4a7403770b8d3a003c16b5a07157b162/AGENTS.md). Cada registro descreve seu corte. A [Base Mestre](../planejamento/DIRETRIZES_E_CONHECIMENTO_NEXOFLOW.md) indica o estado vigente. O [changelog](../../CHANGELOG.md) preserva o histórico público de código.

## Registros de 30/11 e 03/12

### Auditoria operacional de 03/12/2026 (Belém)

Use a [auditoria de 03/12](../../docs/auditoria/2026-12-03/README.md) para identificar a distribuição Windows, evidência por executor e revisão comercial. O recibo confirma gravações da Recompra FARMA na nuvem, com resultado parcial. Para o Noturno e a contingência, confira a tarefa instalada, o responsável pela escrita e os recibos do ciclo. Use as orientações da operação de 30/11 como contexto do respectivo corte.

### Registro operacional de 30/11/2026 (Belém)

Na nuvem, use o nome **NexoFlow Incremental** para o processo antes chamado Noturno; preserve o nome histórico do Windows, identificadores técnicos `noturno`, contratos e checkpoints. O Hub e a Central têm ambientes distintos; produção é a entrada padrão quando autorizada. Padronize n8n e fluxos próprios do NexoFlow como `Segmento · Objetivo · Produção/Homologação`; use `NexoFlow` para rotinas compartilhadas. Publique apenas workflows aprovados no destino correto; preserve versões anteriores, não elimine fluxos comerciais e não duplique escritas Windows/Hub.

A Central exibe consumo de APIs instrumentadas e um catálogo de integrações (Nuvem e Windows) sem estatísticas inventadas. Mantenha a documentação OpenAPI/Swagger de Hub e Central separada por ambiente, somente leitura. Pendências recuperáveis são `Sucesso*`, não incidentes graves. A Central implantada em 30/11 foi validada no SHA `f234236dff557eb2414b30d9630c5e0b191d3299` (repasse privado; código da revisão de implantação ainda não está sincronizado com este branch). O processo Incremental integral continua em homologação; não interprete a cadência alvo como agendas já ativas. Conservar Recompra v199 e a regra de único escritor; conferir estado real antes de publicar. Detalhes: [Central](../../hub/CENTRAL.md) e [Base Mestre](../../docs/planejamento/DIRETRIZES_E_CONHECIMENTO_NEXOFLOW.md).

Comece em [Operação Windows, VPS e Looker](../../docs/OPERACAO_WINDOWS_VPS.md) e no [guia de instalação](../../docs/README%20INSTALACAO.md). O fluxo comercial FARMA usa Windows → API publicadora privada → PostgreSQL na VPS → API leitora → Apps Script → Looker Studio. A distribuição Windows oferece Weni, Analytics, Recompra e Noturno. Use a matriz auditada para verificar qual executor responde pela rotina no ambiente atual. No modo PostgreSQL do perfil, use a credencial privada do destino. Em 30/11, o Google Sheets ainda atendia componentes legados do relatório.

Confirme separadamente `VERSION`, release, versão instalada no PC, perfil, ambiente, estado da publicação READY e fonte dos componentes no Looker oficial. Preserve a separação FARMA/PET e homologação/produção. As entradas de release abaixo registram estados históricos.

## Releases e evidências dos respectivos cortes

### NexoFlow 1.5.59 publicada

Publicada em **23/11/26 20:23:43 (Belém)**. [Release](https://github.com/felipetelesbarbosa/NexoFlow/releases/tag/v1.5.59) · [Commit](https://github.com/felipetelesbarbosa/NexoFlow/commit/3159cb44e67d6b1c89ef89bc95a59b7ede06c021) · [CI Windows e pacotes](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/45285569537) · [CodeQL](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/45285569392) · [Meta](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/45285569385) · [Publicação](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/45288357131).

Os dois ZIPs públicos coincidiram com os hashes da preparação aprovada. A conferência verificou CRC, versão, 621 entradas do manifesto do Setup e os módulos alterados. Para instalar no Windows, selecione **Atualizar mantendo dados**.

### NexoFlow 1.5.63 publicada

Publicada em **25/11/26 13:53:52 (Belém)**. [Release](https://github.com/felipetelesbarbosa/NexoFlow/releases/tag/v1.5.63) · [Commit](https://github.com/felipetelesbarbosa/NexoFlow/commit/fb182b19effcb6d3659dede72100d14a272c0ff4) · [CI Windows e pacotes](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/45654339845) · [CodeQL](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/45654339456) · [Meta](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/45654339566) · [Publicação](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/45658772259).

Os downloads públicos passaram na conferência de SHA-256, CRC, versão e módulos do commit. O manifesto do Setup teve 621 entradas conferidas. A correção usa o horário de observação dos últimos pedidos no Analytics FARMA com PostgreSQL. A publicação comercial continua em homologação.

### NexoFlow 1.5.62 publicada

Publicada em **25/11/26 08:52:45 (Belém)**. [Release](https://github.com/felipetelesbarbosa/NexoFlow/releases/tag/v1.5.62) · [Commit](https://github.com/felipetelesbarbosa/NexoFlow/commit/5376f9b929ac3782949c9ba4c5ef6694778bf8b5) · [CI Windows e pacotes](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/45399924799) · [CodeQL](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/45399924838) · [Meta](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/45399924837) · [Publicação](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/45608401200).

A conferência dos downloads verificou SHA-256, CRC, 621 entradas do manifesto do Setup e os módulos de atribuição e conector do commit. A validação comercial FARMA precisa de uma carga de homologação com dados reais antes da ativação em produção.

### NexoFlow 1.5.58 publicada

Publicada em **23/11/26 19:31:19 (Belém)**. [Release](https://github.com/felipetelesbarbosa/NexoFlow/releases/tag/v1.5.58) · [Commit](https://github.com/felipetelesbarbosa/NexoFlow/commit/86180d2fa06b18d2bc1ac9f7d7faf1e99cfad7c6) · [CI Windows e pacotes](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/45277128402) · [CodeQL](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/45277128575) · [Meta](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/45277128475) · [Publicação](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/45280368979).

Os dois ZIPs públicos coincidiram com os da preparação aprovada. A conferência dos downloads verificou SHA-256, CRC, manifesto do Setup, módulos Python e versão dos executáveis. Para instalar no Windows, selecione **Atualizar mantendo dados**.

### NexoFlow 1.5.57 publicada

Publicada em **23/11/26 11:57:49 (Belém)**. [Release](https://github.com/felipetelesbarbosa/NexoFlow/releases/tag/v1.5.57) · [Commit](https://github.com/felipetelesbarbosa/NexoFlow/commit/61478b8246e4c4eeb6f3d4f13080528fd45d8804) · [CI Windows e pacotes](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/45193757790) · [CodeQL](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/45193757662) · [Meta](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/45193757880) · [Publicação](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/45199767186).

Os dois ZIPs públicos coincidiram com os da preparação aprovada. A conferência dos downloads verificou SHA-256, CRC, manifesto do Setup, módulos Python e versão dos executáveis. Para instalar no Windows, selecione **Atualizar mantendo dados**.

### NexoFlow 1.5.56 publicada

Publicada em **23/11/26 08:47:51 (Belém)**. [Release](https://github.com/felipetelesbarbosa/NexoFlow/releases/tag/v1.5.56) · [Commit](https://github.com/felipetelesbarbosa/NexoFlow/commit/373d67fe75cd0546c897c6677b6d01892f0a9094) · [CI Windows e pacotes](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/45165665905) · [CodeQL](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/45165665910) · [Meta](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/45165665918) · [Publicação](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/45168297830).

Os dois ZIPs públicos coincidiram com os da preparação aprovada. A conferência dos downloads verificou SHA-256, CRC, manifesto do Setup, módulos Python e versão dos executáveis. Para instalar no Windows, selecione **Atualizar mantendo dados**.

### NexoFlow 1.5.55 publicada

Publicada em **22/11/26 22:40:54 (Belém)**. [Release](https://github.com/felipetelesbarbosa/NexoFlow/releases/tag/v1.5.55) · [Commit](https://github.com/felipetelesbarbosa/NexoFlow/commit/29e81171073af86a6d8920a5ebc93fe51f86e5ef) · [CI Windows e pacotes](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/45094283163) · [CodeQL](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/45094283236) · [Meta](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/45094283210) · [Publicação](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/45095870575).

Os dois ZIPs públicos coincidiram com os da preparação aprovada. A conferência dos downloads verificou SHA-256, CRC, manifesto do Setup, módulos Python e versão dos executáveis. Para instalar no Windows, selecione **Atualizar mantendo dados**.

### NexoFlow 1.5.54 publicada

Publicada em **22/11/26 19:55:07 (Belém)**. [Release](https://github.com/felipetelesbarbosa/NexoFlow/releases/tag/v1.5.54) · [Commit](https://github.com/felipetelesbarbosa/NexoFlow/commit/671b32b9316d3c69b76e58609247f47bfbcee458) · [CI Windows e pacotes](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/45078727882) · [CodeQL](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/45078727842) · [Meta](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/45078727843) · [Publicação](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/45080319017).

Os dois ZIPs públicos coincidiram com os da preparação aprovada. A conferência dos downloads verificou SHA-256, CRC, manifesto do Setup, módulos Python e versão dos executáveis. Para instalar no Windows, selecione **Atualizar mantendo dados**.

### NexoFlow 1.5.53 publicada

Publicada em **22/11/26 13:02:56 (Belém)**. [Release](https://github.com/felipetelesbarbosa/NexoFlow/releases/tag/v1.5.53) · [Commit](https://github.com/felipetelesbarbosa/NexoFlow/commit/c9352161510715f60c32c0c9ec75cdf60566b810) · [CI Windows e pacotes](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/45039946763) · [CodeQL](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/45039946748) · [Meta](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/45039946746) · [Publicação](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/45041587508).

Os dois ZIPs públicos coincidiram com os da preparação aprovada. A conferência dos downloads verificou SHA-256, CRC, manifesto do Setup, módulos Python e versão dos executáveis. Para instalar no Windows, selecione **Atualizar mantendo dados**.

### NexoFlow 1.5.52 publicada

Publicada em **21/11/26 02:11:52 (Belém)**. [Release](https://github.com/felipetelesbarbosa/NexoFlow/releases/tag/v1.5.52) · [Commit](https://github.com/felipetelesbarbosa/NexoFlow/commit/70f77ab5ab1be2602b290f519408e9c4db2dddb8) · [CI Windows e pacotes](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/44867735796) · [CodeQL](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/44867735795) · [Meta](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/44867735815) · [Publicação](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/44869685131).

Os dois ZIPs públicos coincidiram byte a byte com os pacotes aprovados. Foram conferidos os hashes, o CRC e o manifesto do Setup, os módulos de app/ e a versão dos oito executáveis Windows. A conexão automática testa HTTPS direto. O Analytics informa o progresso, reconcilia itens removidos na etapa 2/4 e pode abortar sua revisão aberta após erro impeditivo confirmado. Os horários para o operador usam DD/MM/AA HH:MM:SS. [Operação](../../docs/OPERACAO_WINDOWS_VPS.md).

### NexoFlow 1.5.51 publicada

Publicada em **20/11/2026, 22:11:01 (America/Fortaleza)**. [Release](https://github.com/felipetelesbarbosa/NexoFlow/releases/tag/v1.5.51) · [Commit](https://github.com/felipetelesbarbosa/NexoFlow/commit/13b582bcde6985ae0a2f0b73bf771ac08e9fbe3a) · [CI Windows e pacotes](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/44846369197) · [CodeQL](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/44846369191) · [Meta](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/44846369284) · [Publicação](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/44848544427).

Os dois ZIPs públicos coincidiram byte a byte com os pacotes aprovados. Foram conferidos os hashes, o CRC e os 129 módulos Python de app/, incluindo o cache corrigido nos dois pacotes Windows. [Operação](../../docs/OPERACAO_WINDOWS_VPS.md).

### NexoFlow 1.5.50 publicada

Publicada em **20/11/2026, 19:45:04 (America/Fortaleza)**. [Release](https://github.com/felipetelesbarbosa/NexoFlow/releases/tag/v1.5.50) · [Commit](https://github.com/felipetelesbarbosa/NexoFlow/commit/0c6587586bcc7c9e665223b077caf2077304e389) · [CI Windows e pacotes](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/44829026869) · [CodeQL](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/44829026846) · [Meta](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/44829026868) · [Publicação](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/44831416055).

Os dois ZIPs públicos coincidiram byte a byte com os pacotes aprovados. Foram conferidos os hashes, o CRC e os módulos e BAT alterados nos dois pacotes Windows. [Operação](../../docs/OPERACAO_WINDOWS_VPS.md).

### NexoFlow 1.5.49 publicada

Publicada em **20/11/2026, 17:58:58 (America/Fortaleza)**. [Release](https://github.com/felipetelesbarbosa/NexoFlow/releases/tag/v1.5.49) · [Commit](https://github.com/felipetelesbarbosa/NexoFlow/commit/3e72ea40887142e4ac22e08449b65c60424888f0) · [CI Windows e pacotes](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/44813287021) · [CodeQL](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/44813287015) · [Meta](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/44813287012) · [Publicação](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/44816131177).

Os dois ZIPs públicos coincidiram byte a byte com os pacotes aprovados. Foram conferidos os hashes, o CRC e os módulos de estado do publicador usados no Windows. [Operação](../../docs/OPERACAO_WINDOWS_VPS.md).

### NexoFlow 1.5.48 publicada

Publicada em **20/11/2026, 00:18:11 (America/Fortaleza)**. [Release](https://github.com/felipetelesbarbosa/NexoFlow/releases/tag/v1.5.48) · [Commit](https://github.com/felipetelesbarbosa/NexoFlow/commit/ed067d76c29fcb94e33ef94bd3b0600f840e8029) · [Validação Windows e pacotes](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/44664424134) · [Publicação](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/44666740087).

Os dois ZIPs públicos passaram nas verificações de SHA-256, CRC, versão e contrato histórico. Analytics e Noturno FARMA localizam o XLSX de Salas e leem as datas dos atendimentos. O Flows v2 sustenta o cálculo na ausência do XLSX quando há evidência suficiente.

### NexoFlow 1.5.47 publicada

Publicada em **19/11/2026, 16:14:22 (America/Sao_Paulo)**. [Release](https://github.com/felipetelesbarbosa/NexoFlow/releases/tag/v1.5.47) · [Commit](https://github.com/felipetelesbarbosa/NexoFlow/commit/2d9332010e26839774da33fe91ccf33dd2c95594) · [CI, pacotes e publicação](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/44591238396) · [CodeQL](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/44591238437) · [Meta](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/44591238607).

SHA-256 e CRC dos dois ZIPs públicos conferidos. Analytics e Noturno FARMA suportam a atribuição comercial a partir do XLSX de Salas, do Flows e dos pedidos oficiais. O leitor e o conector da VPS de produção já expõem os campos. A instalação, a configuração e a primeira carga do Windows FARMA são verificações próprias. [Operação atual](../../docs/OPERACAO_WINDOWS_VPS.md)

### NexoFlow 1.5.46 publicada

Publicada em **19/11/2026, 11:11:43 (America/Sao_Paulo)**. [Release](https://github.com/felipetelesbarbosa/NexoFlow/releases/tag/v1.5.46) · [Commit](https://github.com/felipetelesbarbosa/NexoFlow/commit/53db8ec6e89f27883bc12e535a5da56b3f3bd2b1) · [CI e pacotes](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/44537082625) · [CodeQL](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/44537082557) · [Meta](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/44537082678) · [Publicação](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/44541000441).

Os downloads públicos coincidiram com os artefatos aprovados por SHA-256 e CRC. A auditoria FARMA registra evidência CTWA para pedidos paginados. A inclusão dessa origem no CPA e ROAS depende de uma janela comercial homologada. A conferência dos eventos dos três pedidos de novembro depende da execução no Windows FARMA. [Operação atual](../../docs/OPERACAO_WINDOWS_VPS.md)

### NexoFlow 1.5.45 publicada

Publicada em **18/11/2026, 17:44:58 (America/Fortaleza)**. [Release](https://github.com/felipetelesbarbosa/NexoFlow/releases/tag/v1.5.45) · [Commit](https://github.com/felipetelesbarbosa/NexoFlow/commit/4de6b20276fb8b590e4a34ebb984786e73de2a65) · [CI e pacotes](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/44390565728) · [CodeQL](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/44390565773) · [Meta](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/44390565719) · [Publicação](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/44394165244).

Os ZIPs públicos coincidiram com os pacotes da preparação aprovada no mesmo SHA. Foram conferidos SHA-256, CRC, manifesto, módulos e versão dos executáveis x64. A homologação local cobriu o reenvio após perda de resposta, a separação dos destinos, o bloqueio por anúncio e a leitura com papel restrito. A validação comercial continua na cópia e na VPS de homologação.

### NexoFlow 1.5.44 publicada

Publicada em **18/11/2026, 08:46:25 (America/Fortaleza)**. [Release](https://github.com/felipetelesbarbosa/NexoFlow/releases/tag/v1.5.44) · [Commit](https://github.com/felipetelesbarbosa/NexoFlow/commit/69ac78e1b7d31a4d723ea79555f5cfb8fe805987) · [CI e pacotes](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/44294204863) · [CodeQL](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/44294204798) · [Publicação](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/44297634663).

A distribuição corrigiu a sondagem HTTPS das dependências do Setup. Os testes cobriram recuperação de timeout, recusa de proxy e restauração do Setup no Windows. Os downloads públicos reproduziram os hashes dos ZIPs aprovados e passaram nas conferências de CRC, manifesto, módulos e executáveis. A instalação com o proxy corporativo real continua pendente de conferência no PC do operador.

### NexoFlow 1.5.43 publicada

Publicada em **18/11/2026, 03:11:43 (America/Fortaleza)**. [Release](https://github.com/felipetelesbarbosa/NexoFlow/releases/tag/v1.5.43) · [Commit](https://github.com/felipetelesbarbosa/NexoFlow/commit/35764b7e1333bc6dc1fc2f45e5a54302c92c20b7) · [CI e pacotes](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/44246909363) · [CodeQL](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/44246909339) · [Publicação](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/44249465667).

Os downloads públicos passaram na comparação com os artefatos aprovados, nos CRCs, nos hashes do manifesto do Setup e na verificação dos módulos e dos executáveis Windows x64. O token do perfil consulta o Flows v2. No recorte real FARMA de 01 a 06/11/2026, as quatro contagens diárias conciliaram com o Insights. A troca da ds136 no Looker depende da homologação na cópia do relatório.

### NexoFlow 1.5.42 publicada

Publicada em **17/11/2026, 20:52:15 (America/Fortaleza)**, no [commit `f4a9ecf78bdff2158a7f2e9451248bc784c54879`](https://github.com/felipetelesbarbosa/NexoFlow/commit/f4a9ecf78bdff2158a7f2e9451248bc784c54879). [Release](https://github.com/felipetelesbarbosa/NexoFlow/releases/tag/v1.5.42) · [CI e pacotes](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/44199455757) · [CodeQL](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/44199455758) · [Meta nativo](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/44199455745) · [Publicação](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/44203002028).

O Setup distribui o cliente Meta Ads nativo de leitura utilizado pelo Analytics e Noturno. Removidos o servidor Meta Ads MCP local, seu ambiente dedicado e os auxiliares de instalação do MCP e do Codex CLI. A atualização Preserve conserva as credenciais existentes e o programa do perfil do usuário fica fora do instalador NexoFlow.

### NexoFlow 1.5.41 publicada

Publicada em **15/11/2026, 12:53:30 (America/Fortaleza)**, SHA `abdb789c20c42f4e0c22799c47a73993f23b2d04`. [Release](https://github.com/felipetelesbarbosa/NexoFlow/releases/tag/v1.5.41), [preparação e pacotes](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/43730215188), [CodeQL](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/43730215202), [Meta](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/43730215178) e [publicação com os mesmos artefatos](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/43732329821) aprovados. Downloads públicos conferidos: SHA-256, CRC, 593 entradas do manifesto, 124 módulos e 586 arquivos do commit por pacote, executáveis x64 1.5.41.0. Sem instalador Python ou dados comerciais nos ZIPs. A 1.5.40 e anteriores preservadas. Nenhuma implantação/recuperação comercial executada.

### NexoFlow 1.5.40 publicada

Publicada em **13/11/2026, 00:41:51 (America/Fortaleza)**, SHA `c5da21c05c9a8c220bb55538b74957e8052e8624`. [Release](https://github.com/felipetelesbarbosa/NexoFlow/releases/tag/v1.5.40), [CI e pacotes](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/43357598802), [CodeQL](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/43357599045), [Meta](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/43357598808) e [publicação](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/43360624111). Downloads públicos conferidos: SHA-256, CRC, 580 entradas do manifesto, 123 módulos e 573 arquivos do commit por pacote, executáveis x64 1.5.40.0. Sem instalador Python nos dois ZIPs; fallback oficial com hash fixado e testes Windows aprovados. Corrige chaves de Metricas_Diarias/BI_Ads e ativa quota na exportação. Contrato exige serviços/conector alinhados pelo Work antes da publicação de dados. Nenhuma implantação ou carga comercial executada; versões anteriores preservadas.

Manter os próximos pacotes sem instalador Python; preservar reaproveitamento do Python existente e download oficial verificado quando necessário.

### NexoFlow 1.5.39 publicada

Publicada em **12/11/2026, 23:42:16 (America/Fortaleza)**, SHA `25f287dbc21a51e3702eeb04fda27469cbe2a27a`. [Release](https://github.com/felipetelesbarbosa/NexoFlow/releases/tag/v1.5.39), [CI e pacotes](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/43351527380), [CodeQL](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/43351527378), [Meta](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/43351527469) e [publicação](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/43353932051). Downloads públicos conferidos: SHA-256, CRC, 579 entradas do manifesto, 123 módulos por pacote, código do diagnóstico e versões x64. Diagnóstico identifica tabela/campos/posições do conflito sem escolher uma linha divergente. Causa comercial ainda pendente; nenhuma carga comercial executada. Releases anteriores preservadas.

Diretriz do usuário para os próximos releases: não incluir o instalador do Python nos pacotes publicados. A 1.5.39 foi gerada antes dessa mudança; implementar e validar no próximo release a obtenção do Python quando necessário, preservando instalação, integridade, Preserve/Clean e rollback.

### NexoFlow 1.5.38 publicada

Publicada em **12/11/2026, 22:39:37 (America/Fortaleza)**, SHA `ace7c8f12361fe2bc0256323cb59f3b56b55cd0d`. [Release](https://github.com/felipetelesbarbosa/NexoFlow/releases/tag/v1.5.38), [CI e pacotes](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/43343660933), [CodeQL](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/43343660702), [Meta](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/43343660704) e [publicação com os mesmos artefatos](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/43346458099). Downloads públicos conferidos: SHA-256, CRC, 579 entradas do manifesto, 123 módulos por pacote e versões x64 dos executáveis. Corrige cabeçalhos reordenados na exportação Sheets/PostgreSQL. Nenhuma carga, alteração de planilha ou implantação comercial executada. A 1.5.37 e anteriores permanecem intactas.

### NexoFlow 1.5.37 publicada

Publicada em **12/11/2026, 19:18:38 (America/Fortaleza)**, SHA `2683717431b1c4313efaaaef35cfaaf20236958a`. [Release](https://github.com/felipetelesbarbosa/NexoFlow/releases/tag/v1.5.37), [CI e pacotes](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/43314024652), [CodeQL](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/43314024795), [Meta](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/43314026009) e [publicação reutilizando os artefatos](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/43318519275). Downloads públicos conferidos: hashes, CRC, 571 entradas do manifesto, 123 módulos e versões dos executáveis. Sem implantação ou migração comercial.

Contrato definitivo Data Studio opt-in: `app/ds_backend`, `integrations/datastudio`, `connectors/datastudio_api`. Preservar o piloto e a migração 001 já aplicada; usar a 002 aditiva. Sheets continua padrão. Publicação de código não autoriza afirmar migração comercial. Ver docs/MIGRACAO WINDOWS POSTGRESQL DATA STUDIO.md.

### NexoFlow 1.5.36

A correção de leitura posterior à 1.5.36 usa a visão dedicada `farma.produtos_itens_datastudio` (migração aditiva 002). A visão de sete campos `farma.produtos_itens` e suas permissões Metabase são preservadas. Checkout Linux e Apps Script exigem o SHA validado da correção; Windows/publicador continuam 1.5.36. Ver docs/CORRECAO VISAO API BI ITENS.md. Não executar migração/carga comercial no trabalho Codex nem desbloquear estados à mão.

A distribuição 1.5.36 foi publicada em 12/11/2026, 03:06:30 (America/Fortaleza), no SHA `2cc09b864efedbb0ca2d2dc10c62c6bc23091e61`. CI, PostgreSQL/Docker, matriz Windows, Setup Preserve/Clean/rollback e pacotes aprovados; downloads públicos conferidos. O envio BI_Itens FARMA e a leitura Data Studio pelo piloto PostgreSQL continuam opt-in e dependem da implantação/homologação do Work. Não houve carga comercial, mudança na VPS ou migração da fonte de produção nesta entrega. Ver docs/BI ITENS POSTGRESQL FARMA.md.

A 1.5.35 foi publicada em 11/11/2026, 21:23:49 (America/Fortaleza), no SHA `c6204f0535914c48fec71ce5c009f0e8f9a1884a`. Checks, pacotes e downloads públicos conferidos. A 1.5.34 e anteriores permanecem intactas. A validação comercial da BI_Itens no Data Studio continua pendente.

A distribuição 1.5.34 foi publicada em 11/11/2026, 19:12:49 (America/Fortaleza), no SHA a25ae828b6dc732ecfcafa60db145e8cf27c84f5. A recuperação de resposta incerta da trava Sheets foi validada nos pacotes Windows; downloads públicos conferidos. A 1.5.33 e anteriores permanecem intactas. Isso não comprova recuperação da carga comercial nem resolve o aviso de reagregação do Data Studio.

A distribuição 1.5.33 foi publicada em 10/11/2026, 23:28:34 (America/Fortaleza), no SHA 7884d7007fd0c65cbf90bfc30c5c35dc6c9056fb, com recuperação da leitura da trava Sheets após 429/5xx. A 1.5.32 e as anteriores permanecem intactas. Os downloads públicos foram conferidos. Não executar cargas comerciais por causa de uma publicação de código.
