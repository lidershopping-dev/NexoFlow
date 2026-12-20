# PostgreSQL no DBeaver Community

Este guia descreve o acesso individual de leitura pelo Windows. A permissão para entrar no Hub ou no Métricas não concede acesso ao banco de dados. A operação deve aprovar a finalidade, o ambiente e as consultas de cada pessoa.

## Antes da conexão

1. Obtenha no canal privado autorizado a referência do ambiente, o destino SSH, a impressão digital do servidor e os parâmetros da conexão local. Confira a origem dessas informações antes de prosseguir.
2. Use a identidade SSH individual já autorizada. Mantenha a chave privada e as senhas no cofre aprovado. Nunca use a identidade de outra pessoa nem a credencial de uma aplicação.
3. Instale o DBeaver Community e o driver PostgreSQL pelas distribuições oficiais, conforme a política do computador.

## Conectar e verificar

1. Compare a chave apresentada pelo servidor com a impressão digital recebida por canal confiável. Em caso de divergência, interrompa a conexão e consulte a equipe responsável.
2. Use o procedimento privado de encaminhamento SSH. Mantenha a escuta restrita à máquina local e a validação da chave do servidor habilitada. Não abra a porta do banco à internet.
3. Crie uma conexão separada para cada destino no DBeaver. Use os parâmetros correspondentes ao mesmo ambiente. Se o túnel já estiver ativo, dispense o segundo túnel integrado.
4. Ative o modo somente leitura no cliente. Confirme com a equipe que o banco também restringe a identidade às visões autorizadas. O controle do cliente é complementar.
5. Confira o destino e a identidade na sessão local. Verifique o modo de leitura com `SHOW transaction_read_only` e consulte uma visão agregada autorizada. Não copie resultados identificáveis para chamados ou capturas.
6. Feche a sessão e o túnel após o uso. Se houver falha, informe o horário, o ambiente e a categoria do erro sem incluir detalhes privados.

## Administração e auditoria

Mantenha permissões individuais e separadas por ambiente. Revise periodicamente a necessidade de cada concessão. O registro de conexões não equivale a uma auditoria de todas as consultas.

Para suspender um acesso, a administração deve confirmar a identidade, encerrar apenas as sessões correspondentes e aplicar o procedimento privado de revogação. Preserve os acessos das aplicações. Os parâmetros de implantação, diagnósticos de rede, nomes de contas e evidências técnicas ficam na área restrita da operação.

[Referência de privilégios do PostgreSQL](https://www.postgresql.org/docs/current/sql-grant.html)
