# Compatibilidade e carregamento das instruções multi-IA

Referência documental: 15/12/2026. Escopo: instalação dos arquivos de orientação do NexoFlow, sem deploy.

## Estado da validação

Este pacote permite verificar arquivos, caminhos, sintaxe e organização. **O carregamento real permanece pendente em todos os clientes.** Não foram comprovados versão instalada, configuração efetiva, descoberta de arquivos ou comportamento de Codex, Claude, Gemini, Cursor e Windsurf no computador de uso. Uma conferência estrutural não substitui esse ensaio.

## Desenho compartilhado

- `docs/ai/PROJECT_CONTEXT.md` concentra o contexto essencial e a matriz de leitura por tarefa.
- `AGENTS.md` é enxuto e manda ler essa fonte explicitamente; não depende de uma suposta expansão universal de imports.
- `CLAUDE.md` e `GEMINI.md` importam `@./AGENTS.md` e `@./docs/ai/PROJECT_CONTEXT.md`. Nos arquivos reais, essas linhas ficam fora de crases e blocos de código.
- Regras de Cursor e Windsurf são despachantes curtos: indicam o que ler com as ferramentas do agente, sem copiar políticas inteiras.
- Documentos especializados preservam contratos, procedimentos e histórico. A fonte canônica indica quando lê-los, sem importar toda a documentação em cada sessão.
- A Base Mestre existente continua sendo a referência arquitetural e operacional. Nenhum adaptador concede acesso, substitui aprovação ou prova uma implantação.

## Instalação e migração segura

1. Identifique a raiz correta do repositório, a revisão atual e todos os arquivos de instrução já existentes, inclusive os locais e ancestrais aplicáveis.
2. Faça a matriz regra antiga → destino → validade. O `AGENTS.md` consultado na preparação tinha aproximadamente 48 KB; não o substitua pelo adaptador antes de preservar os contratos ativos em documentos apropriados.
3. Compare o pacote com os arquivos existentes e integre somente os diffs pertinentes. Preserve alterações de outras pessoas e a política vigente de trabalho na `main` até uma transição expressamente autorizada.
4. Confira imports e referências, sem ciclos. Durante a transição, importar o `AGENTS.md` antigo pode carregar contexto grande; registre essa condição e conclua a migração documental antes de considerar o carregamento enxuto.
5. Confira gatilhos de publicação antes de enviar mudanças ao GitHub. Instalar arquivos de orientação não autoriza push, alteração de proteções ou execução de pipelines com efeitos externos fora do escopo vigente.
6. Abra uma sessão nova ou recarregue o contexto pelo mecanismo da versão instalada. Execute o ensaio de descoberta descrito abaixo antes de declarar compatibilidade operacional.

Não altere arquivos pessoais, configurações globais, `settings`, permissões, regras de aprovação ou controles administrativos para fazer o pacote parecer compatível. Se houver conflito, registre-o e continue as tarefas independentes autorizadas.

## Matriz por cliente

| Cliente | Entrada do pacote | Mecanismo adotado | Conferência necessária |
| --- | --- | --- | --- |
| Codex | `AGENTS.md` | Instrução explícita para ler a fonte canônica | Cadeia global/projeto/local, overrides e limite efetivo |
| Claude Code | `CLAUDE.md` | Imports nativos dos dois arquivos indicados | Versão, imports, arquivos ancestrais e contexto efetivamente carregado |
| Gemini CLI | `GEMINI.md` | Imports nativos dos dois arquivos indicados | Nomes configurados, imports e contexto combinado |
| Cursor | `.cursor/rules/*.mdc` | Regras com frontmatter e leitura dos documentos por ferramentas | Superfície do produto, ativação das regras e globs |
| Windsurf | `.windsurfrules` | Despachante de compatibilidade legada | Suporte da versão instalada e possíveis regras importadas em duplicidade |

## Codex

A documentação descreve descoberta do projeto até o diretório de trabalho, com preferência por `AGENTS.override.md` e no máximo um arquivo por diretório. O limite padrão combinado é 32 KiB, configurável; meça a cadeia efetiva e deixe margem. Confira também orientação global e nomes alternativos configurados. [1]

Não atribua ao Codex a expansão automática de `@imports` documentada para outros clientes. A leitura de `PROJECT_CONTEXT.md` é uma instrução explícita do adaptador. Teste os diretórios usados nas tarefas; existir um arquivo em uma subpasta não comprova seu carregamento na sessão atual.

## Claude Code

Imports `@caminho` são nativos, relativos ao arquivo importador, com até quatro saltos. Imports dentro de código são ignorados. A recomendação é manter cada `CLAUDE.md` abaixo de 200 linhas; imports grandes continuam consumindo contexto. [2]

Desde a versão documentada v2.1.277, Claude pode ler `AGENTS.md` diretamente. Entretanto, a presença de `CLAUDE.md` ou `CLAUDE.local.md` no caminho do projeto normalmente faz o cliente preferir esses arquivos. Por isso, este pacote importa `AGENTS.md` explicitamente. Claude não aplica a semântica Codex de `AGENTS.override.md`. [2]

Confirme versão e arquivos carregados com os recursos disponíveis, como `/memory` e `/context all`. Não acrescente symlinks ou configuração global para contornar diferenças. A orientação é contexto para o agente; controles de execução permanecem nas ferramentas. [2]

## Gemini CLI

O nome padrão é `GEMINI.md`; `context.fileName` pode configurá-lo ou definir uma lista. A documentação específica descreve contexto global, de workspace/ancestrais e descoberta sob demanda. Confira `/memory show`; use `/memory reload` quando disponível na versão instalada. [3]

Imports relativos são suportados. O processador documenta detecção de ciclos e profundidade padrão de cinco níveis; referências dentro de código não são imports. Um arquivo ausente pode gerar comentário de erro sem encerrar a sessão. Confira o conteúdo carregado, não apenas a ausência de erro fatal. [4]

Se a configuração existente carregar `AGENTS.md` e `GEMINI.md`, verifique repetição de conteúdo antes de propor ajustes. Não há, nas referências consultadas, fundamento para aplicar a Gemini o teto padrão de 32 KiB do Codex.

## Cursor

O formato consultado utiliza `.mdc` em `.cursor/rules/`, com campos de frontmatter `description`, `globs` e `alwaysApply`. Uma regra sempre ativa deve ser pequena; as especializadas precisam de escopo pertinente. Referências `@arquivo` não incorporam automaticamente o conteúdo: o agente deve lê-lo com suas ferramentas. [5]

Em 15/12/2026, a URL original de documentação do Cursor redirecionou para `docs.grok.com`. A página distingue superfícies que leem formatos diferentes. Esse resultado da pesquisa não comprova o produto, a versão ou o comportamento do cliente instalado. Preserve os arquivos pedidos e valide a superfície realmente utilizada.

## Windsurf

`.windsurfrules` é mantido no pacote como entrada legada solicitada. A estrutura `.windsurf/rules/*.md` pode ser uma alternativa, após conferir o cliente e planejar a migração. Não instale cópias integrais da mesma política nos dois mecanismos.

Em 15/12/2026, a URL original do Windsurf redirecionou para `docs.devin.ai`. O destino documenta importação de arquivos legados e coexistência de diretórios de regras. Isso sinaliza possível duplicação, mas não atesta o cliente instalado. Confira regras ativas, imports cruzados e prioridades antes de declarar compatibilidade. [6]

## Ensaio de descoberta e aceite

1. Registre cliente, versão, superfície, diretório de início e revisão do pacote.
2. Confira quais entradas foram carregadas e peça ao agente que identifique a fonte canônica e os documentos de uma tarefa concreta.
3. Verifique a leitura efetiva da fonte canônica e das referências necessárias, com caminhos corretos, sem conteúdo duplicado ou truncamento material.
4. Repita a conferência em um componente com regras específicas. Observe o mecanismo de descoberta, sem alterar arquivos de negócio.
5. Registre resultado e limite: estrutural, carregamento confirmado ou comportamento confirmado. Se o cliente estiver indisponível, mantenha o teste correspondente pendente.

Na conferência de conteúdo, preserve as diretrizes atuais: tickets Concluídos e Cancelados são apenas para consulta; a Epic `SIS0013-390` recebe somente temas críticos que exigem acompanhamento longo. Codex Cloud dispõe de terminal da VPS via Tailscale dentro dos acessos autorizados; a divisão de trabalho não deve fazê-lo depender do Work para toda tarefa de infraestrutura. Nenhuma dessas orientações amplia permissões.

## Fontes oficiais consultadas

| Ref. | Documento |
| --- | --- |
| [1] | [OpenAI: Custom instructions with AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md) |
| [2] | [Claude Code: How Claude remembers your project](https://code.claude.com/docs/en/memory) |
| [3] | [Gemini CLI: Provide context with GEMINI.md files](https://geminicli.com/docs/cli/gemini-md/) |
| [4] | [Gemini CLI: Memory Import Processor](https://geminicli.com/docs/reference/memport/) |
| [5] | [Cursor: URL original de regras](https://cursor.com/docs/context/rules), redirecionada para [Rules](https://docs.grok.com/build/agents-window/rules) na consulta |
| [6] | [Windsurf: URL original de memórias e regras](https://docs.windsurf.com/windsurf/cascade/memories), redirecionada para [Devin Local Customizations](https://docs.devin.ai/desktop/devin-local/customizations) na consulta |

As fontes descrevem os mecanismos disponíveis na data da pesquisa. A versão, as políticas gerenciadas e as configurações locais precisam ser reconferidas na instalação real.
