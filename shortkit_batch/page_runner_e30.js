// 화면 실행기: 허브 키트 작업공간 화면(192.168.10.29:8104)에 넣어 두면, userdata shortkit/queue/ 에 올라온
// <이름>_api.json 을 차례로 화면에서 실행한다(화면 client_id 로 queuePrompt → 진행이 화면에 보임).
// - 작업공간 대기열이 비어 있을 때만 하나씩 보낸다(공용 GPU 에 한 편씩).
// - 보낸 뒤 <이름>_submitted.json({prompt_id, number, node_errors} 또는 {error})을 같은 폴더에 남긴다 → 내 PC 의 gen_driver.py 가 읽음.
// - 화면에는 키트 화면용 워크플로우(workflows/shorts_kit.json)를 열고 노드 10·11·474 값을 넣어 무엇을 돌리는지 보이게 한다.
//   보내는 값은 API 판(허브용 사본, direction=ltr) 그대로(화면 위젯이 허브에서 밀려 보이는 CreateVideo 때문).
// - 페이지를 새로 고치면 멈춘다 → 다시 넣는다. 멈추기: clearInterval(window.__kitRunner.timer)
// - 12-21 StatUpAI 홍보 보완본 29편(page_runner_e30.js): e 로 시작하는 이름만, 마감 없음. 경량판 API(shorts_kit_api_hub_lite.json)를 gen_driver 가 올림. 화면에는 표시용 shorts_kit.json.
(() => {
  if (window.__kitRunner) clearInterval(window.__kitRunner.timer);
  const Q = 'shortkit/queue/';
  // 12-11 30편판: 이름이 q 로 시작하는 것만 보냄(옛 s 판 대기 파일을 건드리지 않음). 마감은 없음(필요하면 이 줄의 UNTIL 에 시각을 넣음).
  const PREFIX = 'e', UNTIL = Infinity, MARGIN = 15 * 60 * 1000;
  const ud = p => fetch('/api/userdata/' + encodeURIComponent(p));
  const put = (p, obj) => fetch('/api/userdata/' + encodeURIComponent(p) + '?overwrite=true',
    { method: 'POST', body: JSON.stringify(obj) });
  const st = { busy: false, sent: [], log: [], ticks: 0 };
  const note = s => { st.log.push(new Date().toISOString() + ' ' + s); if (st.log.length > 200) st.log.shift(); };
  async function submit(n) {
    const api = await ud(Q + n + '_api.json').then(r => r.json());
    try {
      const wfFile = await ud('workflows/shorts_kit.json').then(r => r.json());
      await app.loadGraphData(wfFile, true, true, 'shorts_kit_' + n);
      for (const id of [10, 11, 474]) {
        const node = app.graph.getNodeById(id);
        const w = node && node.widgets && node.widgets.find(w => w.name === 'value');
        if (w && api[String(id)]) w.value = api[String(id)].inputs.value;
      }
      const n62 = app.graph.getNodeById(62);
      const cw = n62 && n62.widgets && n62.widgets.find(w => w.name === 'codec');
      if (cw && api['62']) cw.value = api['62'].inputs.codec;
      app.graph.setDirtyCanvas(true, true);
    } catch (e) { note(n + ' 화면 표시 실패(보내기는 계속): ' + e); }
    let res;
    try {
      res = await app.api.queuePrompt(0, { output: api, workflow: app.graph.serialize() });
    } catch (e) {
      res = { error: String(e && (e.message || e)), detail: e && e.response ? e.response : null };
    }
    await put(Q + n + '_submitted.json', Object.assign({ name: n, at: new Date().toISOString() }, res));
    st.sent.push(n);
    note(n + ' 보냄 ' + JSON.stringify(res).slice(0, 300));
  }
  async function tick() {
    if (st.busy) return;
    st.busy = true; st.ticks++;
    try {
      if (Date.now() >= UNTIL) { clearInterval(st.timer); note('마감, 실행기 멈춤'); return; }
      if (Date.now() + MARGIN > UNTIL) return;
      const q = await fetch('/api/queue').then(r => r.json());
      // 허브 게이트웨이의 작은 작업(client_id 'gw-…', 노드 2개)은 세지 않는다(12-08: 이것 때문에 제출이 계속 밀림)
      const real = x => !(x[3] && String(x[3].client_id || '').startsWith('gw-'));
      if (q.queue_running.filter(real).length + q.queue_pending.filter(real).length > 0) return;
      const list = await fetch('/api/userdata?dir=' + encodeURIComponent('shortkit/queue')).then(r => r.ok ? r.json() : []);
      const names = list.filter(f => f.startsWith(PREFIX) && f.endsWith('_api.json')).map(f => f.slice(0, -'_api.json'.length)).sort();
      const next = names.find(n => !list.includes(n + '_submitted.json'));
      if (next) await submit(next);
    } catch (e) { note('오류 ' + e); } finally { st.busy = false; }
  }
  st.timer = setInterval(tick, 20000);
  window.__kitRunner = st;
  tick();
  return '화면 실행기 시작';
})();
