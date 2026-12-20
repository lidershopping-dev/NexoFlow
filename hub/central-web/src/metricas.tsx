import { useEffect, useRef, useState } from "react";
import { ArrowUpRight, Banknote, CalendarDays, Package, Printer, ShoppingBag, Truck } from "lucide-react";
import { dataLocal } from "./resumo";
import "./metricas.css";

type Totais = {
  pedidos: number;
  produtos_centavos: number;
  frete_centavos: number;
  faturamento_centavos: number;
};
type Dia = Totais & { data: string };
type Periodo = { inicio: string; fim: string };
type Vendas = Periodo & {
  segmento: "FARMA";
  fonte: "data_studio_producao";
  revisao: string;
  versao: number;
  totais: Totais;
  dias: Dia[];
  cobertura?: { dias?: CoberturaDia[] };
};
type Indicador = "faturamento_centavos" | "pedidos";

const numeros = new Intl.NumberFormat("pt-BR");
const reais = new Intl.NumberFormat("pt-BR", { style: "currency", currency: "BRL" });
const abreviado = new Intl.NumberFormat("pt-BR", { notation: "compact", maximumFractionDigits: 1 });
const percentual = new Intl.NumberFormat("pt-BR", { style: "percent", maximumFractionDigits: 1 });
const dinheiro = (centavos: number) => reais.format(centavos / 100);
const dataBr = (data: string) => data.split("-").reverse().join("/");
const umDia = 86400000;

function lerVendas(data: Vendas, periodo: Periodo) {
  const valido = (row: Totais) =>
    Number.isSafeInteger(row?.pedidos) && row.pedidos >= 0 &&
    Number.isSafeInteger(row.produtos_centavos) && Number.isSafeInteger(row.frete_centavos) &&
    Number.isSafeInteger(row.faturamento_centavos) &&
    row.produtos_centavos + row.frete_centavos === row.faturamento_centavos;
  if (data?.segmento !== "FARMA" || data.fonte !== "data_studio_producao" ||
      data.inicio !== periodo.inicio || data.fim !== periodo.fim ||
      typeof data.revisao !== "string" || !/^[\da-f-]{36}$/i.test(data.revisao) ||
      !Number.isSafeInteger(data.versao) || data.versao < 1 ||
      !valido(data.totais) || !Array.isArray(data.dias) || data.dias.length > 366 ||
      data.dias.some((dia, i) => !valido(dia) || !/^\d{4}-\d{2}-\d{2}$/.test(dia.data) ||
        dia.data < data.inicio || dia.data > data.fim || (i > 0 && data.dias[i - 1].data >= dia.data))) {
    throw new Error("A fonte devolveu uma resposta incompatível.");
  }
  return data;
}

type CoberturaDia = {
  data: string;
  situacao: string;
  pedidos_pendentes?: number;
  vinculos_pendentes?: number;
  quantidade_desconhecida?: boolean;
};

const feriadosFixos = new Set([
  "01-01", "04-21", "05-01", "08-15", "09-07", "10-12", "11-02", "11-15", "12-08", "12-25",
]);

// Calendário de Belém. A Sexta-feira Santa e Corpus Christi dependem da Páscoa.
function feriadosMoveis(ano: number) {
  const seculo = Math.floor(ano / 100);
  const resto = ano % 100;
  const ciclo = ano % 19;
  const ajuste = Math.floor((seculo - Math.floor((seculo + 8) / 25) + 1) / 3);
  const epacta = (19 * ciclo + seculo - Math.floor(seculo / 4) - ajuste + 15) % 30;
  const dias = (32 + 2 * (seculo % 4) + 2 * Math.floor(resto / 4) - epacta - resto % 4) % 7;
  const correcao = Math.floor((ciclo + 11 * epacta + 22 * dias) / 451);
  const base = epacta + dias - 7 * correcao + 114;
  const pascoa = Date.UTC(ano, Math.floor(base / 31) - 1, base % 31 + 1);
  return [pascoa - 2 * umDia, pascoa + 60 * umDia];
}

function eventoDia(data: string) {
  const date = new Date(data);
  const ano = date.getUTCFullYear();
  if (feriadosFixos.has(data.slice(5)) || (ano >= 2024 && data.endsWith("-11-20")) ||
      feriadosMoveis(ano).includes(date.getTime())) return "Feriado";
  return date.getUTCDay() === 0 ? "Domingo" : "";
}

type Faixa = "fechado" | "domingo" | "semVenda" | "pendente" | "corrente" | "futuro";
const estilos: Record<Faixa, { nome: string; cor: string }> = {
  fechado: { nome: "Feriado · Delivery fechado", cor: "#da791d" },
  domingo: { nome: "Domingo · Delivery fechado", cor: "#64748b" },
  semVenda: { nome: "Sem vendas", cor: "#428495" },
  pendente: { nome: "Sem confirmação", cor: "#a9543b" },
  corrente: { nome: "Dia em andamento", cor: "#5d819e" },
  futuro: { nome: "Data futura", cor: "#8995a4" },
};

function serie(report: Vendas, indicador: Indicador) {
  const dias = new Map(report.dias.map(dia => [dia.data, dia]));
  const leituras = report.cobertura?.dias;
  const cobertura = new Map(Array.isArray(leituras) ? leituras.map(dia => [dia.data, dia] as const) : []);
  const hoje = new Intl.DateTimeFormat("sv-SE", { timeZone: "America/Belem" }).format(new Date());
  const pontos = [];
  for (let instante = Date.parse(report.inicio); instante <= Date.parse(report.fim); instante += umDia) {
    const date = new Date(instante);
    const data = date.toISOString().slice(0, 10);
    const dia = dias.get(data);
    const leitura = cobertura.get(data);
    const evento = eventoDia(data);
    const domingo = date.getUTCDay() === 0;
    const feriado = evento === "Feriado";
    const venda = dia && (dia.pedidos > 0 || (dia.faturamento_centavos != null && dia.faturamento_centavos !== 0));
    const semPendencia = !leitura?.quantidade_desconhecida && !leitura?.pedidos_pendentes;
    const zero = semPendencia && (leitura ? leitura.situacao === "completo" :
      dia?.pedidos === 0 && dia.faturamento_centavos === 0);
    let faixa: Faixa | undefined;
    const pendencia = leitura?.situacao === "sem_cobertura" ? "Sem cobertura" :
      leitura?.pedidos_pendentes ? "Validação financeira pendente" :
      leitura?.vinculos_pendentes ? "Vínculo em conferência" :
      leitura?.quantidade_desconhecida ? "Leitura pendente" :
      leitura?.situacao === "parcial" ? "Conciliação parcial" : "";
    if (!venda) {
      if (data > hoje) faixa = "futuro";
      else if (pendencia && !domingo) faixa = "pendente";
      else if (domingo) faixa = feriado ? "fechado" : "domingo";
      else if (data === hoje) faixa = "corrente";
      else if (zero) faixa = feriado ? "fechado" : "semVenda";
      else faixa = "pendente";
    }
    const valor = dia?.[indicador];
    const total = faixa ? null : valor == null ? null : indicador === "pedidos" ? valor : valor / 100;
    pontos.push({ data, total, faixa, evento, pendencia });
  }
  return pontos;
}

type PontoDia = ReturnType<typeof serie>[number];

function IconeDia({ feriado }: { feriado: boolean }) {
  return <svg aria-hidden="true" width="14" height="14" viewBox="0 0 24 24" fill="currentColor">
    {feriado ? <path d="M4 2h2v1c5-3 9 4 15 0v12c-6 4-10-3-15 0v7H4Z" /> :
      <path d="M21 14A9.8 9.8 0 0 1 10 3a9.3 9.3 0 1 0 11 11Z" />}
  </svg>;
}

function SeloDia({ ponto }: { ponto: PontoDia }) {
  const { faixa, evento, pendencia } = ponto;
  const estado = faixa === "domingo" || faixa === "fechado" ? "Fechado" :
    faixa === "pendente" && pendencia ? pendencia : faixa ? estilos[faixa].nome : "Aberto";
  const estilo = evento === "Feriado" ? "feriado" : evento ? "domingo" :
    estado === "Aberto" ? "aberto" : "neutro";
  return <><span className={"nf-dia-selo " + estilo}>
    {evento && <IconeDia feriado={evento === "Feriado"} />}
    <span>{evento ? evento + " · " : ""}{estado}</span>
  </span>
    {pendencia && pendencia !== estado && <small className="nf-aviso">{pendencia}</small>}
  </>;
}

function CalendarioVendas({ report }: { report: Vendas }) {
  const pontos = serie(report, "faturamento_centavos");
  const meses = Array.from(new Set(pontos.map(p => p.data.slice(0, 7))));
  const [selecionado, selecionar] = useState("");
  const mes = meses.includes(selecionado) ? selecionado : meses[0];
  const pos = meses.indexOf(mes);
  const linhas = useRef<HTMLDivElement>(null);
  useEffect(() => { if (linhas.current) linhas.current.scrollTop = 0; }, [mes, report]);
  if (!mes) return null;
  const primeiro = new Date(mes + "-01T00:00:00Z");
  const titulo = primeiro.toLocaleDateString("pt-BR", { month: "long", year: "numeric", timeZone: "UTC" });
  const dias = new Date(Date.UTC(primeiro.getUTCFullYear(), primeiro.getUTCMonth() + 1, 0)).getUTCDate();
  const porData = new Map(pontos.map(p => [p.data, p]));
  const semana = ["Dom", "Seg", "Ter", "Qua", "Qui", "Sex", "Sáb"];
  return <div className="nf-dias" aria-label="Calendário do Delivery" role="group">
    <section className="panel metricas-section nf-vendas">
      <h2>Vendas por dia</h2>
      <div className="nf-lista-dias" ref={linhas} tabIndex={0} role="region" aria-label={"Vendas de " + titulo}>
        <table>
          <thead><tr><th>Data</th><th>Delivery</th><th>Faturamento</th></tr></thead>
          <tbody>{pontos.map(p => <tr key={p.data} className={p.data.startsWith(mes) ? "" : "nf-outro-mes"}>
            <th scope="row"><time dateTime={p.data} title={dataBr(p.data)}>{dataBr(p.data).slice(0,5)}</time></th>
            <td><SeloDia ponto={p} /></td>
            <td>{p.total != null ? dinheiro(Math.round(p.total * 100)) : p.faixa === "semVenda" ? dinheiro(0) : "—"}</td>
          </tr>)}</tbody>
        </table>
      </div>
    </section>
    <section className="panel metricas-section nf-mes">
      <div className="nf-mes-topo">
        <button type="button" aria-label="Mês anterior" disabled={pos === 0} onClick={() => selecionar(meses[pos-1])}>‹</button>
        <h2 aria-live="polite">{titulo}</h2>
        <button type="button" aria-label="Próximo mês" disabled={pos === meses.length-1} onClick={() => selecionar(meses[pos+1])}>›</button>
      </div>
      <div className="nf-semana">{semana.map(dia => <strong key={dia}>{dia}</strong>)}</div>
      <div className="nf-grade">
        {Array.from({ length: dias }, (_, i) => {
          const chave = mes + "-" + String(i + 1).padStart(2, "0");
          const p = porData.get(chave);
          const evento = eventoDia(chave);
          const descricao = [dataBr(chave), evento, !p ? "Fora do período" :
            p.faixa ? estilos[p.faixa].nome.split(" · ").pop() : "Aberto", p?.pendencia].filter(Boolean).join(" · ");
          return <span key={chave} style={i === 0 ? { gridColumnStart: primeiro.getUTCDay()+1 } : undefined}
            className={(evento === "Feriado" ? "feriado" : evento ? "domingo" : "") + (p ? "" : " nf-fora")}
            aria-label={descricao} title={descricao}>{i+1}</span>;
        })}
      </div>
      <div className="nf-chave"><span className="domingo"><IconeDia feriado={false} /> Domingo</span>
        <span className="feriado"><IconeDia feriado /> Feriado</span></div>
    </section>
  </div>;
}

function CalendarioGrafico({ pontos }: { pontos: ReturnType<typeof serie> }) {
  const marcados = pontos.filter(ponto => ponto.faixa || ponto.evento);
  if (!marcados.length) return null;
  const grupos = new Map<string, { cor: string; datas: string[] }>();
  for (const { data, faixa, evento } of marcados) {
    const { nome, cor } = estilos[faixa || (evento === "Feriado" ? "fechado" : "domingo")];
    const titulo = !faixa ? evento + " · Com vendas" :
      evento && faixa !== "fechado" && faixa !== "domingo" ? evento + " · " + nome : nome;
    if (!grupos.has(titulo)) grupos.set(titulo, { cor, datas: [] });
    grupos.get(titulo)?.datas.push(dataBr(data).slice(0, 5));
  }
  return <div aria-label="Datas do gráfico" role="group"
    style={{ display: "grid", gap: 6, paddingTop: 10, fontSize: 12, lineHeight: 1.45 }}>
    {Array.from(grupos, ([nome, { cor, datas }]) => (
      <div key={nome} style={{ display: "flex", gap: 8, alignItems: "baseline", flexWrap: "wrap" }}>
        <span style={{ borderLeft: "4px solid " + cor, paddingLeft: 7, fontWeight: 600 }}>{nome}</span>
        {datas.length <= 5 ? <span>{datas.join(", ")}</span> :
          <details><summary style={{ cursor: "pointer" }}>{datas.length} dias</summary>{datas.join(", ")}</details>}
      </div>
    ))}
  </div>;
}

function GraficoVendas({ report, indicador }: { report: Vendas; indicador: Indicador }) {
  const canvas = useRef<HTMLCanvasElement>(null);
  useEffect(() => {
    const node = canvas.current;
    const ctx = node?.getContext("2d");
    if (!node || !ctx) return;
    const pontos = serie(report, indicador);
    const grupos: { index: number; total: number }[][] = [];
    let anterior = -2;
    pontos.forEach(({ total }, index) => {
      if (total === null) return;
      if (index !== anterior + 1) grupos.push([]);
      grupos[grupos.length - 1].push({ index, total });
      anterior = index;
    });
    const valores = grupos.flatMap((grupo) => grupo.map(({ total }) => total));
    function draw() {
      if (!node || !ctx) return;
      const { width, height } = node.getBoundingClientRect();
      if (!width || !height) return;
      const scale = Math.min(window.devicePixelRatio || 1, 3);
      node.width = Math.round(width * scale);
      node.height = Math.round(height * scale);
      ctx.scale(scale, scale);
      const vars = getComputedStyle(node);
      const printing = window.matchMedia("print").matches;
      const ink = printing ? "#344253" : vars.getPropertyValue("--muted").trim();
      const grid = printing ? "#cbd4df" : vars.getPropertyValue("--chart-grid").trim();
      const accent = printing ? "#0051fa" : vars.getPropertyValue("--accent").trim();
      const left = 50, right = width - 28, top = 16, bottom = height - 48;
      const min = Math.min(0, ...valores);
      const max = Math.max(1, ...valores);
      const isolados = new Set(grupos.filter(grupo => grupo.length === 1).map(grupo => grupo[0].index));
      const inicioIsolado = isolados.has(0) ? 0.5 : 0;
      const fimIsolado = isolados.has(pontos.length - 1) ? 0.5 : 0;
      const intervalo = (right - left) / Math.max(1, pontos.length - 1 + inicioIsolado + fimIsolado);
      const x = (index: number) => pontos.length === 1
        ? (left + right) / 2 : left + (index + inicioIsolado) * intervalo;
      const y = (value: number) => bottom - (bottom - top) * (value - min) / (max - min);
      ctx.font = "11px Inter, sans-serif";
      ctx.fillStyle = ink;
      ctx.strokeStyle = grid;
      ctx.textAlign = "right";
      for (let i = 0; i <= 4; i++) {
        const total = min + (max - min) * i / 4;
        const pos = y(total);
        ctx.beginPath();
        ctx.moveTo(left, pos);
        ctx.lineTo(right, pos);
        ctx.stroke();
        if (indicador !== "pedidos" || max - min >= 4 || Number.isInteger(total)) {
          ctx.fillText(abreviado.format(total), left - 8, pos + 4);
        }
      }
      const grafite = !printing && document.documentElement.dataset.tema === "grafite";
      // O valor isolado ocupa a largura do próprio dia, sem avançar sobre a faixa vizinha.
      const inicioLinha = (i: number) => isolados.has(i) ? Math.max(left, x(i) - intervalo / 2) : x(i);
      const fimLinha = (i: number) => isolados.has(i) ? Math.min(right, x(i) + intervalo / 2) : x(i);
      const todos = intervalo >= 44;
      const markers = todos ? pontos.map((_, i) => i) :
        [...new Set([0, Math.floor((pontos.length - 1) / 2), pontos.length - 1])];
      markers.forEach((index, i) => {
        if (!todos && width < 350 && i > 0 && i < markers.length - 1) return;
        ctx.textAlign = "center";
        ctx.fillStyle = ink;
        ctx.fillText(dataBr(pontos[index].data).slice(0, 5), Math.max(20, Math.min(width - 20, x(index))), bottom + 17);
      });
      pontos.forEach(({ evento, faixa }, index) => {
        if (!evento && !faixa) return;
        const domingo = evento === "Domingo";
        const cor = domingo ? (grafite ? "#cad5e5" : "#43546c") :
          evento ? (grafite ? "#ffcc74" : "#894509") : faixa ? estilos[faixa].cor : ink;
        const largura = Math.min(96, Math.max(1, intervalo - 3));
        const centro = Math.max(largura / 2, Math.min(width - largura / 2, x(index)));
        const legenda = largura >= 67 ? evento : largura >= 29 ? evento.slice(0,3) : "";
        ctx.save();
        ctx.fillStyle = cor;
        ctx.globalAlpha = legenda ? .14 : .9;
        ctx.beginPath();
        ctx.roundRect(centro - largura / 2, bottom + 23, largura, legenda ? 20 : 4, 5);
        ctx.fill();
        if (legenda) {
          ctx.globalAlpha = 1;
          ctx.font = "600 11px Inter, sans-serif";
          ctx.textAlign = "center";
          ctx.fillText(legenda, centro, bottom + 37);
        }
        ctx.restore();
      });
      for (const grupo of grupos) {
        ctx.fillStyle = accent;
        const primeiro = grupo[0];
        const inicio = inicioLinha(primeiro.index);
        const fim = fimLinha(grupo[grupo.length - 1].index);
        ctx.beginPath();
        ctx.moveTo(inicio, y(primeiro.total));
        if (grupo.length === 1) ctx.lineTo(fim, y(primeiro.total));
        for (const { index, total } of grupo.slice(1)) ctx.lineTo(x(index), y(total));
        ctx.strokeStyle = accent;
        ctx.lineWidth = 2.2;
        ctx.lineJoin = "round";
        ctx.stroke();
        if (intervalo > 15 && grupo.length > 1) {
          for (const ponto of grupo) {
            ctx.beginPath();
            ctx.arc(x(ponto.index), y(ponto.total), 3.4, 0, Math.PI * 2);
            ctx.fill();
          }
        }
      }
    }
    const resize = new ResizeObserver(draw);
    resize.observe(node);
    const theme = new MutationObserver(draw);
    theme.observe(document.documentElement, { attributes: true, attributeFilter: ["data-tema"] });
    window.addEventListener("beforeprint", draw);
    window.addEventListener("afterprint", draw);
    draw();
    return () => {
      resize.disconnect();
      theme.disconnect();
      window.removeEventListener("beforeprint", draw);
      window.removeEventListener("afterprint", draw);
    };
  }, [report, indicador]);

  return (
    <>
    <canvas ref={canvas} className="metricas-chart" role="img"
      aria-label={indicador === "pedidos"
        ? "Pedidos válidos por dia. Os valores estão na tabela de vendas por dia."
        : "Faturamento em reais por dia. Os valores estão na tabela de vendas por dia."} />
    <CalendarioGrafico pontos={serie(report, indicador)} />
    </>
  );
}

export function Metricas() {
  const [filtros, setFiltros] = useState<Periodo>(() => {
    const hoje = dataLocal(new Date());
    return { inicio: hoje.slice(0, 7) + "-01", fim: hoje };
  });
  const [consulta, setConsulta] = useState<Periodo>(filtros);
  const [vendas, setVendas] = useState<Vendas>();
  const [indicador, setIndicador] = useState<Indicador>("faturamento_centavos");
  const [busy, setBusy] = useState(true);
  const [erro, setErro] = useState("");
  const [filtroErro, setFiltroErro] = useState("");
  useEffect(() => {
    const controller = new AbortController();
    let active = true;
    const timer = setTimeout(() => controller.abort(), 58000);
    setBusy(true);
    setErro("");
    setVendas(undefined);
    fetch("/api/central/v1/metricas/vendas?" + new URLSearchParams(consulta), {
      credentials: "same-origin", cache: "no-store", redirect: "error", signal: controller.signal,
    }).then(async (response) => {
      if (response.status === 403) throw new Error("Sua conta ainda não tem acesso a Vendas FARMA.");
      if (!response.ok) throw new Error("Não foi possível consultar a fonte de vendas. Tente novamente.");
      const report = lerVendas(await response.json(), consulta);
      if (active) setVendas(report);
    }).catch((reason) => {
      if (active) setErro(controller.signal.aborted ? "A fonte de vendas excedeu o prazo." :
        reason instanceof Error && !(reason instanceof TypeError)
          ? reason.message : "Não foi possível acessar a fonte de vendas.");
    }).finally(() => {
      clearTimeout(timer);
      if (active) setBusy(false);
    });
    return () => {
      active = false;
      clearTimeout(timer);
      controller.abort();
    };
  }, [consulta]);

  const totals = vendas?.totais;
  const kpis = totals && [
    { title: "Faturamento", value: dinheiro(totals.faturamento_centavos), icon: Banknote, primary: true },
    { title: "Pedidos válidos", value: numeros.format(totals.pedidos), icon: ShoppingBag },
    { title: "Receita de produtos", value: dinheiro(totals.produtos_centavos), icon: Package },
    { title: "Frete", value: dinheiro(totals.frete_centavos), icon: Truck },
  ];
  return (
    <div className="metricas">
      <header className="metricas-heading">
        <div>
          <p className="metricas-kicker"><span className="metricas-print-name">NexoFlow Métricas</span><span>FARMA</span></p>
          <h1>Vendas</h1>
          <p>Homologação · Dados reais do Data Studio</p>
        </div>
        <div className="metricas-export">
          <button className="metricas-secondary" disabled={!vendas || busy} onClick={() => window.print()}>
            <Printer size={16} aria-hidden="true" /> Imprimir
          </button>
          <button className="refresh" title="Abra a impressão e selecione Salvar como PDF" disabled={!vendas || busy}
            onClick={() => window.print()}>
            Exportar PDF <ArrowUpRight size={16} aria-hidden="true" />
          </button>
        </div>
      </header>
      <form className="metricas-filter" onSubmit={(event) => {
        event.preventDefault();
        const intervalo = Date.parse(filtros.fim) - Date.parse(filtros.inicio);
        if (!Number.isFinite(intervalo) || intervalo < 0 || intervalo >= 366 * umDia) {
          setFiltroErro("Escolha um período de até 366 dias, com início anterior ou igual ao fim.");
          return;
        }
        setFiltroErro("");
        setConsulta({ ...filtros });
      }}>
        <CalendarDays size={18} aria-hidden="true" />
        <label>Início<input type="date" value={filtros.inicio} required
          onChange={(event) => setFiltros({ ...filtros, inicio: event.target.value })} /></label>
        <label>Fim<input type="date" value={filtros.fim} required
          onChange={(event) => setFiltros({ ...filtros, fim: event.target.value })} /></label>
        <button className="refresh" disabled={busy}>Aplicar período</button>
      </form>
      {filtroErro && <p role="alert">{filtroErro}</p>}
      {busy && <p className="waiting" role="status">Consultando a publicação de vendas…</p>}
      {erro && <div className="error-panel" role="alert"><div><h2>Vendas indisponíveis</h2><p>{erro}</p></div></div>}
      {vendas && totals && kpis && (
        <>
          <div className="metricas-source">
            <span>{dataBr(vendas.inicio)} a {dataBr(vendas.fim)} · Belém</span>
            <span title={vendas.revisao}>Revisão publicada v{vendas.versao}</span>
          </div>
          <section className="metricas-kpis" aria-label="Indicadores de vendas">
            {kpis.map(({ title, value, icon: Icon, primary }) => (
              <article key={title} className={primary ? "metrica-card metrica-primary" : "metrica-card"}>
                <span className="metrica-icon"><Icon size={17} aria-hidden="true" /></span>
                <h2>{title}</h2>
                <p>{value}</p>
              </article>
            ))}
          </section>
          {totals.pedidos === 0 && (
            <p className="metricas-empty" role="status">Sem vendas registradas na revisão para este período.</p>
          )}
          <div className="metricas-graphs">
              <section className="panel metricas-section" aria-labelledby="metricas-evolucao">
                <div className="metricas-graph-head">
                  <h2 id="metricas-evolucao">Evolução diária</h2>
                  <div className="metricas-graph-controls" role="group" aria-label="Indicador do gráfico">
                    <button className="metricas-secondary" aria-pressed={indicador === "faturamento_centavos"}
                      onClick={() => setIndicador("faturamento_centavos")}>Faturamento</button>
                    <button className="metricas-secondary" aria-pressed={indicador === "pedidos"}
                      onClick={() => setIndicador("pedidos")}>Pedidos</button>
                  </div>
                </div>
                <p className="metricas-unit">
                  {indicador === "pedidos" ? "Pedidos válidos" : "Faturamento em reais"}
                  {vendas.dias.length < 1 + (Date.parse(vendas.fim) - Date.parse(vendas.inicio)) / umDia &&
                    " · Dias sem registro ficam sem ponto no gráfico"}
                </p>
                <GraficoVendas report={vendas} indicador={indicador} />
              </section>
              <section className="panel metricas-section" aria-labelledby="metricas-composicao">
                <h2 id="metricas-composicao">Composição do faturamento</h2>
                <dl className="metricas-breakdown">
                  {[{ name: "Produtos", value: totals.produtos_centavos }, { name: "Frete", value: totals.frete_centavos }]
                    .map(({ name, value }) => {
                      const share = totals.faturamento_centavos > 0 && value >= 0 && value <= totals.faturamento_centavos
                        ? value / totals.faturamento_centavos : null;
                      return <div key={name}>
                        <dt>{name}</dt><dd>{dinheiro(value)}</dd>
                        {share !== null && <>
                          <progress aria-label={"Participação de " + name.toLowerCase()} value={share} max={1} />
                          <small>{percentual.format(share)} do faturamento</small>
                        </>}
                      </div>;
                    })}
                </dl>
              </section>
            </div>
          <CalendarioVendas report={vendas} />
          {vendas.dias.length > 0 && (
            <section className="panel metricas-section metricas-detail" aria-labelledby="metricas-dias">
              <h2 id="metricas-dias"><span className="nf-titulo-impresso">Vendas por dia</span><span className="nf-titulo-detalhe">Detalhamento financeiro diário</span></h2>
              <div className="metricas-table-wrap" tabIndex={0} role="region" aria-labelledby="metricas-dias">
                <table className="metricas-table">
                  <thead><tr><th scope="col">Data</th><th scope="col">Pedidos</th><th scope="col">Produtos</th>
                    <th scope="col">Frete</th><th scope="col">Faturamento</th></tr></thead>
                  <tbody>{vendas.dias.map((dia) => (
                    <tr key={dia.data}><th scope="row">{dataBr(dia.data)}</th><td>{numeros.format(dia.pedidos)}</td>
                      <td>{dinheiro(dia.produtos_centavos)}</td><td>{dinheiro(dia.frete_centavos)}</td>
                      <td>{dinheiro(dia.faturamento_centavos)}</td></tr>
                  ))}</tbody>
                </table>
              </div>
            </section>
          )}
          <p className="metricas-foot">Fonte PostgreSQL do Data Studio · FARMA · Revisão {vendas.revisao}</p>
        </>
      )}
    </div>
  );
}
