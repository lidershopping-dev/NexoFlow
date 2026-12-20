# NexoFlow: Claude Code

@./AGENTS.md
@./docs/ai/PROJECT_CONTEXT.md

Use a matriz de leitura do contexto comum para carregar somente os contratos necessários à tarefa. Reutilize leituras confirmadas da mesma revisão.

Os imports acima são deliberados: este adaptador preserva a entrada comum mesmo quando a existência de CLAUDE.md muda a descoberta automática de AGENTS.md.

Confira o carregamento na versão instalada conforme `docs/ai/COMPATIBILIDADE.md`. Não altere configurações globais ou permissões para fazer o adaptador funcionar.
