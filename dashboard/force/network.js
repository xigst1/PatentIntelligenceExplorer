import {select, zoom, zoomIdentity, drag, forceSimulation, forceManyBody,
        forceLink, forceCollide, forceX, forceY} from "d3";

export default function render({parentElement, data, setTriggerValue}) {
  const root = parentElement.querySelector(".network");
  const signature = JSON.stringify([data.seed, data.nodes, data.links]);
  if (root.graph?.signature === signature) {
    root.graph.inspect(data.focus);
    return;
  }
  root.graph?.stop();
  root.replaceChildren();
  const box = select(root);
  const tools = box.append("div").attr("class","tools");
  const info = box.append("div").attr("class","info").attr("aria-live","polite");
  const svg = box.append("svg").attr("viewBox","0 0 900 540").attr("role","group")
    .attr("aria-label","Directed citation network").style("width","100%");
  const stage = svg.append("g");
  const pan = zoom().scaleExtent([0.03,12]).on("zoom", e => stage.attr("transform",e.transform));
  svg.call(pan).on("dblclick.zoom",null);
  const nodes = data.nodes.map(d => ({...d, r: d.id === data.seed ? 16 : 6 + Math.min(7, Math.sqrt(d.degree))}));
  const links = data.links.map(d => ({...d}));
  const byId = new Map(nodes.map(d => [d.id,d]));
  let frozen = false, labels = nodes.length <= 24, selected = data.focus;
  const simulation = forceSimulation(nodes)
    .force("links", forceLink(links).id(d=>d.id).distance(112))
    .force("charge",forceManyBody().strength(-320))
    .force("avoid",forceCollide(d=>d.r+15))
    .force("x",forceX(450).strength(0.07)).force("y",forceY(270).strength(0.1));
  const seed = byId.get(data.seed);
  seed.fx = 450; seed.fy = 270;
  const edges = stage.append("g").selectAll("path").data(links).join("path")
    .attr("fill","#73929b").attr("stroke","#73929b").attr("stroke-width",1.4);
  edges.append("title").text(d=>d.categories.join(", "));
  const node = stage.append("g").selectAll("g").data(nodes).join("g")
    .attr("tabindex",0).attr("role","button").attr("aria-label",d=>d.id).style("cursor","pointer");
  node.append("circle").attr("r",d=>d.r)
    .attr("fill",d=>d===seed?"#16344c":d.local?"#08776e":"#b66b21");
  node.append("text").attr("y",d=>d.r+15).attr("text-anchor","middle")
    .attr("stroke","white").attr("stroke-width",4).attr("paint-order","stroke")
    .attr("fill","#16344c").attr("font-size",13).text(d=>d.id);
  const describe = d => info.text(d.id+"  ·  "+(d.title || "Outside snapshot")+"  ·  "+d.degree+(d.degree===1?" visible link":" visible links"));
  function inspect(id) {
    selected = id;
    const neighbors = new Set([id]);
    edges.attr("opacity",d=>{
      if (d.source.id!==id && d.target.id!==id) return 0.2;
      neighbors.add(d.source.id); neighbors.add(d.target.id);
      return 1;
    });
    node.attr("opacity",d=>neighbors.has(d.id)?1:0.58);
    node.select("circle").attr("stroke",d=>d.id===id?"#f3b342":"white").attr("stroke-width",3);
    node.select("text").attr("display",d=>labels || d===seed || d.id===id ? null : "none");
    describe(byId.get(id));
  }
  function draw() {
    node.attr("transform",d=>"translate("+d.x+","+d.y+")");
    // Send labels outward on a star so they stay clear of incoming arrows.
    node.select("text")
      .attr("text-anchor",d=>d===seed?"middle":d.x<seed.x?"end":"start")
      .attr("x",d=>d===seed?0:(d.x<seed.x?-1:1)*(d.r+6))
      .attr("y",d=>d===seed?d.r+15:Math.abs(d.x-seed.x)<55?(d.y<seed.y?-16:23):5);
    edges.attr("d",({source:a,target:b})=>{
      const length = Math.max(1,Math.hypot(b.x-a.x,b.y-a.y)-b.r-3);
      return "M0,0H"+length+"m0,0l-7,-3v6z";
    }).attr("transform",({source:a,target:b})=>
      "translate("+a.x+","+a.y+")rotate("+Math.atan2(b.y-a.y,b.x-a.x)*180/Math.PI+")");
  }
  function fit() {
    const bounds = stage.node().getBBox();
    const k = Math.min(1.6,850/Math.max(1,bounds.width),490/Math.max(1,bounds.height));
    svg.call(pan.transform,zoomIdentity.translate(450,270).scale(k)
      .translate(-bounds.x-bounds.width/2,-bounds.y-bounds.height/2));
  }
  function button(label, action) {
    return tools.append("button").text(label).on("click",action);
  }
  button("Fit to screen",fit);
  button("Reset view",()=>{
    for (const d of nodes) {d.fx=null; d.fy=null;}
    seed.fx=450; seed.fy=270;
    simulation.alpha(1).tick(100);
    draw(); inspect(data.seed); fit();
    if (!frozen) simulation.restart();
  });
  const freeze = button("Freeze layout",()=>{
    frozen=!frozen;
    if (frozen) simulation.stop(); else simulation.alpha(0.35).restart();
    freeze.text(frozen?"Resume layout":"Freeze layout");
  });
  const toggle = button(labels?"Hide labels":"Show labels",()=>{
    labels=!labels; inspect(selected); toggle.text(labels?"Hide labels":"Show labels"); fit();
  });
  node.on("mouseenter",(_,d)=>describe(d)).on("mouseleave",()=>describe(byId.get(selected)))
    .on("click",(_,d)=>inspect(d.id))
    .on("dblclick",(e,d)=>{e.stopPropagation(); if(d.local) setTriggerValue("open",d.id);})
    .on("keydown",(e,d)=>{if(e.key==="Enter") inspect(d.id);})
    .call(drag().on("start",()=>{if(!frozen) simulation.alphaTarget(.2).restart();})
      .on("drag",(e,d)=>{d.fx=d.x=e.x; d.fy=d.y=e.y; draw();})
      .on("end",()=>simulation.alphaTarget(0)));
  simulation.on("tick",draw).tick(100);
  draw(); inspect(selected); fit();
  root.graph = {signature,inspect,stop:()=>simulation.stop()};
}
