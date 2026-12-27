# Recuperação da operação na nuvem

Use este roteiro nas duas marcas. A infraestrutura compartilhada conta uma única vez. Consulte o inventário e os procedimentos internos de Operações para identificar responsáveis, versões e destinos.

## Antes da janela

1. Identifique PRD, HML e rotinas compartilhadas pelo destino efetivo e pelas permissões. Um nome antigo não comprova o ambiente. Registre a última leitura válida, o responsável pela escrita e as tarefas em execução.
2. Verifique o acesso de contingência, a cópia consistente, a restauração em isolamento e a reversão da revisão. Confirme quais pilotos precisam permanecer parados.
3. Confira a resolução de nomes e a disponibilidade de cada dependência. Teste a recriação em laboratório. Não use a disponibilidade do processo como prova da disponibilidade do banco.

## Depois da partida

- Confira o acesso privado, os serviços persistentes e a disponibilidade dos bancos antes de liberar consumidores. Preserve os checkpoints. Evite executar novamente uma rotina se o recibo já comprova a conclusão.
- Registre cada incidente pela dependência afetada. Acrescente tentativas na mesma ocorrência e encerre apenas depois de uma nova sonda bem-sucedida. Uma leitura antiga continua identificada pelo horário de origem.
- Valide os quatro acessos autenticados, incluindo ambiente, segmento, permissões e horários. Compare os recibos de dois ciclos naturais. Falta de amostra não equivale a zero.
- Para conferir a separação entre ambientes, compare o destino configurado com o endereço resolvido e com a identidade efetivamente atendida. Use apenas sondas de leitura. Nunca reutilize uma integração de HML como contingência de PRD.

## Reversão

Reverta apenas o componente alterado depois de confirmar que a versão continua a mesma. Verifique configurações, política de retorno e leitura após a reversão. Preserve dados e evidências. Mantenha detalhes de infraestrutura e diagnósticos em Operações.
