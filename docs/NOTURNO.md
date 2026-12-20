# NexoFlow Noturno

Execute **NexoFlow Noturno.exe** para atualizar Weni, Analytics e Recompra sem confirmações humanas durante a carga. Ao abrir, escolha primeiro **FarmaLíder** ou **Pets Líder**. Depois escolha **[1] Incremental**, **[2] Carga completa 100%** ou **[0] Sair**. Depois da escolha, não será solicitada revisão humana. O Setup instala o executável e seus atalhos. Configure e teste as credenciais e o proxy pelos aplicativos individuais antes da primeira noite.

A sequência é: check-up → Weni no modo escolhido (simulação, auditoria e aplicação) → Analytics no modo escolhido → Recompra (simulação, validação e aplicação) → Analytics incremental para refletir as mudanças finais.

O [check-up operacional](CHECK-UP.md) verifica componentes, sintaxe pública e dependências locais, seguido da auditoria de consistência. O CI executa a suíte de desenvolvimento e os testes do instalador. Os diagnósticos de conexão e as guardas de cada integração continuam obrigatórios.

Os snapshots são gerados novamente a cada execução e aplicados sem abrir Bloco de Notas ou pedir autorização. A Weni também pode excluir duplicados comprovados pelas regras existentes. Identidade, recusa de marketing, escopo dos produtos de cada segmento, propriedade dos pedidos, conflitos e validade do evento D+25/D+30 continuam sendo conferidos. A campanha Weni continua responsável pelo envio das mensagens.

Na Weni, tanto a incremental quanto a carga completa aplicam o snapshot auditado sem recalcular o plano. Cada contato é relido antes da gravação; conflitos e falhas isoladas ficam pendentes para a próxima incremental, sem cancelar os demais. O checkpoint fica no corte da simulação para recuperar mensagens e mudanças posteriores.

Na Recompra 1.5.12, a incremental usa o cache do segmento, contatos Weni alterados desde o cursor com 15 minutos de sobreposição, hashes da base geral atual e os próximos prazos. Reavalia pendências sem cancelar os demais contatos; sem cache compatível, faz a coleta inicial completa. A consulta geral pode continuar integral para descobrir compras que não mudam `modified_on` da Weni, mas isso não obriga milhares de GET/POST individuais. A opção completa cobre 100% da base e conserva o reaproveitamento das consultas. O Analytics final permanece incremental para refletir a Recompra. O programa não importa arquivos XLSX e não configura o agendamento automaticamente.

## Agendar no Windows

No **Agendador de Tarefas**, crie uma tarefa com o horário desejado:

- **Programa:** `C:\NexoFlow\NexoFlow Noturno.exe`.
- **Argumentos:** `--perfil FARMA --incremental` ou `--perfil PET --full`, por exemplo, conforme o modo desejado. O perfil e o modo explícitos dispensam os menus iniciais para permitir o agendamento sem interação.
- **Iniciar em:** `C:\NexoFlow`.
- Use a mesma conta Windows em que as credenciais e o proxy foram configurados.
- Em instâncias simultâneas, selecione **Não iniciar uma nova instância**.
- Se necessário, habilite **Ativar o computador para executar esta tarefa** e mantenha-o conectado à energia e à rede. O computador precisa estar ligado; essa opção pode despertá-lo da suspensão.

A rotina não solicita privilégios administrativos. Ela pode executar sem sessão interativa se a conta usada pela tarefa tiver acesso à instalação, às credenciais Weni e PostgreSQL, aos dados locais e à rota de rede. Teste a tarefa manualmente com essa conta antes de deixá-la agendada.

Na atualização para a versão 1.5.65, revise o executável, os argumentos e a conta de cada tarefa existente. Use o mesmo `InstallDir` para a ação e o diretório inicial. Tarefas antigas de configuração ou migração de Sheets devem ser desabilitadas no Agendador. O Noturno registra `DS_GOOGLE_SHEETS_DESATIVADO` quando o perfil ainda usa o backend antigo. Configure e valide o PostgreSQL do mesmo segmento e ambiente antes de retomar.

## Conferir pela manhã

Ao abrir o executável em um terminal interativo, a janela permanece aberta após sucesso, resultado parcial ou erro, inclusive falhas de inicialização. O resultado e o caminho dos relatórios ficam visíveis até você pressionar **ENTER**. A trava da carga é liberada antes dessa espera, permitindo uma nova execução mesmo com a janela anterior aberta. A opção **[0] Sair** fecha o menu normalmente.

A confirmação final usa o teclado do console, mesmo com a entrada padrão redirecionada ou encerrada. Teclas acumuladas durante a carga são descartadas; somente um novo ENTER após o resumo fecha a janela.

Tarefas agendadas sem console interativo encerram ao terminar e preservam o código de saída e os relatórios em arquivo. Para deixar a janela visível, execute com uma sessão interativa do usuário.

Cada execução preserva seus arquivos em `logs/noturno/<execução>/` (Farma) ou `logs/PET/noturno/<execução>/` (Pets): `resultado.json`, `execucao.log` e os snapshots de Weni e Recompra. Os relatórios são privados e podem conter dados de contatos; não os publique.

Código **0** indica sequência concluída; **3**, resultado com pendências; outros códigos indicam interrupção. O resumo registra a etapa e o código de saída. Falha crítica impede as etapas seguintes; pendências individuais seguem o tratamento específico de cada etapa. Pendências isoladas da Weni ficam para a próxima incremental.

Na Recompra, contatos com erro de consulta não recebem alterações nem nova inclusão. Os demais são revalidados e aplicados, e o Analytics final continua mesmo com pendências isoladas. O resultado permanece com código **3**, sem apresentar a execução como totalmente concluída. A próxima carga gera uma nova revisão e reconsulta os pendentes. Estado/auditoria indisponível, revisão inválida e resultado incerto após POST continuam interrompendo a rotina.

Erros da consulta e decisões finais aparecem separadamente no log e no relatório. O `resultado.json` também inclui esse diagnóstico agregado na etapa de simulação da Recompra, sem dados pessoais.

A revisão da Recompra é renovada uma vez se atravessar a mudança de dia. Outras falhas de aplicação não são repetidas automaticamente pelo orquestrador. Gravações confirmadas permanecem salvas; respostas incertas continuam sujeitas à reconciliação e ao bloqueio contra duplicidade da Recompra. Não apague arquivos de estado para tentar novamente.

Desde a 1.5.5, pode executar um Noturno FARMA e outro PET ao mesmo tempo no mesmo computador. Não execute outra carga do mesmo segmento enquanto seu Noturno estiver ativo. Os executáveis e a entrada BAT usam travas por segmento, além do bloqueio próprio da rotina. Instalação e desinstalação exigem os dois segmentos parados. Os atalhos individuais continuam solicitando revisão humana.

Crie duas tarefas separadas no Agendador, uma com `--perfil FARMA` e outra com `--perfil PET`. Mantenha “Não iniciar uma nova instância” em cada tarefa. Versões anteriores ainda usam trava global; atualize a instalação inteira antes de tentar paralelismo. API, proxy e PostgreSQL continuam compartilhando capacidade e podem reduzir a velocidade quando as cargas coincidem. Não há garantia de ganho proporcional.

Na 1.5.6, o check-up inspeciona o launcher Weni sem iniciar uma segunda carga. Os testes de desinstalação usam cópias temporárias com travas próprias; a manutenção real continua bloqueada enquanto houver carga FARMA ou PET.

Na 1.5.7, falhas individuais de consulta no Analytics permanecem pendentes sem interromper os outros registros por percentual de erros. O código 3 indica conclusão parcial e preserva o marco incremental; o Noturno continua as demais etapas. Falhas de autenticação, circuito aberto e problemas estruturais continuam bloqueantes. Na Recompra PET, a conferência usa campos físicos para evitar conflito falso entre `compra_recente` e o alias analítico `ultima_compra`.

Na 1.5.8, `ultimoPedido: null` é tratado como cliente sem pedido, sem erro de consulta ou validação de segmento de um pedido inexistente. Não gera venda ou inclusão na Recompra, não tenta substituir o null por um pedido antigo da Weni e não apaga o histórico armazenado. O próximo carregamento consulta novamente a fonte oficial.

Na 1.5.9, a etapa Weni consulta eventos CTWA e reconcilia anúncios; o Analytics seguinte leva os campos aos destinos do segmento. A Recompra não usa clique como prova de venda. Pendências Meta conservam cursor separado. Veja [Anúncios Meta](RASTREAMENTO_META.md).

## Correções da 1.5.12

A preparação PET não exige, calcula ou grava maioridade. O endereço deve corresponder ao pedido do mesmo segmento. A etapa Recompra separa persistência somente local de escrita remota e usa a seleção incremental descrita no [guia de Recompra](README%20RECOMPRA.md). A política de D+25/D+30, recusas, cancelamentos, auditoria e proteção contra repetição permanece ativa. Benchmarks e limites da validação estão no [relatório técnico](RELATORIO%20OTIMIZACAO%201.5.12.md).

## Integração Meta Ads da 1.5.13

A etapa Analytics também executa a integração nativa Meta quando habilitada no perfil, sem iniciar Codex CLI ou servidor MCP. A simulação, revisão de schemas/destinos e os checkpoints por conta e segmento continuam obrigatórios. Nenhuma campanha é alterada. Veja o [guia Meta nativo](META%20ADS%20NATIVO.md) antes de ativar a primeira coleta.

## Atualização 1.5.14

Com Meta habilitada, o Analytics prepara ou retoma as cinco abas adicionais de cada segmento nos arquivos Sheets já configurados, somente com cabeçalhos canônicos. Divergências exigem revisão manual; históricos e destinos existentes são preservados. O resumo final identifica gravações confirmadas, pendências, causa e checkpoint de cada fonte. Uma etapa parcial mantém código 3 e não apaga as operações concluídas. A Recompra distingue planos aplicados, estado local e escritas reais na Weni.

O Noturno Windows continua autônomo e pode ser agendado localmente. O [NexoFlow Hub](planejamento/README.md), em homologação Linux isolada para VPS, Docker e n8n, permanece independente e sem integração comercial ativada com o Windows.
