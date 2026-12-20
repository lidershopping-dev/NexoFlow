# Auditoria de infraestrutura NexoFlow — 03/12/2026

Escopo somente leitura: NexoFlow `main` f8493ec40e91d1fd61fc06b62deb76e8278521d0; NexoFlow-Operacoes `main` 1fa0bcdb5aa5ed06874cecfc48edf83c01b7745f; configurações Cloudflare; inventário/backups Hostinger; metadados R2; estado operacional já publicado e logs de execuções GitHub existentes. **Não houve SSH, despacho de workflow, acesso de banco, POST de webhook, restart, deploy, restore, retenção ou exclusão.**

## Resultado mais importante

- O Tunnel está saudável e a VPS está em execução. Isso não comprova o estado individual da aplicação.
- O monitor operacional publicado atualmente acusa **BACKUP_ATRASADO, BACKUP_FALHOU e DISCO_ALTO**. A amostra é de **03/12/2026 às 14h32min23s de Belém**. O timer de backup está ativo, porém `backup_failed=true` e a idade é aproximadamente 59 horas.
- A listagem completa de metadados do R2 encontrou **1.165 objetos / 19.176.293.155 bytes / 33 objetos de snapshot Restic**, em duas páginas, sem truncamento. O snapshot mais recente é de **01/12/2026 às 03h35min38s de Belém**. Atualizações de objetos do monitor em 03/12 não são backups novos. Não foram lidos os conteúdos criptografados nem objetos comerciais.
- O alerta de disco é por ultrapassar o limiar operacional de **60 GiB**: uso de 72.887.463.936 bytes com 35,2% do disco físico. Não é uma constatação de disco cheio. CPU 5,8% e RAM 44,1% são apenas amostras.
- O backup Hostinger mais recente é de **03/12/2026 às 07h44min45s de Belém**. Esse ponto não substitui confirmação de dump PostgreSQL consistente ou restore testado.

## Rede, ingresso e segurança

Consultadas APIs de DNS, Tunnel, configurações TLS e Access. Zona ativa, HTTPS obrigatório, mínimo TLS 1.2 e Tunnel saudável com quatro conexões. O ingresso desconhecido cai em 404. A aplicação Access do caminho comercial de webhook usa service token; nenhum webhook foi exercitado.

As entradas Central principal e de homologação compartilham uma origem de ingresso. Isso pede confirmação do backend e do ambiente efetivo, com autorização HML/produção; um nome interno não prova mistura nem isolamento. Aplicações Access têm políticas por identidade e método de login, incluindo OTP. Não se presume MFA por nome de política. Nomes internos, destinos exatos, identidades e durações de sessão foram omitidos desta versão.

Sondagens DNS/HEAD sem credenciais viram redirecionamentos da raiz para www e de painel para Central; outros nomes retornaram 403 com `server: envoy`. Como a resposta pode vir da rota da sessão, **não concluo saúde da origem, eficácia do Access, ausência de CSP/HSTS ou indisponibilidade comercial a partir desses 403**. Não foi tentado contornar a rota.

A API Hostinger confirma plano KVM 4, 4 CPUs, 16 GiB de RAM e cerca de 200 GiB de disco. Nenhum grupo de firewall do provedor está associado; o firewall do host não foi inspecionado. Isso não equivale a afirmar que não existe firewall. A API Docker Manager retornou que o SO instalado não suporta esse gerenciador; a API de métricas retornou erro 500. Essas falhas do conector/API não comprovam falha de containers.

## Código versus implantação

Os Compose versionados adotam redes internas, segredos por arquivo, usuários não root, `read_only`, redução de capabilities, limites de recursos e rotação de logs. Os volumes do banco e de perfis são declarados persistentes. Esses são controles no código: **faltou compará-los com os volumes, grants, imagens, portas e rede efetivamente implantados**, preservando a restrição de não usar SSH.

A ponte privada restringe mutações a operações manuais em main, componente conhecido, SHA completo, simulação padrão e aprovação específica de produção. A política no repositório não comprova a configuração do helper e dos manifestos no host. Não foi acionada nenhuma operação para conferir.

**Logs antigos da ponte estavam acessíveis** pelo conector GitHub. A execução existente [46544095089](https://github.com/felipetelesbarbosa/NexoFlow-Operacoes/actions/runs/46544095089) contém snapshot de **30/11/2026 21:18:17 Belém**, com Central em execução, worker saudável e FARMA READY v20. Trata-se de evidência histórica, não estado de 03/12. A leitura de logs pelo CLI encontrou bloqueio no destino temporário de download; o conector GitHub permitiu a leitura sem disparar novo workflow.

## CI do PR #46

Head observado `77237b4131b0acfc0556f20275dd6c4fb6fde074`. [PR](https://github.com/felipetelesbarbosa/NexoFlow/pull/46).

- [Hub Linux](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/47042396938): interface Chromium aprovada; homologação falhou no gate de tipos. Os logs apontam imports `integrations.datastudio` não resolvidos e tipos de argumentos/contato em `noturno_adapters.py`.
- [Qualidade, testes e pacote](https://github.com/felipetelesbarbosa/NexoFlow/actions/runs/47042396932): `recompra.py` excede a complexidade analisável pelo Pyright; publicador falha em `test_seven_summary_cards_share_only_the_same_complete_snapshot` (`assert 2 == 1`, 247 testes passaram). O gate de segredos no histórico também falhou; esse resultado sozinho não estabelece vazamento.
- Testes Windows Python 3.11 e 3.14, Meta Ads, CodeQL e Chromium passaram. As etapas de publicação ficaram skipped. Não há base para declarar todos os checks aprovados nem nova publicação.

## Backup, restauração e lacunas

R2 sem domínio público `r2.dev` e sem domínios públicos customizados. A única regra de lifecycle observada aborta uploads multipart incompletos após sete dias; não apaga objetos completos. A política destrutiva Restic continua documentada como simulação; não foi inspecionada sua execução atual no host.

`hub/CENTRAL.md` mantém explicitamente pendente localizar o dump do banco dedicado da Central no snapshot diário e repetir recuperação isolada. `hub/README.md` exige preservar volumes/checkpoints e usar banco isolado, sem egress, para restore. Esta auditoria **não fez restore** e não pode assegurar recuperação da Central ou do ambiente completo.

Prioridades: apurar o erro do backup e o atraso atual usando evidência operacional autorizada; identificar crescimento acima do limite de disco sem prune; comprovar cobertura/restore da Central; reconciliar estado implantado, SHA e ambientes; resolver os gates CI antes de integrar/publicar. Nenhuma dessas recomendações autoriza alteração automática.

## Entrega e fontes

**26 itens** na [matriz de infraestrutura](infra.tsv), com código, executor, estado, evidência e lacuna separados. Leituras atuais realizadas em 03/12/2026 entre 14h20 e 14h35 de Belém. Fontes: Cloudflare APIs DNS/Tunnel/Access/TLS/R2 (metadados e monitor operacional publicado); Hostinger VPS/backups; GitHub Actions de execuções existentes; arquivos dos SHAs acima. Somente totais e estados operacionais; nenhum token, credencial, dado de cliente, endereço IP ou destino interno foi incluído.
