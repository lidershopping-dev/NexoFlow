# NexoFlow, instruções de trabalho

**Hub e Métricas · revisão mínima 208j.** Em NexoFlow e Grupo Líder Hub, preserve a 208j, incluindo a 208h, em HML e PRD. Antes de editar ou publicar, compare a base com a versão em uso em cada ambiente e incorpore as mudanças posteriores já validadas. Siga o [contrato da 208j](docs/ai/CONTRATOS_OPERACIONAIS.md#revisão-208j) e registre o resultado de cada uma das quatro combinações.

Para mudanças no Hub e no Métricas, valide as abas de Delivery em uma linha nas duas marcas, confira o contrato da revisão 169 e a documentação vigente. Inclua Delivery Home Center nas conferências autorizadas, valide o estado das leituras por ambiente e preserve a intervenção manual do custodiante. A fonte da configuração técnica é o inventário privado de Operações.

No Delivery, centralize as abas quando couberem e preserve o acesso às extremidades na rolagem. Em Eventos Weni e Consumo de APIs, confira o espaçamento dos avisos e da paginação. Exiba o grupo “Aguardando conexão” somente se houver opções pendentes no seletor.

Em tarefas de infraestrutura, leia também o [roteiro de recuperação](docs/ai/RECUPERACAO_DA_OPERACAO.md). Confira a revisão privada vigente, a função efetiva dos serviços e a separação de HML e PRD antes de alterar a partida.

Identifique repositório, revisão, componente, ambiente, segmento e escopo autorizado. Leia o [contexto comum](docs/ai/PROJECT_CONTEXT.md), a [Base Mestre](docs/planejamento/DIRETRIZES_E_CONHECIMENTO_NEXOFLOW.md) e as seções pertinentes dos [contratos operacionais](docs/ai/CONTRATOS_OPERACIONAIS.md) antes de propor ou executar uma mudança. Confira instruções ancestrais e locais aplicáveis. Reutilize leituras confirmadas da mesma revisão.

- Preserve PostgreSQL privado, última READY válida, escritor único, checkpoints, recibos, consentimentos e isolamento entre ambientes e segmentos. Métricas é o painel oficial. A matriz de leitura indica os contratos completos de pedidos, identidade, publicação, Recompra e Windows.
- Compare fonte, imagem, arquivos montados, configuração e schema antes de substituir uma instalação. Preserve os limites do piloto Linux e a autonomia do Windows.
- Codex Cloud pode consultar o terminal autorizado via Tailscale. Codex e Work coordenam mudanças por componente e seguem os controles do alvo.
- No NexoFlow público, atualize diretamente a `main` conforme a política vigente. Confira os workflows antes do push. Use `[skip release]` em mudanças documentais e exclusivas do Hub. Desenvolvimento, aprovação, implantação e reversão seguem os respectivos contratos.
- Jira SIS0013-390 recebe apenas temas críticos com acompanhamento prolongado. Confira o status atual antes de qualquer escrita. Tickets **Concluídos** e **Cancelados** ficam somente para consulta.
- Confira o diff e valide os riscos, comandos, dependências e resultados na revisão pertinente. Registre ambiente, versão, evidência e limite da conclusão. Informe quando a instalação Windows depender de nova distribuição.
- Preserve credenciais, diagnósticos privados e dados pessoais fora do Git público. Use português brasileiro e preserve identificadores técnicos.

A [matriz de preservação](docs/ai/MATRIZ_PRESERVACAO_AGENTS.md) liga as orientações migradas à revisão anterior. Consulte o [histórico](docs/ai/HISTORICO_DAS_INSTRUCOES.md) para o contexto de releases e cortes anteriores.

## Hub e Elo | Revisão 186

Confira o acesso pelo painel, pela conversa e pela API. Teste troca de sessão e ambiente sem ampliar permissões. Nunca agregue as duas marcas.
