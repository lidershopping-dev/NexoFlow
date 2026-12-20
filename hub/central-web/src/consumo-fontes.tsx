import "./consumo-fontes.css";

type Summary = {
  api: string;
  total: number;
  sucesso: number;
  erros: number;
  codigos?: Record<string, number>;
};

export type Coverage = {
  chats_http?: number;
  flows_http?: number;
  flows_contatos?: number;
  farmalider_http?: number;
  farmalider_5xx?: number;
  eventos?: number;
  desde?: string;
  falhas_transporte?: number;
};

const integer = new Intl.NumberFormat("pt-BR");
const number = (value: number | undefined) => typeof value === "number" ? integer.format(value) : "Sem medição";

export function SourcesOverview({ summaries, sources = {} }: { summaries: Summary[]; sources?: Coverage }) {
  const individual = [
    { id: "hub", name: "API do Hub" },
    { id: "weni", name: "Webhook Weni" },
  ];
  const external = [
    { name: "API FarmaLíder", total: sources.farmalider_http, five: sources.farmalider_5xx },
    { name: "API Weni Flows", total: sources.flows_http, contacts: sources.flows_contatos },
    { name: "API Weni Chats", total: sources.chats_http },
  ];
  return (
    <section className="api-sources" aria-labelledby="api-sources-title">
      <h3 id="api-sources-title">Chamadas por fonte</h3>
      <div className="api-source-grid">
        {external.map(({ name, total, five, contacts }) => (
          <article className="panel api-source-summary" key={name}>
            <h4>{name}</h4>
            <dl>
              <div><dt>Consultas HTTP medidas</dt><dd>{number(total)}</dd></div>
              {name === "API FarmaLíder" && <div><dt>Respostas HTTP 5xx</dt><dd>{number(five)}</dd></div>}
              {contacts !== undefined && <div><dt>Contatos consultados</dt><dd>{number(contacts)}</dd></div>}
            </dl>
            <p>Os contadores desta fonte são agregados. Códigos individuais e timeouts por fonte exigem telemetria própria.</p>
          </article>
        ))}
        {individual.map(({ id, name }) => {
          const row = summaries.find((item) => item.api === id);
          const codes = Object.entries(row?.codigos ?? {}).filter(([code]) => /^[1-5]\d\d$/.test(code)).sort();
          return (
            <article className="panel api-source-summary" key={id}>
              <h4>{name}</h4>
              <dl>
                <div><dt>Chamadas registradas</dt><dd>{row ? number(row.total) : "Sem registros"}</dd></div>
                {row && <><div><dt>Respostas HTTP 2xx</dt><dd>{number(row.sucesso)}</dd></div>
                  <div><dt>Respostas fora de 2xx</dt><dd>{number(row.erros)}</dd></div></>}
              </dl>
              {!!codes.length && <details>
                <summary>Códigos HTTP</summary>
                <dl>{codes.map(([code, count]) => <div key={code}><dt>HTTP {code}</dt><dd>{number(count)}</dd></div>)}</dl>
              </details>}
              <p>Use o histórico individual abaixo para consultar código, rota e horário de cada chamada.</p>
            </article>
          );
        })}
        {(sources.eventos !== undefined || sources.falhas_transporte !== undefined) && (
          <article className="panel api-source-summary api-source-context">
            <h4>Eventos e falhas sem resposta HTTP</h4>
            <dl>
              {sources.eventos !== undefined && <div><dt>Eventos Weni registrados</dt><dd>{number(sources.eventos)}</dd></div>}
              {sources.falhas_transporte !== undefined && <div><dt>Falhas de transporte medidas</dt><dd>{number(sources.falhas_transporte)}</dd></div>}
            </dl>
            <p>Eventos têm contagem própria. O total de falhas de transporte desta visão não identifica a origem individual.</p>
          </article>
        )}
      </div>
    </section>
  );
}
