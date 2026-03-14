/* ── Tronix AI — Inject Styles ───────────────────────────────── */
(function () {
  var css = `
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700&display=swap');
:root{--tp:#4f46e5;--tph:#4338ca;--ta:#06b6d4;--tb:#f0f4ff;--ts:#fff;--tbd:#e2e8f0;--tt:#1e293b;--tm:#64748b;--tg:#059669;--tw:#d97706;--tr:#dc2626;--rr:12px;--sh:0 1px 3px rgba(0,0,0,.08),0 4px 16px rgba(0,0,0,.06);--fn:'Plus Jakarta Sans',system-ui,sans-serif}
*{box-sizing:border-box}
.tw{font-family:var(--fn);color:var(--tt);max-width:1140px;margin:0 auto;padding-bottom:60px}
.t-hdr{display:flex;align-items:center;justify-content:space-between;padding:16px 0 20px;border-bottom:2px solid var(--tbd);margin-bottom:22px;flex-wrap:wrap;gap:12px}
.t-hdr-l{display:flex;align-items:center;gap:14px}
.t-logo{width:42px;height:42px;background:linear-gradient(135deg,#4f46e5,#06b6d4);border-radius:11px;display:flex;align-items:center;justify-content:center;font-size:20px;flex-shrink:0;box-shadow:0 4px 12px rgba(79,70,229,.3)}
.t-title h1{margin:0;font-size:20px;font-weight:700;background:linear-gradient(135deg,#4f46e5,#06b6d4);-webkit-background-clip:text;-webkit-text-fill-color:transparent}
.t-title p{margin:0;font-size:11px;color:var(--tm)}
.t-pbadge{display:flex;align-items:center;gap:8px;background:#f8faff;border:1px solid var(--tbd);border-radius:20px;padding:6px 14px;font:500 12px var(--fn)}
.t-sw{background:var(--tp);color:#fff;border:none;border-radius:6px;padding:4px 10px;font:500 11px var(--fn);cursor:pointer;transition:background .15s}
.t-sw:hover{background:var(--tph)}
.t-tabs{display:flex;gap:4px;margin-bottom:22px;background:#f1f5f9;border-radius:10px;padding:4px}
.t-tab{flex:1;background:none;border:none;padding:9px 14px;font:500 13px var(--fn);color:var(--tm);cursor:pointer;border-radius:8px;transition:all .2s;text-align:center}
.t-tab:hover{color:var(--tp);background:rgba(79,70,229,.06)}
.t-tab.active{background:#fff;color:var(--tp);box-shadow:0 1px 4px rgba(0,0,0,.1)}
.t-panel{display:none;animation:tFI .22s ease}.t-panel.active{display:block}
@keyframes tFI{from{opacity:0;transform:translateY(5px)}to{opacity:1;transform:none}}
.t-btn{font:500 13px var(--fn);padding:9px 18px;border-radius:8px;border:none;cursor:pointer;transition:all .15s;display:inline-flex;align-items:center;gap:6px}
.t-btn:active{transform:scale(.97)}
.t-btn.pri{background:var(--tp);color:#fff;box-shadow:0 2px 8px rgba(79,70,229,.25)}
.t-btn.pri:hover{background:var(--tph)}
.t-btn.sec{background:#f1f5f9;color:var(--tt);border:1px solid var(--tbd)}
.t-btn.sec:hover{background:#e2e8f0}
.t-btn:disabled{opacity:.5;cursor:default}
.t-lnk{background:none;border:none;color:var(--tm);font:13px var(--fn);cursor:pointer;text-decoration:underline;padding:4px 0}
.t-lnk:hover{color:var(--tp)}
.hidden{display:none!important}
.chat-layout{display:grid;grid-template-columns:1fr 265px;gap:18px}
@media(max-width:800px){.chat-layout{grid-template-columns:1fr}.t-help{display:none}}
.chat-main{display:flex;flex-direction:column}
.chat-msgs{min-height:370px;max-height:470px;overflow-y:auto;background:var(--tb);border:1px solid var(--tbd);border-radius:var(--rr);padding:18px;margin-bottom:12px;scroll-behavior:smooth}
.c-welcome{text-align:center;padding:28px 16px}
.c-wlogo{width:60px;height:60px;background:linear-gradient(135deg,#4f46e5,#06b6d4);border-radius:16px;display:flex;align-items:center;justify-content:center;font-size:28px;margin:0 auto 14px;box-shadow:0 6px 20px rgba(79,70,229,.3)}
.c-welcome h3{margin:0 0 6px;font-size:17px;font-weight:700}
.c-welcome p{color:var(--tm);font-size:13px;margin:0 0 18px}
.qps{display:flex;flex-wrap:wrap;justify-content:center;gap:7px}
.qp{background:#fff;border:1px solid var(--tbd);border-radius:18px;padding:6px 13px;font:13px var(--fn);cursor:pointer;transition:all .15s}
.qp:hover{background:#ede9fe;border-color:var(--tp);color:var(--tp)}
.c-bubble{display:flex;gap:9px;margin-bottom:12px;align-items:flex-start}
.c-bubble.usr{flex-direction:row-reverse}
.c-av{width:28px;height:28px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:13px;flex-shrink:0}
.ai-msg .c-av{background:linear-gradient(135deg,#4f46e5,#06b6d4)}
.usr .c-av{background:#e2e8f0}
.c-body{background:#fff;border:1px solid var(--tbd);border-radius:var(--rr);padding:10px 14px;font-size:14px;line-height:1.65;max-width:80%;box-shadow:var(--sh)}
.usr .c-body{background:#ede9fe;border-color:#c4b5fd}
.err .c-body{background:#fff1f2;border-color:#fecaca;color:var(--tr)}
.c-body strong{font-weight:600}.c-body h4{margin:8px 0 4px;font-size:13px;font-weight:600}
.c-body ul{margin:6px 0;padding-left:18px}.c-body li{margin-bottom:4px}
.chat-in{display:flex;gap:10px;align-items:flex-end}
#chat-input{flex:1;border:1.5px solid var(--tbd);border-radius:var(--rr);padding:10px 14px;font:14px var(--fn);resize:none;transition:border-color .2s,box-shadow .2s}
#chat-input:focus{outline:none;border-color:var(--tp);box-shadow:0 0 0 3px rgba(79,70,229,.12)}
.chat-ft{margin-top:8px;display:flex;justify-content:space-between;align-items:center}
.chat-ft small{color:var(--tm);font-size:11px}
.t-help{background:#fff;border:1px solid var(--tbd);border-radius:var(--rr);padding:16px;box-shadow:var(--sh);height:fit-content;position:sticky;top:20px}
.h-title{font:600 12px var(--fn);color:var(--tp);margin:0 0 12px;text-transform:uppercase;letter-spacing:.05em}
.h-sec{margin-bottom:14px}
.h-sec h5{font:600 11px var(--fn);color:var(--tt);margin:0 0 7px;text-transform:uppercase;letter-spacing:.05em}
.h-item{font-size:12px;color:var(--tm);padding:5px 0;border-bottom:1px solid #f8faff;display:flex;align-items:flex-start;gap:5px;cursor:pointer;transition:color .15s;line-height:1.4}
.h-item:hover{color:var(--tp)}.h-item:last-child{border-bottom:none}
.h-dot{width:4px;height:4px;border-radius:50%;background:var(--tp);flex-shrink:0;margin-top:5px;opacity:.5}
.a-hdr{display:flex;justify-content:space-between;align-items:center;margin-bottom:18px}
.a-hdr h3{margin:0;font-size:17px;font-weight:700}
.metrics-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:14px;margin-bottom:22px}
.mc{background:#fff;border:1px solid var(--tbd);border-radius:var(--rr);padding:16px;box-shadow:var(--sh);position:relative;overflow:hidden;transition:transform .15s,box-shadow .15s}
.mc:hover{transform:translateY(-2px);box-shadow:0 6px 20px rgba(0,0,0,.1)}
.mc::after{content:'';position:absolute;top:0;right:0;width:55px;height:55px;border-radius:0 12px 0 55px;opacity:.07}
.mc.ind::after{background:#4f46e5}.mc.cya::after{background:#06b6d4}.mc.amb::after{background:#f59e0b}
.mc.em::after{background:#059669}.mc.vio::after{background:#7c3aed}.mc.ros::after{background:#e11d48}
.mc.blu::after{background:#2563eb}.mc.tea::after{background:#0d9488}
.mc-top{display:flex;justify-content:space-between;align-items:flex-start;margin-bottom:8px}
.mc-icon{font-size:22px}
.mc-badge{font:500 10px var(--fn);padding:2px 7px;border-radius:20px}
.b-up{background:#d1fae5;color:#059669}.b-warn{background:#fef3c7;color:#d97706}.b-alert{background:#fee2e2;color:#dc2626}
.mc-val{font:700 22px var(--fn);margin-bottom:2px}
.mc-lbl{font:500 11px var(--fn);color:var(--tm);text-transform:uppercase;letter-spacing:.05em}
.mc-sub{font:11px var(--fn);color:var(--tm);margin-top:3px}
.mc-sk{background:linear-gradient(90deg,#f1f5f9 25%,#e2e8f0 50%,#f1f5f9 75%);background-size:200% 100%;animation:shim 1.4s infinite;border-radius:var(--rr);height:125px}
@keyframes shim{from{background-position:200% 0}to{background-position:-200% 0}}
.ins-box{background:#fff;border:1px solid var(--tbd);border-radius:var(--rr);padding:18px;margin-bottom:22px;box-shadow:var(--sh)}
.ins-hdr{display:flex;justify-content:space-between;align-items:center;margin-bottom:12px}
.ins-hdr h4{margin:0;font-size:14px;font-weight:700}
.ins-out{background:#fafbff;border-radius:8px;padding:14px;font-size:14px;line-height:1.75;border:1px solid #e8edff}
.ins-loading{color:var(--tm);font-style:italic;animation:pulse 1.5s infinite}
@keyframes pulse{0%,100%{opacity:1}50%{opacity:.4}}
.data-tbls{display:grid;grid-template-columns:1fr 1fr;gap:18px}
@media(max-width:768px){.data-tbls{grid-template-columns:1fr}}
.dt-box{background:#fff;border:1px solid var(--tbd);border-radius:var(--rr);padding:16px;box-shadow:var(--sh)}
.dt-box h4{margin:0 0 12px;font-size:13px;font-weight:700}
.t-tbl{width:100%;border-collapse:collapse;font-size:13px}
.t-tbl th,.t-tbl td{padding:8px 11px;text-align:left;border-bottom:1px solid var(--tbd)}
.t-tbl th{background:#f8faff;font-weight:600;font-size:11px;text-transform:uppercase;letter-spacing:.05em;color:var(--tm)}
.t-tbl tr:last-child td{border-bottom:none}.t-tbl tr:hover td{background:#f8faff}
.s-hero{text-align:center;padding:26px 0 18px}
.s-hero h3{font-size:19px;font-weight:700;margin-bottom:5px}
.s-hero p{color:var(--tm);font-size:13px;margin-bottom:18px}
.s-row{display:flex;max-width:600px;margin:0 auto 14px;gap:10px}
#search-input{flex:1;border:1.5px solid var(--tbd);border-radius:var(--rr);padding:11px 15px;font:14px var(--fn);transition:border-color .2s,box-shadow .2s}
#search-input:focus{outline:none;border-color:var(--tp);box-shadow:0 0 0 3px rgba(79,70,229,.12)}
.s-exs{display:flex;flex-wrap:wrap;justify-content:center;gap:7px;align-items:center;font-size:12px;color:var(--tm)}
.ex-btn{background:#fff;border:1px solid var(--tbd);border-radius:18px;padding:4px 11px;font:12px var(--fn);cursor:pointer;transition:all .15s}
.ex-btn:hover{border-color:var(--tp);color:var(--tp);background:#ede9fe}
.s-results{margin-top:22px}
.r-meta{display:flex;align-items:center;gap:9px;margin-bottom:12px;font-size:12px;flex-wrap:wrap}
.dt-badge{background:#ede9fe;color:var(--tp);border:1px solid #c4b5fd;border-radius:18px;padding:3px 9px;font:500 11px var(--fn)}
.r-count{color:var(--tm)}
.r-expl{color:var(--tt);background:#fefce8;border:1px solid #fde68a;border-radius:5px;padding:3px 9px;font-size:11px}
.r-list{display:flex;flex-direction:column;gap:7px}
.r-row{display:flex;align-items:center;background:#fff;border:1px solid var(--tbd);border-radius:var(--rr);padding:12px 16px;text-decoration:none;color:var(--tt);font-size:14px;transition:all .15s}
.r-row:hover{border-color:var(--tp);box-shadow:0 2px 10px rgba(79,70,229,.12);transform:translateX(3px);color:var(--tp)}
.r-name{font-weight:600;flex:1}.r-mod{color:var(--tm);font-size:11px;margin-right:10px}.r-arr{color:var(--tm);font-size:18px}
.s-empty{text-align:center;padding:48px;color:var(--tm);font-size:14px}
`;
  document.head.appendChild(Object.assign(document.createElement('style'), { textContent: css }));
})();

// ── Tronix AI Page ───────────────────────────────────────────────
frappe.pages["tronix-ai"].on_page_load = function (wrapper) {
  frappe.ui.make_app_page({ parent: wrapper, title: "Tronix AI", single_column: true });
  new TronixAI(wrapper);
};

class TronixAI {
  constructor(w) {
    this.w = w;
    this.history = [];
    this.analytics = null;
    this._render();
    this._bind();
    this._load_provider();
    this._load_analytics();
  }

  _render() {
    $(this.w).find(".layout-main-section").html(`
      <div class="tw">
        <div class="t-hdr">
          <div class="t-hdr-l">
            <div class="t-logo">🤖</div>
            <div class="t-title">
              <h1>Tronix AI</h1>
              <p>Intelligent ERP Assistant — powered by AI</p>
            </div>
          </div>
          <div class="t-pbadge">
            <span id="provider-badge">⏳ Loading…</span>
            <button class="t-sw" id="switch-provider">⚙️ Settings</button>
          </div>
        </div>

        <div class="t-tabs">
          <button class="t-tab active" data-tab="chat">💬 AI Assistant</button>
          <button class="t-tab" data-tab="analytics">📊 Data Insights</button>
          <button class="t-tab" data-tab="search">🔍 Smart Search</button>
        </div>

        <div class="t-panel active" id="panel-chat">
          <div class="chat-layout">
            <div class="chat-main">
              <div class="chat-msgs" id="chat-msgs">${this._welcome()}</div>
              <div class="chat-in">
                <textarea id="chat-input" rows="2" placeholder="Ask anything about your business data…"></textarea>
                <button id="chat-send" class="t-btn pri">
                  <span class="bt">Send ↵</span><span class="bl hidden">⏳</span>
                </button>
              </div>
              <div class="chat-ft">
                <small>Tronix AI reads your live ERPNext data for accurate answers.</small>
                <button id="chat-clear" class="t-lnk">Clear chat</button>
              </div>
            </div>
            <div class="t-help">
              <div class="h-title">💡 What can I ask?</div>
              ${this._help()}
            </div>
          </div>
        </div>

        <div class="t-panel" id="panel-analytics">
          <div class="a-hdr">
            <h3>📊 Live Business Dashboard</h3>
            <button id="refresh-a" class="t-btn sec">🔄 Refresh</button>
          </div>
          <div id="metrics-grid" class="metrics-grid">
            ${Array(8).fill('<div class="mc-sk"></div>').join('')}
          </div>
          <div class="ins-box">
            <div class="ins-hdr">
              <h4>🧠 AI Business Analysis</h4>
              <button id="gen-ins" class="t-btn pri">Generate Insights</button>
            </div>
            <div id="ins-out" class="ins-out hidden"></div>
          </div>
          <div class="data-tbls hidden" id="data-tbls">
            <div class="dt-box">
              <h4>🏆 Top Customers This Month</h4>
              <table class="t-tbl" id="tbl-cust"><thead><tr><th>Customer</th><th>Orders</th><th>Revenue</th></tr></thead><tbody></tbody></table>
            </div>
            <div class="dt-box">
              <h4>📦 Top Selling Items This Month</h4>
              <table class="t-tbl" id="tbl-items"><thead><tr><th>Item</th><th>Qty</th><th>Revenue</th></tr></thead><tbody></tbody></table>
            </div>
          </div>
        </div>

        <div class="t-panel" id="panel-search">
          <div class="s-hero">
            <h3>🔍 Smart Search</h3>
            <p>Describe what you're looking for — Tronix AI finds the right records.</p>
            <div class="s-row">
              <input type="text" id="search-input" placeholder="e.g. overdue invoices, open purchase orders, new customers…" />
              <button id="search-btn" class="t-btn pri"><span class="bt">Search</span><span class="bl hidden">⏳</span></button>
            </div>
            <div class="s-exs">
              <span>Try:</span>
              <button class="ex-btn" data-q="Overdue sales invoices">Overdue invoices</button>
              <button class="ex-btn" data-q="Open purchase orders">Open POs</button>
              <button class="ex-btn" data-q="New customers this month">New customers</button>
              <button class="ex-btn" data-q="Employees on leave today">On leave</button>
              <button class="ex-btn" data-q="Quotations not yet converted">Open quotations</button>
            </div>
          </div>
          <div id="s-results" class="s-results hidden">
            <div class="r-meta" id="r-meta"></div>
            <div id="r-list" class="r-list"></div>
          </div>
          <div id="s-empty" class="s-empty hidden"><p>🔍 No records found. Try rephrasing your query.</p></div>
        </div>
      </div>
    `);
  }

  _welcome() {
    return `<div class="c-welcome">
      <div class="c-wlogo">🤖</div>
      <h3>Hello! I'm Tronix AI</h3>
      <p>I have real-time access to your ERPNext data.<br>Ask me anything about your business.</p>
      <div class="qps">
        <button class="qp" data-p="How many sales orders do we have this month and what is the total value?">📈 Sales Orders</button>
        <button class="qp" data-p="What is the total value of unpaid sales invoices?">💰 Unpaid Invoices</button>
        <button class="qp" data-p="How many purchase orders are currently open?">🛒 Open POs</button>
        <button class="qp" data-p="What is our current stock value and how many items are low on stock?">📦 Inventory</button>
        <button class="qp" data-p="How many active employees do we have and who is on leave today?">👥 Employees</button>
        <button class="qp" data-p="Give me a complete business summary for this month with all key numbers">📋 Full Summary</button>
      </div>
    </div>`;
  }

  _help() {
    return [
      { t: "📈 Sales",      i: ["Sales orders this month?","Total open quotations","Overdue invoices","Top customers by revenue"] },
      { t: "🛒 Purchasing", i: ["Open purchase orders?","Unpaid supplier invoices","Pending deliveries"] },
      { t: "📦 Inventory",  i: ["Total stock value?","Low stock items","Top selling items"] },
      { t: "👥 HR",         i: ["Active employees?","Who joined this month?","Employees on leave today"] },
      { t: "💳 Payments",   i: ["Payments received this month","Payments made to suppliers","Outstanding receivables"] },
    ].map(s => `<div class="h-sec"><h5>${s.t}</h5>${s.i.map(i=>`<div class="h-item" data-q="${i}"><span class="h-dot"></span>${i}</div>`).join('')}</div>`).join('');
  }

  _bind() {
    const S = this;
    $(".t-tab").on("click", function () {
      $(".t-tab").removeClass("active"); $(".t-panel").removeClass("active");
      $(this).addClass("active"); $(`#panel-${$(this).data("tab")}`).addClass("active");
    });
    $("#chat-send").on("click", () => S._chat());
    $("#chat-input").on("keydown", e => { if (e.key==="Enter"&&!e.shiftKey){e.preventDefault();S._chat();} });
    $(document).on("click", ".qp", function () { $("#chat-input").val($(this).data("p")); S._chat(); });
    $(document).on("click", ".h-item", function () {
      $("#chat-input").val($(this).data("q"));
      $(".t-tab[data-tab='chat']").click();
      S._chat();
    });
    $("#chat-clear").on("click", () => { S.history=[]; $("#chat-msgs").html(S._welcome()); });
    $("#refresh-a").on("click", () => S._load_analytics());
    $("#gen-ins").on("click", () => S._gen_insights());
    $("#search-btn").on("click", () => S._search());
    $("#search-input").on("keydown", e => { if (e.key==="Enter") S._search(); });
    $(document).on("click", ".ex-btn", function () { $("#search-input").val($(this).data("q")); S._search(); });
    $("#switch-provider").on("click", () => frappe.set_route("Form", "Tronix AI Settings"));
  }

  async _load_provider() {
    try {
      const r = await frappe.call({ method: "tronix_ai.tronix_ai.api.main.get_active_provider" });
      $("#provider-badge").text(r.message.badge + " · " + r.message.model);
    } catch (e) {
      $("#provider-badge").text("⚙️ Configure in Settings");
    }
  }

  async _chat() {
    const inp = $("#chat-input");
    const msg = inp.val().trim();
    if (!msg) return;
    inp.val("");
    $(".c-welcome").remove();
    this._msg("user", msg);
    this._ld(true, "#chat-send");
    try {
      const r = await frappe.call({
        method: "tronix_ai.tronix_ai.api.main.chat",
        args: { message: msg, history: JSON.stringify(this.history) },
      });
      this.history.push({ role: "user", content: msg });
      this.history.push({ role: "assistant", content: r.message });
      this._msg("assistant", r.message);
    } catch (e) {
      this._msg("error", "⚠️ Error connecting to AI. Check your API key in <a href='/app/tronix-ai-settings'>Tronix AI Settings</a>.");
    } finally {
      this._ld(false, "#chat-send");
    }
  }

  _msg(role, text) {
    const av = role==="user"?"👤":role==="error"?"⚠️":"🤖";
    const cls = role==="user"?"usr":role==="error"?"err":"ai-msg";
    const $c = $("#chat-msgs");
    $c.append(`<div class="c-bubble ${cls}"><div class="c-av">${av}</div><div class="c-body">${this._fmt(text)}</div></div>`);
    $c.scrollTop($c[0].scrollHeight);
  }

  _fmt(t) {
    return t
      .replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;")
      .replace(/\*\*(.+?)\*\*/g,"<strong>$1</strong>")
      .replace(/\*(.+?)\*/g,"<em>$1</em>")
      .replace(/^#{1,3} (.+)$/gm,"<h4>$1</h4>")
      .replace(/^- (.+)$/gm,"<li>$1</li>")
      .replace(/^(\d+)\. (.+)$/gm,"<li>$2</li>")
      .replace(/\n/g,"<br>");
  }

  async _load_analytics() {
    $("#metrics-grid").html(Array(8).fill('<div class="mc-sk"></div>').join(''));
    $("#data-tbls").addClass("hidden");
    try {
      const r = await frappe.call({ method: "tronix_ai.tronix_ai.api.main.get_analytics_snapshot" });
      this.analytics = r.message;
      this._render_metrics(r.message);
      this._render_tables(r.message);
    } catch (e) {
      $("#metrics-grid").html('<p style="padding:20px;color:#64748b">Could not load data. Check user permissions.</p>');
    }
  }

  _render_metrics(d) {
    const cr = d.currency||"";
    const f = v => `${cr} ${parseFloat(v||0).toLocaleString('en',{minimumFractionDigits:0,maximumFractionDigits:0})}`;
    const n = v => parseInt(v||0).toLocaleString();
    const cards = [
      {icon:"📈",lbl:"Sales This Month",       val:f(d.sales_invoices?.this_month_value),  sub:`${n(d.sales_invoices?.this_month_count)} invoices`,          badge:null,                                                                                           col:"ind"},
      {icon:"📋",lbl:"Open Sales Orders",       val:n(d.sales_orders?.open_count),          sub:`Value: ${f(d.sales_orders?.open_value)}`,                    badge:d.sales_orders?.overdue_count>0?{t:`${d.sales_orders.overdue_count} overdue`,c:"b-alert"}:null,  col:"cya"},
      {icon:"💬",lbl:"Open Quotations",         val:n(d.quotations?.open_count),            sub:`${n(d.quotations?.this_month_count)} created this month`,    badge:null,                                                                                           col:"amb"},
      {icon:"💰",lbl:"Unpaid Receivables",      val:f(d.sales_invoices?.unpaid_value),      sub:`${n(d.sales_invoices?.unpaid_count)} invoices`,              badge:d.sales_invoices?.overdue_count>0?{t:`${d.sales_invoices.overdue_count} overdue`,c:"b-alert"}:null, col:"ros"},
      {icon:"🛒",lbl:"Open Purchase Orders",    val:n(d.purchase_orders?.open_count),       sub:`Value: ${f(d.purchase_orders?.open_value)}`,                 badge:null,                                                                                           col:"vio"},
      {icon:"📦",lbl:"Stock Value",             val:f(d.inventory?.stock_value),            sub:`${n(d.inventory?.total_stock_items)} items`,                 badge:d.inventory?.low_stock_items>0?{t:`${d.inventory.low_stock_items} low stock`,c:"b-warn"}:null,  col:"em"},
      {icon:"👥",lbl:"Active Employees",        val:n(d.employees?.active),                sub:`${n(d.employees?.joined_this_month)} joined this month`,      badge:d.employees?.on_leave_today>0?{t:`${d.employees.on_leave_today} on leave`,c:"b-warn"}:null,    col:"blu"},
      {icon:"💳",lbl:"Payments Received",       val:f(d.payments?.received_value),         sub:`${n(d.payments?.received_count)} payments this month`,        badge:null,                                                                                           col:"tea"},
    ];
    $("#metrics-grid").html(cards.map(c=>`
      <div class="mc ${c.col}">
        <div class="mc-top"><span class="mc-icon">${c.icon}</span>${c.badge?`<span class="mc-badge ${c.badge.c}">${c.badge.t}</span>`:''}</div>
        <div class="mc-val">${c.val}</div>
        <div class="mc-lbl">${c.lbl}</div>
        <div class="mc-sub">${c.sub}</div>
      </div>`).join(''));
  }

  _render_tables(d) {
    if (d.top_customers?.length) {
      $("#tbl-cust tbody").html(d.top_customers.map(c=>`<tr><td>${frappe.utils.escape_html(c.name)}</td><td>${c.orders}</td><td>${d.currency} ${parseFloat(c.revenue).toLocaleString('en',{minimumFractionDigits:0})}</td></tr>`).join(''));
    }
    if (d.top_items?.length) {
      $("#tbl-items tbody").html(d.top_items.map(i=>`<tr><td>${frappe.utils.escape_html(i.name)}</td><td>${parseFloat(i.qty).toFixed(0)}</td><td>${d.currency} ${parseFloat(i.amount).toLocaleString('en',{minimumFractionDigits:0})}</td></tr>`).join(''));
    }
    if (d.top_customers?.length||d.top_items?.length) $("#data-tbls").removeClass("hidden");
  }

  async _gen_insights() {
    if (!this.analytics) { frappe.msgprint("Wait for analytics to load first."); return; }
    const btn = $("#gen-ins");
    btn.text("Analyzing…").prop("disabled", true);
    $("#ins-out").removeClass("hidden").html('<div class="ins-loading">🧠 Tronix AI is analyzing your live business data…</div>');
    try {
      const r = await frappe.call({
        method: "tronix_ai.tronix_ai.api.main.analyze_data",
        args: { context: JSON.stringify(this.analytics, null, 2) },
      });
      $("#ins-out").html(`<div>${this._fmt(r.message)}</div>`);
    } catch (e) {
      $("#ins-out").html('<p style="color:red">Could not generate insights. Try again.</p>');
    } finally {
      btn.text("Generate Insights").prop("disabled", false);
    }
  }

  async _search() {
    const q = $("#search-input").val().trim();
    if (!q) return;
    $("#s-results,#s-empty").addClass("hidden");
    this._ld(true, "#search-btn");
    try {
      const r = await frappe.call({
        method: "tronix_ai.tronix_ai.api.main.smart_search",
        args: { query: q },
      });
      const d = r.message;
      if (!d.results?.length) { $("#s-empty").removeClass("hidden"); return; }
      $("#r-meta").html(`<span class="dt-badge">${d.doctype}</span><span class="r-count">${d.total} record(s) found</span>${d.explanation?`<span class="r-expl">💡 ${frappe.utils.escape_html(d.explanation)}</span>`:''}`);
      $("#r-list").html(d.results.map(rec=>`
        <a class="r-row" href="${frappe.utils.get_form_link(d.doctype,rec.name)}" target="_blank">
          <span class="r-name">${frappe.utils.escape_html(rec.name)}</span>
          <span class="r-mod">${frappe.datetime.str_to_user(rec.modified)}</span>
          <span class="r-arr">›</span>
        </a>`).join(''));
      $("#s-results").removeClass("hidden");
    } catch (e) {
      frappe.msgprint("Search failed. Please try again.");
    } finally {
      this._ld(false, "#search-btn");
    }
  }

  _ld(on, sel) {
    const $b = $(sel);
    $b.prop("disabled", on);
    $b.find(".bt").toggleClass("hidden", on);
    $b.find(".bl").toggleClass("hidden", !on);
  }
}
