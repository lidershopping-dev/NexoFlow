# Contratos de negócio e exceções do NexoFlow

Este mapa orienta a revisão. Não substitui os contratos executáveis completos nem autoriza unificar políticas diferentes. Referência documental inicial: NexoFlow `569c51ff4a7403770b8d3a003c16b5a07157b162`. Reconfira a revisão e o código instalado quando começar.

## Matriz mínima a preservar

| ID | Assunto | Contrato ou exceção | Verificação antes de mudar |
| --- | --- | --- | --- |
| NEG-01 | Identidade | Cliente oficial, contato Weni e conversa têm identidades distintas. Coincidência de nome/telefone não autoriza fusão. | Fonte, vínculo único e cenário ambíguo. |
| NEG-02 | CPF | Ausente, zerado ou malformado não autoriza consulta usando esse CPF inválido. Preservar os tratamentos autorizados por outros atributos conforme a rotina. Repor zeros somente quando os verificadores forem válidos, preservando dígitos existentes. | Validadores específicos da rotina. |
| NEG-03 | CPF inválido no histórico | Nome completo normalizado + telefone ou e-mail concordante, sem ambiguidade. | `app/order_history.py` e contrato histórico. |
| NEG-04 | CPF inválido em validadores legados | Há regra distinta de primeiro nome OU telefone local. Não aplicar automaticamente a regra do histórico. | AGENTS anterior, Base Mestre e avaliador realmente utilizado. |
| NEG-05 | Estado financeiro | Status 3 ou pagamento 0 excluem venda; outros estados documentados seguem a política vigente de venda e rechecagem. Venda validada não prova liquidação/entrega. | Fonte oficial, política do módulo e cobertura temporal. |
| NEG-06 | Resposta vazia | Itens vazios só permitem o tratamento documentado após validar identidade, proprietário, data e fonte. Omissão, payload inválido e timeout permanecem falhas/pendências. | Casos distintos no contrato. |
| NEG-07 | Frete no histórico | Frete oficial do cabeçalho conta uma vez; linha técnica de frete não é produto. Divergência isolada pode ser aviso. | Não propagar essa tolerância a outro validador sem decisão. |
| NEG-08 | Total incompatível | Validadores diferem entre bloqueio e alerta conforme contexto. Não resolver a diferença alterando resultado financeiro silenciosamente. | Identificar contrato e reproduzir caso. |
| NEG-09 | Produto FARMA/PET | Escopo de produtos para venda, relatório e elegibilidade de Recompra pode diferir. | Casos humano, veterinário e misto, receita, frete e elegibilidade. |
| NEG-10 | Recompra | FARMA D+25; PET D+30. Janela de preparação é diferente do dia de envio. Não admitir retroativamente por conveniência. | Data civil Belém, origem oficial e política vigente. |
| NEG-11 | Consentimento | Recusa/Opt-Out prevalece; campo vazio não comprova consentimento. Evidência insuficiente não vira aceite. | Estado físico atual na Weni e leitura antes do efeito. |
| NEG-12 | Admissões e incerteza | Intenção e recibo duráveis; POST incerto exige reconciliação. Simulação não avança checkpoint comercial. | Repetição, timeout após efeito e alteração após revisão. |
| NEG-13 | Base geral | `ultimoPedido: null` válido difere de campo omitido; não recuperar pedido antigo da Weni para inventar compra ou cancelamento. | Identidade e segmento continuam obrigatórios. |
| NEG-14 | Exceções de Recompra | Há regra autorizada de base geral por fase, pendências e remoção preventiva após 168h em condições específicas. | Preservar o texto completo e os guardas do AGENTS anterior; não resumir em “remover pendentes”. |
| NEG-15 | Cadastro e duplicação | Campos vazios, endereço, aliases e variantes de celular têm permissões específicas. Normalização para impedir duplicação não autoriza fusão/destruição. | Leitura atual, unicidade, escopo e revisão da ação. |
| NEG-16 | Estado por segmento | Perfis, fontes, logs, caches, manifestos e revisões não se intercambiam. PET não exige/grava maioridade. | FARMA e PET separados; cache não compartilha identidade. |
| NEG-17 | Histórico e cobertura | Paginação concluída e cobertura comercial integral são afirmações diferentes. Preservar fatos diante de fonte inconclusiva. | IDs, janela, origem, política e recibos. |
| NEG-18 | Métricas | Receita, LTV, frequência e aquisição têm grãos e janelas distintos. Razões agregadas usam totais elegíveis. | Mesmo corte, cobertura e revisão antes de comparar abas. |
| NEG-19 | Anúncios | Veiculação, destino, vínculo CTWA e venda atribuída são fatos diferentes. Nome do anúncio e HTTP200 não comprovam atribuição. | Evento oficial, janela, URN e política autorizada. |
| NEG-20 | Escritor único | Hub, Windows e reprocessamento precisam coordenar efeitos por destino/escopo. Trava local não substitui coordenação entre máquinas. | Leases, fencing, intenção, recibo e retomada. |

## Como decidir se há duplicação indevida

Compare intenção, entradas, identidade, janela, saída, erro, efeito externo e exceções. Código parecido com políticas diferentes pode compartilhar mecanismo e manter decisões separadas. Código igual com mesma política deve ter candidato de extração, com referências e regressão dos consumidores.

Classifique como diferença intencional quando houver escopo e decisão válidos. Classifique como conflito quando duas regras incompatíveis pretendem reger o mesmo contexto. Se a autoridade ou a fonte instalada estiver incerta, registre lacuna de evidência.

## Migração de contratos do AGENTS anterior

A tabela é um mapa, não uma reprodução integral dos contratos. Consulte os [contratos operacionais preservados](CONTRATOS_OPERACIONAIS.md) para instalação Windows, locks Win32, atualização Preserve, credencial Weni Flows, publicação, versionamento e proxies. A [matriz de preservação](MATRIZ_PRESERVACAO_AGENTS.md) liga cada trecho à origem e ao destino.

Fonte inicial: [AGENTS preservado no Git](https://github.com/felipetelesbarbosa/NexoFlow/blob/569c51ff4a7403770b8d3a003c16b5a07157b162/AGENTS.md) e [Base Mestre da mesma revisão](https://github.com/felipetelesbarbosa/NexoFlow/blob/569c51ff4a7403770b8d3a003c16b5a07157b162/docs/planejamento/DIRETRIZES_E_CONHECIMENTO_NEXOFLOW.md).
