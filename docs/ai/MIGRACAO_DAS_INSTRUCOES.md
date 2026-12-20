# Integração e migração das instruções

## Objetivo

Consolidar orientação vigente e preservar regras específicas, reduzindo contexto redundante. O pacote não deve ser copiado sobre o repositório sem comparação. Os arquivos propostos não atestam implantação nem revogam controles existentes.

## Sequência

1. Identificar repositório, revisão, instruções globais/locais, overrides e alterações em andamento.
2. Guardar a referência imutável da versão atual no Git. Se houver mudanças não versionadas, preservá-las em local privado e obter seu diff.
3. Classificar cada seção/parágrafo do AGENTS e demais fontes: vigente, contrato especializado, estado datado, proposta, histórico, duplicação exata ou conflito.
4. Preencher a matriz abaixo para todas as instruções, não apenas para exemplos.
5. Transferir contratos completos necessários para documentos especializados, mantendo autoridade, escopo e evidência. Atualizar a Base Mestre e os caminhos de leitura.
6. Resolver conflitos de política com a autoridade aplicável. Registrar especificamente o fluxo de `main`/PRs e os gatilhos de release. Não enfraquecer CI, ambiente ou aprovação para facilitar a migração.
7. Integrar a entrada enxuta e os adaptadores. Validar links, imports, tamanhos e mecanismos reais de cada cliente.
8. Revisar o diff por outra leitura técnica. Testar descoberta na raiz e em componentes. Registrar o que ficou pendente em um cliente indisponível.
9. Aplicar pelo fluxo Git autorizado; mudanças documentais não devem implantar software ou publicar release indevida.

## Matriz obrigatória

A [matriz preenchida](MATRIZ_PRESERVACAO_AGENTS.md) cobre todas as 147 linhas com conteúdo da revisão de origem. Use o modelo abaixo em migrações futuras.

| ID da regra | Fonte/revisão | Escopo e vigência | Classificação | Destino canônico | Motivo da alteração | Evidência de preservação | Estado |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A preencher a partir do inventário real | Caminho e commit | Componente/ambiente/segmento | Uma das classes acima | Caminho e seção | Decisão identificada | Leitura/teste conforme risco | Pendente/validado |

## Mapa inicial para a revisão conhecida

| Origem | Tratamento proposto |
| --- | --- |
| Regra Jira de tickets fechados | Preservar na orientação comum e nas instruções essenciais. |
| Critério novo de uso do Jira | Epic SIS0013-390 somente para problemas críticos que exigem acompanhamento prolongado. |
| Diretriz Métricas/PostgreSQL | Conciliar a decisão vigente de 15/12 no Epic com Base Mestre e índices. |
| Histórico de releases | Manter no changelog/arquivo histórico, com links e revisões preservados. |
| Regra de `main` única | Registrar conflito com proposta de PRs e transição explícita; não declarar revogada sem fundamento. |
| Limites de piloto HML | Manter vinculados ao código do piloto; não expandir sua aplicação a toda operação nem remover guardas. |
| Regras financeiras, identidade e Recompra | Documentos especializados completos; mapa em CONTRATOS_E_EXCECOES.md. |
| Instalação Windows e atualização Preserve | Procedimentos Windows, contratos de compatibilidade e regressões pertinentes. |
| Acesso VPS | Documentar Codex Cloud via Tailscale autorizado e capacidades efetivas do Work. |
| Aprovação/deploy privado | Preservar na ponte e no contrato de operações; a documentação não substitui o controle. |

## Vários repositórios

A fonte de orientação comum fica no NexoFlow. O NexoFlow-Operacoes deve manter seu inventário, procedimentos e restrições privados e referenciar a revisão correspondente da política comum. Se for necessária uma cópia local para operação offline, trate-a como derivada: origem, commit, hash e atualização controlada em conjunto. Não mantenha duas políticas editadas independentemente.

Os adaptadores de cada ferramenta podem ser reutilizados quando os caminhos estiverem presentes. No privado, não apontar para um arquivo inexistente como se estivesse carregado. Disponibilize a fonte comum pelo mecanismo autorizado e verifique sua leitura antes de agir.

## O que não será considerado uma migração concluída

- Arquivos criados sem conferir o contexto realmente carregado.
- Regras antigas apagadas porque não cabem no AGENTS novo.
- Vários arquivos longos repetindo a mesma política.
- Importar toda a documentação por `@` e afirmar redução de contexto.
- Tratar documentos de piloto ou nomes de serviços como prova do ambiente real.
- Resolver divergência de negócio escolhendo automaticamente a regra mais permissiva ou a mais restritiva.
- Criar tickets para todos os itens da matriz. O critério de Jira continua seletivo.

## Evidência final

Entregar matriz completa, arquivos alterados, configuração de cliente verificada, revisão e testes pertinentes. Diferenciar validação estrutural, carregamento no cliente, aprovação Git e implantação operacional.
