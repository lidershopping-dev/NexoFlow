import {useRef, useState} from "react";
import {lessons} from "./academy-lessons";
import "./academy.css";

const normalize = (s:string) => s.normalize("NFD").replace(/[\u0300-\u036f]/g,"").toLowerCase();
const stamp = (n:number) => Math.floor(n/60)+":"+String(Math.floor(n%60)).padStart(2,"0");
const path = location.protocol === "file:" ? "./media/" : "/assets/academy-v1/";

export function Academy({manual,initial=0}:{manual?:(i:number)=>void,initial?:number}) {
 const [index,select] = useState(initial);
 const [term,search] = useState("");
 const [cc,caption] = useState(false);
 const [start,seek] = useState(0);
 const [error,fail] = useState(false);
 const [done,finish] = useState<number[]>([]);
 const player = useRef<HTMLVideoElement>(null);
 const lesson = lessons[index];
 const src = path + lesson.id;
 function open(i:number,time=0) {
   const el=player.current;
   seek(time);
   if (i===index && el) {
     el.currentTime=time;
     void el.play().catch(()=>{});
   } else {fail(false);select(i);}
   if(el && (el.getBoundingClientRect().top<70 || innerWidth<960))
     el.scrollIntoView({block:"center"});
 }
 const q=normalize(term.trim());
 const found=lessons.map((l,i)=>({l,i,hit:q?l.segments.find(s=>normalize(s.text).includes(q)):undefined}))
  .filter(({l,hit})=>hit||normalize(l.title+" "+l.question+" "+l.goal).includes(q));
 return <section className="academy" aria-label="Academy do NexoFlow">
  <div className="ac-head"><div><small>NEXOFLOW MÉTRICAS &nbsp; / &nbsp; DELIVERY</small>
  <h2>Academy</h2><p>Aprenda a encontrar respostas nos relatórios. Os exemplos usam dados simulados.</p></div>
  <span>{lessons.length} aulas · {Math.round(lessons.reduce((n,v)=>n+v.duration,0)/60)} min</span></div>
  <div className="ac-grid">
   <div className="ac-focus">
    <video ref={player} key={src} controls playsInline preload="metadata" poster={src+".jpg"} aria-label={lesson.title}
     onError={()=>fail(true)} onEnded={()=>finish(prev=>prev.includes(index)?prev:[...prev,index])}
     onLoadedMetadata={e=>{const v=e.currentTarget;
       if(v.textTracks[0]) v.textTracks[0].mode=cc?"showing":"disabled";
       if(start){v.currentTime=start;void v.play().catch(()=>{});}
     }} src={src+".mp4"}>
     <track kind="captions" label="Português (Brasil)" srcLang="pt-BR" src={src+".vtt"}/>
    </video>
    {error&&<p role="alert">Vídeo indisponível. Confira a conexão ou abra a transcrição abaixo.</p>}
    <div className="ac-tools"><span>Aula {lesson.id} · {stamp(lesson.duration)} · Voz por IA</span>
    <button type="button" aria-pressed={cc} onClick={()=>{
      const track=player.current?.textTracks[0];
      if(track){track.mode=cc?"disabled":"showing";caption(!cc);}
    }}>CC · Legendas {cc?"ativadas":"desativadas"}</button></div>
    <h3>{lesson.question}</h3><p>{lesson.goal}</p>
    <div className="ac-tools">
     {manual&&<button type="button" onClick={()=>manual(index)}>Consultar Manual do NexoFlow</button>}
     {index<lessons.length-1&&<button type="button" className="ac-next" onClick={()=>{search("");open(index+1);}}>Próxima aula →</button>}
    </div>
    <details key={lesson.id}><summary>Transcrição e atalhos por trecho</summary>
     {lesson.segments.map(s=><button className="ac-line" key={s.at} onClick={()=>open(index,s.at)}><b>{stamp(s.at)}</b>{s.text}</button>)}
    </details>
   </div>
   <aside aria-label="Aulas disponíveis">
    <label>O que você quer encontrar?
     <input type="search" value={term} onChange={e=>search(e.target.value)} placeholder="Ex. frete, espera ou cliente"/>
    </label>
    <div className="ac-list">
    {!found.length&&<p role="status">Nenhuma aula encontrada. Tente outra palavra ou limpe a busca.</p>}
    {found.map(({l,i,hit})=><button key={l.id} type="button" aria-current={index===i?"step":undefined} onClick={()=>open(i,hit?.at)}>
     <span>{done.includes(i)?"✓":l.id}</span>
     <div><strong>{l.title}</strong><p>{hit?stamp(hit.at)+" · "+hit.text:l.question}</p></div>
     <time>{stamp(l.duration)}</time></button>)}
    </div>
   </aside>
  </div>
 </section>
}

const sections = [
 ["resumo","Confira o segmento e aplique o período. Em Evolução diária, alterne entre Faturamento e Pedidos. Veja os dias de maior movimento e compare o ticket médio.","Se o dia está em andamento, compare com o mesmo horário ou espere a conclusão da leitura. Sem cobertura não significa loja fechada."],
 ["vendas","Em Vendas por dia, clique no título da coluna para ordenar. Confira a soma de produtos e frete na mesma data. Para calcular o ticket médio, divida o faturamento pelos pedidos válidos.","Um vínculo em conferência pode pertencer a um pedido já incluído. Não acrescente esse valor outra vez."],
 ["clientes","Confira quantas pessoas compraram. Compare pedidos por cliente e receita média por cliente. Use a tabela para ver a última compra no recorte.","Uma pessoa pode ter vários pedidos. A receita média por cliente e o ticket por pedido têm divisores diferentes."],
 ["pedidos-por-cliente","Em Pedidos e produtos por cliente, digite parte do nome e pressione Pesquisar. Compare referência, emissão, quantidade e valor. Limpe a pesquisa para voltar à lista.","Se não encontrar a compra, confira a data de emissão e a paginação. Nome restrito depende da permissão do perfil. Mesmo nome e valor não provam duplicidade."],
 ["produtos","Use Buscar no ranking e digite parte do produto. Confira o código e ordene por Unidades ou Receita. Para comparar com Vendas, exclua o frete.","A lista exibe até 50 produtos. Uma ausência no ranking não comprova falta de vendas. Veja se há itens incompletos."],
 ["abc","Comece pela receita por classe. A participação acumulada inclui as linhas anteriores. Clique em Consultar pares para encontrar produtos no mesmo pedido.","Sem código ou com receita em conferência, a classificação pode ficar indisponível. Confira o período e a cobertura de produtos."],
 ["anuncios","Confira o fuso da conta. Divida investimento por pedidos atribuídos para calcular o CPA. Para o ROAS, divida receita atribuída pelo investimento. O CAC do período considera compradores distintos, inclusive recorrentes.","Não compare um índice em análise com zero. Confira o gasto e use a mesma seleção de anúncios, conta, período e revisão."],
 ["pedidos-dos-anuncios","Em Buscar por, escolha campanha, grupo ou anúncio. Informe o ID da Meta e clique em Buscar pedidos. Confira as datas e os valores. No PET a compra pode ocorrer até 168 horas após o clique, inclusive.","Se estiver vazio, revise o nível do ID e o dia do clique no fuso da conta. Se os dados mudaram, aplique o período novamente."],
 ["atendimentos","Confira os desfechos das conversas e a última atualização. Para analisar a demora, separe espera, primeira resposta e duração dos atendimentos humanos encerrados.","Conversa sem desfecho pode indicar que o cliente deixou de responder. Tempos ausentes não comprovam espera zero."],
 ["avaliacoes","Compare a distribuição por estrelas com o total de respostas. O CSAT é a parcela de notas 4 e 5. Digite parte do nome para localizar um atendente.","Limpe a pesquisa se a tabela estiver vazia. Confira a atualização. A nota média considera todas as notas e não equivale ao percentual de satisfação."],
 ["base","Use Nome do cliente para localizar o cadastro no histórico publicado. Confira contatos vinculados, receita e última compra. Em Cidades com mais contatos, pesquise a cidade.","Sem compra identificada indica que o vínculo não foi localizado. Não conclua que a pessoa nunca comprou. Para analisar só uma semana, abra Meus clientes."]
];
export function LearningCenter({page}:{page:string}) {
 const current=Math.max(0,sections.findIndex(s=>s[0]===page));
 const panel=useRef<HTMLDialogElement>(null);
 const [view,set]=useState("home");
 const [idx,setIndex]=useState(current);
 const [term,find]=useState("");
 function show(v:string,i=idx){
   setIndex(i);set(v);find("");
   if(panel.current)panel.current.scrollTop=0;
 }
 function start(){
  show("home",current);
  panel.current?.showModal();
 }
 const entries=sections.map(([slug,how,why],i)=>({slug,how,why,i,l:lessons[i]}))
   .filter(x=>normalize([x.l.title,x.l.question,x.how,x.why].join(" ")).includes(normalize(term.trim())));
 return <div className="nfLearn">
  <button type="button" className="nfHelp" onClick={start} aria-haspopup="dialog" aria-label="Ajuda do Métricas">
    <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" aria-hidden="true"><circle cx="12" cy="12" r="10"/><path d="M9 9a3 3 0 1 1 4 3c-1 .5-1 1-1 2M12 16v2"/></svg><span>Ajuda</span>
  </button>
  <dialog className={"nfDrawer "+view} ref={panel} aria-label="Central de aprendizagem" onClose={()=>set("home")} onClick={e=>{if(e.target===e.currentTarget && e.clientX<e.currentTarget.getBoundingClientRect().left)e.currentTarget.close()}}>
   <div className="nfBar"><button type="button" onClick={()=>show("home")} disabled={view==="home"}>{view==="home"?"Ajuda do Métricas":"← Voltar à ajuda"}</button><button type="button" aria-label="Fechar ajuda" onClick={()=>panel.current?.close()}>✕</button></div>
   <div className="nfContent">
    {view==="home"&&<>
     <small>NEXOFLOW MÉTRICAS</small>
     <h2>Como podemos ajudar?</h2>
     <p>Você está em <strong>{lessons[current].title}</strong>. Consulte o guia ou assista à aula sem sair do relatório.</p>
     <button className="nfTile" onClick={()=>show("guide",current)}><b>☰</b><span><strong>Manual do NexoFlow</strong>Aprenda a usar os filtros, entender os indicadores e resolver dúvidas.</span></button>
     <button className="nfTile" onClick={()=>show("video",current)}><b>▶</b><span><strong>Academy</strong>Veja a demonstração de {lessons[current].title} ou escolha outra das 11 aulas.</span></button>
    </>}
    {view==="video"&&<Academy initial={idx} manual={i=>show("guide",i)}/>}
    {view==="guide"&&<>
     <small>GUIA DO MÉTRICAS · DELIVERY</small><h2>Manual do NexoFlow</h2>
     <p>Escolha o segmento e confira as datas antes de aplicar um período. Feche a ajuda para continuar de onde parou.</p>
     <input type="search" aria-label="Pesquisar no manual" value={term} placeholder="Pesquisar por assunto ou problema" onChange={e=>find(e.target.value)}/>
     {entries.sort((a,b)=>Number(b.i===idx)-Number(a.i===idx)).map(({i,l,how,why})=><details key={i+term+idx} open={!!term||i===idx}><summary>{l.title}</summary><strong>{l.question}</strong><p>{how}</p><strong>O que conferir</strong><p>{why}</p><button onClick={()=>show("video",i)}>▶ Assistir à aula · {stamp(l.duration)}</button></details>)}
     {!entries.length&&<p role="status">Nenhum assunto encontrado. Tente outra palavra.</p>}
     <details open={!!term}><summary>Problemas comuns</summary><p><b>Falha ao carregar ou tempo esgotado.</b> Verifique a conexão e tente um período menor. Se persistir, informe a aba, o período e o horário ao responsável, sem dados pessoais.</p><p><b>Dados parciais.</b> Use apenas os valores confirmados. Confira a próxima atualização antes de fechar o relatório.</p><p><b>Acesso restrito.</b> Confira a conta e o segmento. Solicite ao administrador a revisão do perfil.</p><p><b>PDF.</b> Use Exportar PDF e confira o período e a seção selecionada na prévia antes de salvar.</p></details>
    </>}
   </div>
  </dialog>
 </div>
}
