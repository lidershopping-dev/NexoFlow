# NexoFlow Academy · Delivery

No Hub, acesse Documentação e depois Academy. O atalho é /?academy=1#documentacao. No Métricas, use Ajuda e escolha Manual do NexoFlow ou Academy. O manual do Métricas é independente da documentação técnica e o painel não muda o endereço, a sessão nem o relatório de origem.

O componente LearningCenter recebe a chave da seção ativa do Delivery. A árvore do Hub em b0bbd1a oferece apenas vendas no Métricas. Na Web com as onze seções, passe a chave da seção corrente em page e condicione o botão ao acesso ao Delivery no ambiente escolhido. Preserve a navegação, o tema e os controles de acesso da árvore completa. O componente é exibido somente no Delivery. O Manual no Hub continua completo.

As aulas usam capturas de uma cópia isolada da interface, dados fictícios, destaques animados, voz neural Piper pt_BR Faber medium e legendas em português. O vídeo é H.264 com áudio AAC. Os títulos, as transcrições pesquisáveis e os pontos de entrada estão em src/academy-lessons.ts. A conclusão de uma aula é local à sessão do componente. Não há gravação de histórico no servidor.

Ao revisar uma aula, mantenha MP4, imagem de capa, legendas e transcrição alinhados. Confira respostas HTTP 206 para intervalos de vídeo, tipo text/vtt para legendas, busca por palavra sem acentos, fechamento com Escape, acesso convidado sem chamadas a APIs administrativas e largura de 390 pixels. Use npm test e npm run build. Não publique o build de uma árvore incompleta por cima da Web instalada.
