import { useState, type MouseEvent, type ReactNode } from "react";
import "./manual.css";

const chapters = [
  ["primeiros-passos", "Primeiros passos"],
  ["operacao", "Operação do Hub"],
  ["integracoes", "Integrações e acesso"],
  ["falhas-api", "Monitoramento de erros e falhas de API"],
  ["delivery", "Filtros e cobertura do Delivery"],
  ["vendas", "Vendas, clientes e produtos"],
  ["marketing", "Anúncios, conversas e avaliações"],
  ["ifood", "Métricas iFood"],
  ["duvidas", "Dúvidas frequentes"],
] as const;

const apiErrors = [
  ["400 / 422", "A API recusou a solicitação ou algum dado. Confira método, rota, parâmetros e formato no Swagger do ambiente. Corrija os dados de entrada antes de uma nova tentativa."],
  ["401 / 403", "401 indica autenticação ausente ou inválida. 403 indica acesso recusado. Confira sessão, credencial, permissão, segmento e ambiente conforme a integração."],
  ["404", "O recurso ou a rota não foi encontrado, ou a API não revelou sua existência. Consulte o contrato da rota para saber se a resposta significa ausência esperada naquele caso. Confirme ambiente, segmento e filtros."],
  ["409", "A solicitação conflita com o estado atual. Em webhooks, confira se o identificador de uma ocorrência foi reutilizado com dados diferentes. Compare o recibo e os horários antes de repetir."],
  ["429", "A API limitou a frequência de chamadas. Confira se há Retry-After e acompanhe a retentativa prevista. Evite chamadas manuais em paralelo."],
  ["500", "O serviço que respondeu encontrou um erro interno. Identifique a API e a etapa que registraram o código. Confira o recorte afetado e se o recibo manteve a janela para releitura."],
  ["502 / 503 / 504", "502 indica que um intermediário recebeu resposta inválida. 503 indica serviço indisponível. 504 indica que um intermediário esperou pela origem e excedeu o prazo. Compare o histórico da integração e a Infraestrutura quando houver sinais em vários serviços."],
  ["Timeout sem HTTP / erro de transporte", "A chamada terminou sem resposta HTTP registrada. Confira a etapa da conexão ou da leitura e o diagnóstico disponível, como DNS, TLS ou conexão recusada. Separe esse total das respostas HTTP 5xx."],
  ["200 / 202 / resposta incompleta", "200 confirma sucesso HTTP da chamada. 202 indica aceite para processamento. Confira o resultado, a paginação, o recibo e a publicação antes de concluir que o recorte inteiro foi validado."],
] as const;

function GuideTable({ label, headers, rows }: {
  label: string;
  headers: readonly [string, string];
  rows: ReadonlyArray<readonly [ReactNode, ReactNode]>;
}) {
  return (
    <table className="manual-table" aria-label={label}>
      <thead><tr><th scope="col">{headers[0]}</th><th scope="col">{headers[1]}</th></tr></thead>
      <tbody>{rows.map(([name, detail], index) => (
        <tr key={index}><th scope="row">{name}</th><td>{detail}</td></tr>
      ))}</tbody>
    </table>
  );
}

export function ManualNexoFlow() {
  const [search, setSearch] = useState("");
  const [selected, setSelected] = useState<string>();
  const normalize = (value: string) => value.normalize("NFD").replace(/\p{Diacritic}/gu, "").toLocaleLowerCase("pt-BR");
  const query = normalize(search.trim());
  const visible = chapters.filter(([id, title]) => normalize(id + " " + title).includes(query));
  function goToChapter(event: MouseEvent<HTMLAnchorElement>, id: string) {
    const chapter = document.getElementById("manual-" + id);
    if (!chapter) return;
    event.preventDefault();
    setSelected(id);
    chapter.focus();
  }
  return (
    <article className="nexo-manual" aria-labelledby="manual-title">
      <header className="manual-cover">
        <div className="manual-cover-copy">
          <img src="/nexoflow.ico" alt="" width="42" height="42" />
          <h2 id="manual-title">Manual do NexoFlow</h2>
          <p>Acompanhe o Hub, investigue falhas de integração e interprete os dados do Delivery e do iFood.</p>
          <p className="manual-edition">Atualizado em 12 de dezembro de 2026</p>
        </div>
        <div className="manual-toolbar" aria-label="Exportação do manual">
          <a href="/manual/manual-nexoflow.pdf?v=3" download="manual-nexoflow.pdf">Baixar PDF</a>
          <button type="button" onClick={() => window.print()}>Imprimir</button>
        </div>
        <div className="manual-quick" aria-label="Atalhos do manual">
          <a href="#manual-falhas-api" onClick={(e) => goToChapter(e, "falhas-api")}>Investigar uma falha <span aria-hidden="true">↗</span></a>
          <a href="#manual-delivery" onClick={(e) => goToChapter(e, "delivery")}>Consultar o Delivery <span aria-hidden="true">↗</span></a>
        </div>
      </header>
      <div className="manual-layout">
        <aside className="manual-rail" aria-label="Capítulos">
          <details open>
            <summary>Capítulos</summary>
            <label className="manual-search">
              <span>Buscar capítulo</span>
              <input type="search" value={search} onChange={(e) => setSearch(e.target.value)} placeholder="Ex. falhas de API" />
            </label>
            <nav className="manual-index" aria-label="Índice do manual">
              {visible.map(([id, title]) => (
                <a key={id} href={"#manual-" + id} aria-current={id === selected ? "location" : undefined}
                  onClick={(event) => goToChapter(event, id)}>{title}</a>
              ))}
              {!visible.length && <p role="status">Nenhum capítulo encontrado.</p>}
            </nav>
          </details>
        </aside>
        <div className="manual-reading">

      <section className="manual-chapter" aria-labelledby="manual-primeiros-passos">
        <h3 id="manual-primeiros-passos" tabIndex={-1}>Primeiros passos</h3>
        <p>Entre na Central com sua conta individual. Na barra superior, confira o <strong>Ambiente</strong> e o <strong>Segmento</strong>. Use Produção para acompanhar a operação real e Homologação para consultar ensaios. Use a marca NexoFlow Hub para voltar à página inicial.</p>
        <p>FarmaLíder, Pets Líder, Home Center e Supermercado fazem parte da estrutura de segmentos. As opções de cada tela dependem da conexão, do ambiente e da sua permissão.</p>
        <ol className="manual-flow" aria-label="Como os dados chegam ao Métricas">
          <li><strong>Coleta</strong>O Hub consulta pedidos, conversas e outras fontes.</li>
          <li><strong>Conferência</strong>As rotinas validam dados e registram pendências.</li>
          <li><strong>Publicação</strong>O publicador registra se houve nova versão ou projeção.</li>
          <li><strong>Consulta</strong>A Central mostra recibos. O Métricas serve o recorte publicado.</li>
        </ol>
      </section>

      <section className="manual-chapter" aria-labelledby="manual-operacao">
        <h3 id="manual-operacao" tabIndex={-1}>Operação do Hub</h3>
        <p>Em <strong>Visão geral</strong>, confira o período, a atividade recente e <strong>Processamento do Hub</strong>. Use <strong>Exigem atenção</strong> para abrir falhas e revisões bloqueantes.</p>
        <p>Em <strong>Execuções → Rotinas</strong>, expanda a categoria ou abra <strong>Ver histórico completo</strong>. Busque a rotina ou o ID. Abra os detalhes para ver horário de Belém, etapa, integração, motivo, código HTTP e recibo, conforme o registro disponível.</p>
        <GuideTable label="Estados de execução" headers={["Estado", "Como interpretar"]} rows={[
          ["Sucesso", "A execução terminou. Consulte o recibo para ver o resultado da etapa processada."],
          ["Sucesso*", "A rotina concluiu a parte disponível e registrou pendências para nova conferência. Veja o motivo e a janela afetada."],
          ["Em andamento ou em fila", "Confira o último horário e a situação do processamento. A fila indica trabalho aguardando execução."],
          ["Exigem atenção", "Abra o registro para identificar falha ou revisão bloqueante, etapa afetada e fonte envolvida."],
        ]} />
        <p><strong>Automações no n8n</strong> conta fluxos habilitados no segmento. O histórico de <strong>Execuções</strong> mostra registros e rotinas do recorte. O Hub e o n8n têm sinais e filas próprios. Quando o processamento aparece sem sinal registrado, a Central ainda carece de evidência recente daquele worker.</p>
        <h4>Pendências e publicações</h4>
        <p>O <strong>Noturno do Delivery</strong> reconfere o dia de referência. <strong>Conferir último pedido</strong> é o Incremental que consulta pedidos recentes e retoma pendências. Em <strong>Execuções → Conciliação no Hub → Publicações no Métricas</strong>, confira execução, leitura comercial e resultado da publicação.</p>
        <GuideTable label="Evidências de publicação" headers={["O que aparece", "Como comprovar"]} rows={[
          ["Pets Líder", <>Compare o UUID das janelas encaminhadas pelo Noturno com os mesmos UUIDs recebidos nos Incrementais. Separe recebidas, resolvidas e reagendadas. A projeção usa uma chave como <code>noturno:9001</code> ou <code>incremental:9002</code>. Confira qual revisão o Delivery serve.</>],
          ["FarmaLíder", <>Cruze ID da execução e UUID de origem com o recibo financeiro. <strong>Sem alteração</strong> conserva a revisão de base. Uma publicação <strong>READY</strong> deve ter versão e revisão identificadas. Confirme no Delivery a revisão servida e o recorte.</>],
          ["Em fila, falha ou falta de comprovante", "Acompanhe o recibo do publicador e o próximo registro. O histórico de execução e o recibo de coleta comprovam suas próprias etapas. A confirmação financeira depende do comprovante do publicador."],
        ]} />
      </section>

      <section className="manual-chapter" aria-labelledby="manual-integracoes">
        <h3 id="manual-integracoes" tabIndex={-1}>Integrações e acesso</h3>
        <GuideTable label="Navegação da Central" headers={["Onde clicar", "O que consultar"]} rows={[
          [<a href="#eventos">Eventos Weni</a>, "Compare tipos de evento e alterne entre Data de recebimento e Data de ocorrência para distinguir quando o Hub recebeu o evento de quando ocorreu."],
          [<a href="#consumo">Consumo de APIs</a>, "Em Consumo, consulte os registros medidos. Em Catálogo de APIs, veja quais integrações têm detalhes individuais, contagens agregadas ou cobertura limitada."],
          [<a href="#infraestrutura">Infraestrutura</a>, "Confira CPU, memória, disco, tráfego, tempo em atividade e as informações disponíveis do provedor e do backup."],
          ["Documentação", "Abra a API do Hub ou a API da Central para consultar rotas e respostas no Swagger ou OpenAPI do ambiente selecionado."],
          [<a href="#conta">Minha Conta</a>, "Consulte o perfil e as opções disponíveis para sua conta."],
          ["Gerenciar Usuários", "O Super Admin pode revisar acessos e segmentos conforme as permissões."],
        ]} />
      </section>

      <section className="manual-chapter manual-api" aria-labelledby="manual-falhas-api">
        <h3 id="manual-falhas-api" tabIndex={-1}>Monitoramento de erros e falhas de API</h3>
        <p>Use o mesmo ambiente, segmento e horário de Belém em todas as consultas. No Consumo, confira a janela indicada no painel. No histórico, selecione um período que inclua a execução.</p>
        <ol className="manual-flow" aria-label="Sequência de investigação">
          <li><strong>Localize</strong>Abra a execução e anote o ID, o horário e a etapa.</li>
          <li><strong>Identifique</strong>Associe a etapa à API ou ao webhook e confira a rota e o código disponíveis.</li>
          <li><strong>Correlacione</strong>Compare Consumo, histórico e recibo no mesmo horário.</li>
          <li><strong>Valide</strong>Confira a releitura e o resultado no publicador e no Delivery.</li>
        </ol>
        <h4>Onde acompanhar cada ocorrência</h4>
        <GuideTable label="Locais para investigar falhas" headers={["Onde", "O que procurar"]} rows={[
          [<a href="#consumo">Consumo de APIs → Consumo</a>, <>Em <strong>Chamadas com registro HTTP individual</strong>, abra <strong>Detalhes</strong> da API do Hub ou do Webhook Weni e marque <strong>Somente erros</strong>. Abra a linha para consultar método, rota, código, duração e diagnóstico disponíveis.</>],
          ["Consumo medido nas fontes e no receptor", "Confira Weni Flows, Weni Chats e API FarmaLíder nas fontes correspondentes. Onde houver apenas contadores agregados, use os detalhes da execução e o recibo para localizar etapa e recorte."],
          [<a href="#execucoes">Execuções → Rotinas</a>, "Abra a rotina e o registro pelo ID. Para ver o efeito em pedidos ou no Métricas, consulte Conciliação no Hub e Publicações no Métricas no mesmo segmento."],
          [<a href="#eventos">Eventos Weni</a>, "Confira se o evento chegou ao Hub e use a base de data adequada. Uma chamada de webhook e um evento recebido têm contagens próprias."],
          [<a href="#infraestrutura">Infraestrutura</a>, "Compare horário, saúde da VPS e sinais do processamento se várias integrações apresentarem falhas simultâneas."],
        ]} />
        <p className="manual-note">Respostas sem HTTP 2xx incluem outros códigos, como 4xx, e devem ser lidas pelo código específico. Zero medido, dados indisponíveis e integração sem telemetria indicam situações diferentes. Consulte o Catálogo de APIs e os recibos para interpretar a cobertura.</p>

        <h4>O que significam os códigos</h4>
        <GuideTable label="Códigos HTTP e falhas de transporte" headers={["Sinal", "Significado e primeira ação"]} rows={apiErrors} />
        <p className="manual-reference"><a href="https://developer.mozilla.org/pt-BR/docs/Web/HTTP/Reference/Status">Referência de códigos HTTP no MDN</a>.</p>

        <h4>Quando aguardar a releitura e quando escalar</h4>
        <ul>
          <li>Se houver <strong>Sucesso*</strong> com releitura agendada, registre o UUID e a janela. No próximo recibo, confira se essa janela foi resolvida ou reagendada e se a publicação avançou.</li>
          <li>Se a mesma falha persistir, a fila acumular, uma credencial deixar de funcionar ou a publicação ficar bloqueada, encaminhe a evidência à equipe responsável pela integração. Para falhas em vários serviços, inclua os sinais de Infraestrutura.</li>
          <li>Inclua ambiente, segmento, horário, rotina, etapa, rota sem parâmetros sensíveis, HTTP ou erro de transporte, ID da execução, UUID do recibo, recorte afetado e próximo horário conhecido. Preserve dados pessoais, tokens e corpos integrais fora do relato.</li>
        </ul>
        <div className="manual-note"><strong>Exemplo fictício.</strong> Produção · Pets Líder · 00h37 (Belém) · Incremental #9002 recebeu a janela de 10/12 e a reagendou após HTTP 500. A projeção foi gravada e a leitura comercial ficou parcial. Procure o mesmo UUID após o horário de releitura e confirme a revisão servida para 10/12.</div>
      </section>

      <section className="manual-chapter" aria-labelledby="manual-delivery">
        <h3 id="manual-delivery" tabIndex={-1}>Filtros e cobertura do Delivery</h3>
        <ol>
          <li>Na Central, abra <strong>Delivery</strong> e confirme ambiente e segmento.</li>
          <li>Escolha a aba e o período. Se usar <strong>Início</strong> e <strong>Fim</strong>, clique em <strong>Aplicar período</strong>.</li>
          <li>Confira as datas em Belém e abra <strong>Dados analisados da VPS</strong> para verificar a cobertura do recorte.</li>
          <li>Use <strong>Imprimir</strong> ou <strong>Exportar PDF</strong> na aba quando precisar guardar o recorte.</li>
        </ol>
        <GuideTable label="Cobertura do Delivery" headers={["Sinal", "Como interpretar"]} rows={[
          ["Leitura pendente", "A origem ainda deixou dados por conferir. A quantidade adicional pode ser desconhecida. O total exibido representa os pedidos já disponíveis."],
          ["Vínculo em conferência", "O pedido pode já estar no faturamento enquanto comprador ou origem ainda estão em conferência."],
          ["Dia corrente ou sem cobertura", "O dia corrente continua recebendo movimentação. Um dia sem cobertura precisa de evidência própria antes de uma comparação."],
        ]} />
        <div className="manual-note"><strong>Exemplo fictício.</strong> Um período com R$ 4.860,00 e 36 pedidos válidos tem ticket médio de R$ 135,00. Confira se os dois recortes têm cobertura comparável antes de avaliar a variação.</div>
      </section>

      <section className="manual-chapter" aria-labelledby="manual-vendas">
        <h3 id="manual-vendas" tabIndex={-1}>Vendas, clientes e produtos</h3>
        <GuideTable label="Abas comerciais do Delivery" headers={["Aba", "O que conferir"]} rows={[
          ["Resumo", "Faturamento, pedidos válidos e ticket médio do período."],
          ["Vendas", "Evolução por dia e composição do faturamento entre produtos e frete."],
          ["Meus clientes", "Volume de compradores e contribuição de cada cliente no histórico disponível."],
          ["Pedidos dos clientes", "Itens, quantidades e total agrupados em uma linha por pedido."],
          ["Produtos mais vendidos", "Saída dos produtos em unidades."],
          ["Curva ABC", "Participação dos produtos na receita, separada por classe."],
          ["Base de clientes", "Dados cadastrais disponíveis para os perfis autorizados."],
        ]} />
        <div className="manual-note"><strong>Exemplo fictício.</strong> O pedido DEMO-102 reúne 2 sabonetes e 1 hidratante em uma única linha, com 3 unidades e total de R$ 72,00.</div>
      </section>

      <section className="manual-chapter" aria-labelledby="manual-marketing">
        <h3 id="manual-marketing" tabIndex={-1}>Anúncios, conversas e avaliações</h3>
        <GuideTable label="Abas de mídia e atendimento do Delivery" headers={["Aba", "O que conferir"]} rows={[
          ["Anúncios", "Compare o status atual com a veiculação no período. Confira investimento, conversas e atribuição quando disponíveis."],
          ["Pedidos dos Anúncios", "Consulte pedidos atribuídos conforme o vínculo confirmado da conversa com o anúncio."],
          ["Atendimentos", "Compare volume de conversas e desfechos registrados no período e nos filtros selecionados."],
          ["Avaliações", "Confira as notas e a quantidade de respostas que sustenta o resultado."],
        ]} />
        <p><strong>Sem anúncio</strong> indica ausência de veiculação no recorte. <strong>Veiculação em conferência</strong> indica que há impressões e o destino ainda precisa ser confirmado. Confira o mesmo filtro depois da próxima leitura.</p>
        <div className="manual-note"><strong>Exemplo fictício.</strong> Um anúncio pausado hoje pode ter rodado na semana passada. Se teve R$ 240,00 de investimento e 48 conversas naquela semana, o custo médio foi de R$ 5,00 por conversa.</div>
      </section>

      <section className="manual-chapter" aria-labelledby="manual-ifood">
        <h3 id="manual-ifood" tabIndex={-1}>Métricas iFood</h3>
        <p>Na Central, abra <strong>iFood</strong>. Selecione a rede e, quando disponível, a loja. Use o mesmo período para comparar relatórios e lojas.</p>
        <GuideTable label="Relatórios iFood" headers={["Aba", "O que conferir"]} rows={[
          ["Visão geral", "Indicadores principais, evolução de vendas e lojas disponíveis."],
          ["Vendas", "Vendas e faturamento por período, rede ou loja."],
          ["Pedidos", "Pedidos disponíveis no relatório selecionado."],
          ["Estoque", "Itens e sinais de estoque baixo nas lojas com dados disponíveis."],
        ]} />
        <p>Se a consulta vier vazia, revise rede, loja e período para confirmar o recorte selecionado.</p>
      </section>

      <section className="manual-chapter" aria-labelledby="manual-duvidas">
        <h3 id="manual-duvidas" tabIndex={-1}>Dúvidas frequentes</h3>
        <details open><summary>Por que o total mudou?</summary><p>As rotinas reconferem vendas, cancelamentos e vínculos. Compare o mesmo período na mesma operação e consulte o recibo da publicação.</p></details>
        <details open><summary>Por que a fila mostra zero com execuções em andamento?</summary><p>A fila mostra o que aguarda processamento. O histórico do período também inclui o que já está em andamento.</p></details>
        <details open><summary>Onde vejo a publicação usada pelo painel?</summary><p>Abra Publicações no Métricas na Conciliação no Hub e compare o recibo com a revisão servida pelo Delivery no mesmo segmento.</p></details>
        <details open><summary>Onde confiro se estou na operação certa?</summary><p>Confira Ambiente e Segmento na Central e no Delivery. No iFood, confira Rede e Loja.</p></details>
        <details open><summary>Como guardo uma cópia deste manual?</summary><p>Use Baixar PDF para obter o arquivo ou Imprimir para abrir as opções de impressão.</p></details>
      </section>
        </div>
      </div>
    </article>
  );
}
