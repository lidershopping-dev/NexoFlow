import { Waypoints } from "lucide-react";

const catalog = [
  {
    title: "NexoFlow Hub · Nuvem",
    description: "As consultas agregadas cobrem os recibos disponíveis para o ambiente e o segmento selecionados.",
    sources: [
      { name: "API do Hub", status: "Monitorada por chamada", coverage: "Execuções e consultas do Hub. A aba Consumo exibe rota, horário, código HTTP e latência das chamadas instrumentadas." },
      { name: "Webhook Weni", status: "Monitorado por chamada", coverage: "Entregas de eventos da Weni ao Hub. A aba Consumo exibe as requisições registradas e seus códigos HTTP." },
      { name: "API FarmaLíder", status: "Monitoramento parcial", coverage: "Clientes, pedidos, itens e histórico. Os recibos medem consultas HTTP e respostas 5xx no recorte disponível. A cobertura de pedidos depende da conciliação de cada janela." },
      { name: "API Weni Flows", status: "Monitoramento parcial", coverage: "Contatos, mensagens, campos, grupos e eventos. A aba Consumo exibe consultas HTTP e contatos consultados quando os recibos trazem esses contadores." },
      { name: "API Weni Chats", status: "Monitoramento parcial", coverage: "Salas e atendimentos. A aba Consumo exibe as consultas HTTP agregadas das coletas cobertas pelos recibos." },
      { name: "Weni Insights · MCP", status: "Acompanhado por execução", coverage: "Coleta de indicadores de atendimento e satisfação. As execuções e os checkpoints mostram o avanço por janela." },
      { name: "APIs publicadora e leitora do PostgreSQL", status: "Acompanhadas por revisão READY", coverage: "A publicação confirma os lotes no PostgreSQL privado. A API leitora serve a revisão publicada para o NexoFlow Métricas." },
      { name: "n8n", status: "Acompanhado por execução", coverage: "Agendamentos, estados, tentativas e recibos das rotinas do Hub." },
      { name: "Meta Ads API", status: "Acompanhada por coleta", coverage: "Rotinas horárias de anúncios e investimento. O Métricas sinaliza a cobertura de veiculação e atribuição conforme as evidências disponíveis." },
      { name: "Google Ads API", status: "Aguardando conexão", coverage: "A integração aguarda configuração para consultar campanhas, investimento e conversões do Google Ads dos segmentos. Esses dados serão apresentados no NexoFlow Métricas para análise de BI." },
      { name: "iFood", status: "Aguardando infraestrutura e dados", coverage: "A integração de dados aguarda infraestrutura e conexão com a origem." },
    ],
  },
  {
    title: "NexoFlow Windows · Local",
    description: "As execuções locais podem ser conferidas nos logs do aplicativo. Os contadores dessa instalação ficam fora da aba Consumo.",
    sources: [
      { name: "API FarmaLíder", status: "Conforme o perfil local", coverage: "Consultas de clientes, pedidos, itens e histórico." },
      { name: "API Weni Flows", status: "Conforme o perfil local", coverage: "Contatos, mensagens, campos, grupos e eventos." },
      { name: "API Weni Chats", status: "Conforme o perfil local", coverage: "Leitura de salas e atendimentos." },
      { name: "Weni Insights", status: "Conforme o perfil local", coverage: "Indicadores de atendimento e satisfação." },
      { name: "Meta Ads API", status: "Conforme o perfil local", coverage: "Leitura de anúncios, campanhas e Insights nas contas configuradas." },
      { name: "Google Ads API", status: "Aguardando conexão", coverage: "Integração prevista no perfil local para consultar dados das campanhas dos segmentos no Google Ads e apresentá-los no NexoFlow Métricas para análise de BI." },
      { name: "API publicadora do PostgreSQL", status: "Conforme o perfil local", coverage: "Envio de lotes e confirmação de revisões no perfil de publicação PostgreSQL." },
    ],
  },
];

export function ApiCatalog() {
  return (
    <section className="panel api-card api-coverage" aria-labelledby="api-catalog-title">
      <h2 id="api-catalog-title">Catálogo de APIs do NexoFlow</h2>
      <p>Confira os contadores disponíveis por fonte na aba Consumo.</p>
      {catalog.map(({ title, description, sources }) => (
        <div key={title}>
          <h3>{title}</h3>
          <p>{description}</p>
          <ul>{sources.map(({ name, status, coverage }) => (
            <li key={name}>
              <Waypoints size={17} aria-hidden="true" />
              <div><strong>{name}</strong><p>{coverage}</p></div>
              <span>{status}</span>
            </li>
          ))}</ul>
        </div>
      ))}
      <p>Monitoramento de recursos e backup em <a href="#infraestrutura">Infraestrutura</a>.</p>
    </section>
  );
}
