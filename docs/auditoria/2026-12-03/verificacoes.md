# Verificações reproduzíveis e limites dos ensaios

As verificações deste corte ocorreram em 03/12/2026. Registre os novos resultados no mesmo fuso (Belém). Não copie respostas integrais de APIs nem diagnósticos com parâmetros privados para o GitHub.

## GitHub e distribuição

- Confirme a branch padrão e compare `main`, a tag `v1.5.64` e o commit informado pelo serviço. [PRs identificados](pull-requests.tsv)
- Ao baixar os pacotes oficiais, execute `sha256sum -c SHA256SUMS-1.5.64.txt`. Os dois ZIPs passaram na validação do manifesto e dos CRCs. O pacote de atualização tem 626 entradas e sete executáveis. O Setup tem 632 entradas e oito executáveis.
- A execução local dos contratos e o resultado da CI identificam suas próprias versões. O teste em Linux cobre a lógica e os mocks do launcher. O aceite Windows exige repetir no executável instalado. Para atualizar o Windows, preserve dados na instalação e compare o contrato do publicador antes de retomar o agendamento.

## Testes executados localmente

| Ensaio | Resultado |
| --- | --- |
| Suíte Python em `main` com dependências de build | 1.993 aprovações, 80 testes condicionais pulados, zero falhas. |
| Python Meta, Recompra e histórico em `main` | 120 testes aprovados. |
| Conectores Apps Script e Data Studio em `main` | 138 testes Node aprovados. |
| Contratos da Central e recuperação Meta em `main` | 44 testes com pytest aprovados. |
| Build TypeScript e testes da Central em `main` | Build concluído, cinco testes Node aprovados. |
| Hub, histórico paginado, pedidos e eventos em PostgreSQL 16.2 temporário | 77 testes aprovados via socket local, com usuário de teste sem privilégios de superusuário. |
| Central no Chromium com fixtures de `main` | 19 cenários aprovados. |
| Compose completo `run_docker_hml.py --build --pytest` | Bloqueado por falta de espaço no armazenamento local do Docker antes de ler o Dockerfile. A suíte com PostgreSQL temporário foi executada separadamente. O teste da imagem e dos processos no Compose continua pendente neste corte. |
| Ajuda e retorno do Terminal | Oito testes locais do módulo aprovados na candidata `4925247`. [PR #47](https://github.com/felipetelesbarbosa/NexoFlow/pull/47) |

Para reproduzir a parte local, use a árvore auditada com as dependências fixadas:

```sh
python -m unittest tests.test_meta_ads_client tests.test_meta_ads_client_security tests.test_meta_ads_client_transport tests.test_meta_ads_evidence tests.test_meta_ads_model tests.test_recompra tests.test_order_history -q
node --test tests/test_continuation_connector.cjs tests/test_looker_abc_connector.cjs tests/test_history_connector.cjs tests/test_legacy_items_connector.cjs tests/test_connector_transport.cjs tests/test_postgres_connector.cjs tests/test_datastudio_connector.cjs
PYTHONPATH=hub:app python -m pytest -q hub/tests/test_central.py hub/tests/test_meta_recovery.py
```

## CI das candidatas relacionadas

No PR #46, os testes Meta offline em Linux e Windows, o Chromium e o CodeQL passaram. Houve falhas em homologação do Hub, qualidade, verificação de segredos e teste do publicador. A execução do PR #47 anterior à formatação reproduziu a falha de análise em `app/recompra.py`, fora do diff da CLI. O scanner local reproduziu as seis ocorrências ao incluir todas as refs remotas. A varredura isolada do histórico da `main` de referência e do diff documental passou. A triagem dos alertas das outras refs segue pendente. A revisão do scanner deve preservar as verificações e evitar a exposição dos valores. [CI #46](https://github.com/felipetelesbarbosa/NexoFlow/pull/46/checks) · [CI #47](https://github.com/felipetelesbarbosa/NexoFlow/pull/47/checks)

## Conferências operacionais que exigem acesso

| Fonte | Evidência pendente |
| --- | --- |
| VPS e ponte privada | Digest por serviço para R6.9.4, configuração montada, revisão READY atual, backup Restic posterior a 01/12 e restauração dos serviços vinculados. |
| n8n | Export sincronizado da versão publicada, pasta e credenciais por referência, agendador e primeiras e últimas execuções após o corte dos recibos. |
| Central autenticada por papel | Matriz leitura/operação/publicação em homologação e produção por papel e segmento. Confrontar telas e esquema vivo. |
| PC Windows | Versão e caminho do binário nas tarefas, estado de 00h10, recibo, trava cruzada e resultado do teste do launcher da candidata. |
| Weni | Campanha/fluxo publicado, mapeamento de campos e ligações entre comprovação de grupo, evento D+25 e cada envio. |
| Looker e Sheets autorizados | Fonte efetiva de cada página e configuração privada de cada perfil. Verificar fontes legadas e continuadas antes de substituição. |

O pacote de 03/12 permite validar o estado daquela consulta. As agendas e execuções seguintes formam evidências independentes.
