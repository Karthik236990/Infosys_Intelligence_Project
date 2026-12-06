const D = window.DATA, $ = s => document.querySelector(s);
const esc = v => String(v ?? "").replace(/[&<>"]/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
const count = (rows, key) => Object.entries(rows.reduce((a, r) => (a[r[key]] = (a[r[key]] || 0) + 1, a), {})).sort((a, b) => b[1] - a[1]);
const link = (url, text) => `<a href="${esc(url)}" target="_blank" rel="noopener">${esc(text)}</a>`;
const options = (el, label, values) => el.innerHTML = `<option value="">${label}</option>` + values.map(v => `<option>${esc(v)}</option>`).join("");

// Overview
$("#summary").textContent = D.company_summary;
$("#kpis").innerHTML = [["$20.16B","FY26 revenue"],["328,594","Employees, 31 Mar 2026"],["59","Countries"],["290","Locations"],["1981","Founded"]]
  .map(([v, l]) => `<div class="card kpi"><b>${v}</b><span>${l}</span></div>`).join("");
$("#social").innerHTML = D.social_links.map(s => `<a class="chip" href="${s.url}" target="_blank" rel="noopener">${s.platform}</a>`).join("");
$("#profile").innerHTML = D.overview.map(o => `<tr><td>${esc(o.field)}</td><td>${esc(o.value)} <small>${link(o.source_url, "source")}</small></td></tr>`).join("");

// Business
$("#services").innerHTML = count(D.services, "category").map(([cat]) => `<div class="card"><h3>${esc(cat)}</h3><div class="chips">${D.services.filter(s => s.category === cat).map(s => `<span class="chip">${esc(s.offering)}</span>`).join("")}</div></div>`).join("");
$("#industries").innerHTML = D.industries.map(i => `<span class="chip">${esc(i.industry)}</span>`).join("");

// Leadership
options($("#group"), "All groups", count(D.leadership, "group").map(x => x[0]));
options($("#level"), "All seniority levels", count(D.leadership, "seniority").map(x => x[0]));
function drawPeople() {
  const q = $("#q").value.toLowerCase(), g = $("#group").value, l = $("#level").value;
  const rows = D.leadership.filter(p => (p.name + " " + p.designation).toLowerCase().includes(q) && (!g || p.group === g) && (!l || p.seniority === l));
  $("#count").textContent = `${rows.length} of ${D.leadership.length} people`;
  $("#people").innerHTML = rows.map(p => `<button class="card person" data-name="${esc(p.name)}"><div class="avatar">${esc(p.name.split(" ").filter(w => !w.endsWith(".")).map(w => w[0]).slice(0, 2).join(""))}</div><b>${esc(p.name)}</b><br><span class="mute">${esc(p.designation)}</span></button>`).join("") || "<p>No matches. Clear the search or filters.</p>";
}
["#q", "#group", "#level"].forEach(s => $(s).addEventListener("input", drawPeople)); drawPeople();
function openPerson(name) {
  const p = D.leadership.find(x => x.name === name);
  const li = "https://www.linkedin.com/search/results/people/?keywords=" + encodeURIComponent(name + " Infosys");
  $("#mbody").innerHTML = `<h2>${esc(p.name)}</h2><p><b>${esc(p.designation)}</b></p><p>${esc(p.summary)}</p><p class="mute">${esc(p.group)} · ${esc(p.seniority)}<br>${esc(p.verification)}</p><p>${p.profile_url ? link(p.profile_url, "Official profile") + "<br>" : ""}${link(li, "Search on LinkedIn")}<br>${link(p.source_url, "Source")}</p>`;
  $("#modal").hidden = false; $("#close").focus();
}
$("#people").addEventListener("click", e => { const b = e.target.closest("[data-name]"); if (b) openPerson(b.dataset.name); });
$("#close").onclick = () => $("#modal").hidden = true;
$("#modal").onclick = e => { if (e.target.id === "modal") $("#modal").hidden = true; };
addEventListener("keydown", e => { if (e.key === "Escape") $("#modal").hidden = true; });

// Locations
options($("#region"), "All regions", count(D.locations, "region").map(x => x[0]));
const xy = (lat, lon) => [(lon + 180) * 2, (90 - lat) * 2];
function drawMap() {
  const r = $("#region").value, rows = D.locations.filter(l => !r || l.region === r);
  let s = '<rect width="720" height="360" fill="#0b1730"/>';
  for (let x = 0; x <= 720; x += 60) s += `<path d="M${x} 0V360" stroke="#ffffff18"/>`;
  for (let y = 0; y <= 360; y += 60) s += `<path d="M0 ${y}H720" stroke="#ffffff18"/>`;
  s += rows.map(l => { const [x, y] = xy(l.latitude, l.longitude), hq = l.type === "Headquarters";
    return `<circle cx="${x}" cy="${y}" r="${hq ? 5 : 2.8}" fill="${hq ? "#fbbf24" : "#7dd3fc"}" data-t="${esc(l.city + ", " + l.country + (hq ? " (headquarters)" : ""))}"><title>${esc(l.city + ", " + l.country)}</title></circle>`; }).join("");
  $("#map").innerHTML = s;
  $("#loccount").textContent = `${rows.length} cities in ${count(rows, "country").length} countries (selection from the official list)`;
  $("#countries").innerHTML = count(rows, "country").map(([c, n]) => `<span class="chip">${esc(c)}: ${n}</span>`).join("");
}
$("#region").onchange = drawMap; drawMap();
$("#map").addEventListener("click", e => { if (e.target.dataset.t) $("#picked").textContent = e.target.dataset.t; });

// Network
const colors = {Subsidiary:"#1d4ed8", Acquisition:"#0f766e", "Announced acquisition":"#64748b", Partner:"#b45309", "Key person":"#7c3aed"};
const keyPeople = D.leadership.filter(p => ["Nandan M. Nilekani","Salil Parekh","Ashiss Kumar Dash","Jayesh Sanghrajka","Mohammed Rafee Tarafdar"].includes(p.name))
  .map(p => ({name:p.name, relationship:"Key person", focus:p.designation, country:"", value:"", year:"", source_url:p.source_url}));
const nodes = [...D.entities, ...keyPeople], hidden = new Set();
function drawGraph() {
  const rows = nodes.filter(n => !hidden.has(n.relationship)).sort((a, b) => a.relationship.localeCompare(b.relationship));
  const pts = rows.map((n, i) => { const a = i / rows.length * 2 * Math.PI - Math.PI / 2 + Math.PI / rows.length; return [450 + 260 * Math.cos(a), 310 + 280 * Math.sin(a), n, a]; });
  $("#graph").innerHTML = pts.map(([x, y]) => `<path d="M450 310L${x} ${y}" stroke="#d5dbea"/>`).join("") +
    pts.map(([x, y, n, a]) => `<g data-n="${esc(n.name)}" tabindex="0" style="cursor:pointer"><circle cx="${x}" cy="${y}" r="9" fill="${colors[n.relationship]}"/><text x="${x + (Math.cos(a) >= 0 ? 14 : -14)}" y="${y + 4}" font-size="12" text-anchor="${Math.cos(a) >= 0 ? "start" : "end"}">${esc(n.name)}</text></g>`).join("") +
    '<circle cx="450" cy="310" r="48" fill="#0b1730"/><text x="450" y="315" fill="#fff" text-anchor="middle" font-weight="700">Infosys</text>';
}
$("#rel").innerHTML = Object.entries(colors).map(([k, c]) => `<button class="chip" data-r="${k}" style="border-left:8px solid ${c}">${k}</button>`).join("");
$("#rel").onclick = e => { const r = e.target.dataset.r; if (!r) return; hidden.has(r) ? hidden.delete(r) : hidden.add(r); e.target.classList.toggle("off"); drawGraph(); };
const showNode = e => { const g = e.target.closest("[data-n]"); if (!g) return; const n = nodes.find(x => x.name === g.dataset.n);
  $("#detail").innerHTML = `<h3>${esc(n.name)}</h3>${esc(n.relationship)} · ${esc(n.focus)}${n.country ? " · " + esc(n.country) : ""}${n.year ? " · " + esc(n.year) : ""}${n.value ? "<br>Deal value: " + esc(n.value) : ""}<br>${link(n.source_url, "Source")}`; };
$("#graph").addEventListener("click", showNode); $("#graph").addEventListener("keydown", e => { if (e.key === "Enter") showNode(e); });
drawGraph();

// Analytics
function chart(title, pairs, unit = "", note = "") {
  const max = Math.max(...pairs.map(p => p[1]));
  $("#charts").insertAdjacentHTML("beforeend", `<div class="card"><h3>${title}</h3>${pairs.map(([k, v]) => `<div class="bar" title="${esc(k)}: ${v}${unit}"><span>${esc(k)}</span><span><i style="width:${v / max * 100}%"></i></span><span>${v.toLocaleString("en-IN")}${unit}</span></div>`).join("")}<p class="note">${note}</p></div>`);
}
chart("People by seniority", count(D.leadership, "seniority"), "", "Only people captured in this dataset.");
chart("People by group", count(D.leadership, "group"));
chart("Cities by region", count(D.locations, "region"), "", "Selected cities, not office counts.");
chart("Top countries by cities listed", count(D.locations, "country").slice(0, 8));
chart("Offerings by business category", count(D.services, "category"));
chart("Network by relationship type", count(D.entities, "relationship"));
chart("Revenue from operations (INR crore)", D.financials.filter(f => f.metric.startsWith("Revenue")).map(f => [f.fiscal_year, f.inr_crore]), "", "Growth FY25 to FY26: 9.6%.");
chart("Profit for the year (INR crore)", D.financials.filter(f => f.metric.startsWith("Profit")).map(f => [f.fiscal_year, f.inr_crore]), "", "Growth FY25 to FY26: 10.2%.");
chart("Shareholding, September 2026", D.shareholding_sep2026.map(s => [s.category, s.percent]), "%", "Third-party source (Arthneeti).");

// Method
$("#gaps").innerHTML = D.data_gaps.map(g => `<li>${esc(g.gap)}</li>`).join("");
$("#sources").innerHTML = D.sources.map(s => `<li>${link(s.url, s.title)}</li>`).join("");
$("#date").textContent = D.collected_on;
$("#dl").onclick = () => { const a = document.createElement("a"); a.href = URL.createObjectURL(new Blob([JSON.stringify(D, null, 2)], {type:"application/json"})); a.download = "infosys.json"; a.click(); };

const spy = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) document.querySelectorAll("nav a").forEach(a => a.classList.toggle("on", a.hash === "#" + e.target.id)); }), {rootMargin: "-45% 0px -50% 0px"});
document.querySelectorAll("section").forEach(s => spy.observe(s));
