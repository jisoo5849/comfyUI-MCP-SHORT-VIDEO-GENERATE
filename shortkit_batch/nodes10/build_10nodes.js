// 12-14 사용자 요청 "COMFYUI 노드 10개로 줄여줘": 화면용 shorts_kit.json 의 최상위 노드 145개를
// 서브그래프 2개로 묶어 최상위 10개로 만든다. 노드를 지우지 않고 묶기만 한다(꺼 둔 도구·안내 노트도 안으로).
// 허브 ComfyUI 화면(프론트엔드 1.55.18)의 새 탭에서 실행한다. GPU 를 쓰지 않는다(대기열에 올리지 않음).
// 확인: 묶기 전후 graphToPrompt() 결과를 노드 번호와 무관하게 비교(같은 노드·같은 값·같은 연결이면 같은 서명).
// 결과는 userdata workflows/shorts_kit_10nodes.json(원본 화질)·shorts_kit_10nodes_lite.json(경량판) 에 저장.
async function build10(opts = { noGroups: true }) {
  const SRC = 'workflows/shorts_kit.json';
  const ud = p => fetch('/api/userdata/' + encodeURIComponent(p));
  const put = (p, obj) => fetch('/api/userdata/' + encodeURIComponent(p) + '?overwrite=true', { method: 'POST', body: JSON.stringify(obj) });
  const h = s => { let a = 0xdeadbeef, b = 0x41c6ce57; for (let i = 0; i < s.length; i++) { const c = s.charCodeAt(i); a = Math.imul(a ^ c, 2654435761); b = Math.imul(b ^ c, 1597334677); } a = Math.imul(a ^ (a >>> 16), 2246822507) ^ Math.imul(b ^ (b >>> 13), 3266489909); b = Math.imul(b ^ (b >>> 16), 2246822507) ^ Math.imul(a ^ (a >>> 13), 3266489909); return (4294967296 * (2097151 & b) + (a >>> 0)).toString(36); };
  // 번호와 무관한 서명: class_type + 입력값(연결이면 연결된 노드의 서명·출력 번호)
  function sigs(out) {
    const memo = {};
    const sig = id => {
      if (memo[id]) return memo[id];
      const n = out[id]; const ins = {};
      for (const k of Object.keys(n.inputs).sort()) {
        const v = n.inputs[k];
        ins[k] = (Array.isArray(v) && v.length === 2 && typeof v[1] === 'number' && out[String(v[0])]) ? ['@', sig(String(v[0])), v[1]] : v;
      }
      return (memo[id] = h(n.class_type + JSON.stringify(ins)));
    };
    return Object.keys(out).map(sig).sort();
  }
  function cmp(a, b) {
    const ca = {}, cb = {}; a.forEach(x => ca[x] = (ca[x] || 0) + 1); b.forEach(x => cb[x] = (cb[x] || 0) + 1);
    let onlyA = 0, onlyB = 0; for (const k in ca) onlyA += Math.max(0, ca[k] - (cb[k] || 0)); for (const k in cb) onlyB += Math.max(0, cb[k] - (ca[k] || 0));
    return { a: a.length, b: b.length, onlyA, onlyB, same: onlyA === 0 && onlyB === 0 };
  }
  const src = await ud(SRC).then(r => r.json());
  await app.loadGraphData(structuredClone(src), true, true, 'shorts_kit_10nodes');
  const g = app.graph;
  const p0 = await app.graphToPrompt(); const s0 = sigs(p0.output);
  const byId = id => g.getNodeById(String(id)) || g.getNodeById(Number(id));
  const KEEP = [10, 11, 12, 13, 14, 15, 474, 414];
  const SOUND_IDS = [41, 50, 51, 52, 53, 54, 55, 56, 57, 58, 60, 61, 62, 63, 391, 392, 475, 476, 477, 478, 402];
  const all = g.nodes.slice();
  const sound = all.filter(n => SOUND_IDS.includes(Number(n.id)));
  const cut = all.filter(n => !KEEP.includes(Number(n.id)) && !SOUND_IDS.includes(Number(n.id)));
  const groupsOf = titles => g.groups.filter(gr => titles.some(t => gr.title.startsWith(t)));
  const cutGroups = groupsOf(['[2열]', '[2.5열]', '[대사 길이 재기]', '[1열_STEP 0]']);
  const soundGroups = groupsOf(['[3열]']);
  const report = { keep_found: KEEP.filter(i => byId(i)).length, before_top: all.length, cut: cut.length, sound: sound.length };
  // 1) 소리·저장 묶음 → 2) 컷 묶음 (그룹도 함께 옮겨 안쪽에서 열 구분이 남게)
  if (report.keep_found !== KEEP.length) { report.saved = false; report.stop = "보존 노드를 못 찾음"; return report; }
  let r1, r2;
  try { r1 = g.convertToSubgraph(new Set([...sound, ...(opts.noGroups ? [] : soundGroups)])); }
  catch (e) { r1 = g.convertToSubgraph(new Set(sound)); report.sound_groups = '그룹 없이 묶음: ' + e; }
  try { r2 = g.convertToSubgraph(new Set([...cut, ...(opts.noGroups ? [] : cutGroups)])); }
  catch (e) { r2 = g.convertToSubgraph(new Set(cut)); report.cut_groups = '그룹 없이 묶음: ' + e; }
  const sNode = r1.node, cNode = r2.node;
  r1.subgraph.name = '배경음 만들기 · 대사와 섞기 · 저장(mp4·목소리·배경음)';
  r2.subgraph.name = '컷 24개 만들기 · 켜진 컷만 이어 붙이기';
  sNode.title = '[3] 배경음 · 소리 섞기 · 저장 (더블클릭하면 안쪽)';
  cNode.title = '[2] 컷 24개 만들고 이어 붙이기 (더블클릭하면 안쪽)';
  // 남은 최상위 그룹 정리: 1열 입력 그룹만 남겨 입력 노드에 맞춤
  for (const gr of g.groups.slice()) if (!gr.title.startsWith('[1열]')) g.remove(gr);
  const pos = { 414: [0, -420], 10: [0, -40], 11: [0, 650], 12: [0, 850], 13: [0, 1010], 14: [0, 1230], 15: [0, 1390], 474: [0, 1520] };
  for (const [id, p] of Object.entries(pos)) { const n = byId(Number(id)); if (n) n.pos = p; }
  byId(414).title = '[0] 켜진 컷 / 꺼진 컷 (컷 목록에서 자동 계산)';
  cNode.pos = [1000, -40]; sNode.pos = [1600, -40];
  const gr1 = g.groups.find(gr => gr.title.startsWith('[1열]'));
  if (gr1) { gr1.title = '[1] 입력: 컷 목록·화풍·배경음 설명·목소리·저장 이름'; gr1.pos = [-20, -120]; gr1.size = [940, 1760]; }
  g.setDirtyCanvas(true, true);
  const p1 = await app.graphToPrompt(); const s1 = sigs(p1.output);
  report.top_after = g.nodes.length;
  report.top_titles = g.nodes.map(n => n.id + ' ' + (n.title || n.type));
  report.prompt_compare = cmp(s0, s1);
  report.keep_ids_in_prompt = [10, 11, 474].map(i => !!p1.output[String(i)]);
  const full = app.graph.serialize();
  if (!report.prompt_compare.same || report.top_after !== 10) { report.saved = false; window.__n10 = { full, p0, p1 }; return report; }
  await put('workflows/shorts_kit_10nodes.json', full);
  // 경량판: 컷 블록 정의 안의 Qwen 첫 장면 노드(330) 4스텝 켜기(24컷 공통 정의라 한 번에)
  const lite = structuredClone(full);
  let flips = 0;
  for (const sg of lite.definitions.subgraphs) for (const n of sg.nodes) {
    if (Number(n.id) === 330 && Array.isArray(n.widgets_values) && n.widgets_values[3] === false) { n.widgets_values[3] = true; flips++; }
    if (n.type === 'PrimitiveBoolean' && n.title === 'Enable 4 Steps LoRA?' && n.widgets_values && n.widgets_values[0] === false) { n.widgets_values[0] = true; flips++; }
  }
  await app.loadGraphData(structuredClone(lite), true, true, 'shorts_kit_10nodes_lite');
  const p2 = await app.graphToPrompt(); const s2 = sigs(p2.output);
  // 기대: 원본 프롬프트에서 Qwen 4스텝 스위치 24개만 True 로 바꾼 것과 같음
  const exp = structuredClone(p0.output); let nb = 0;
  for (const k in exp) if (exp[k].class_type === 'PrimitiveBoolean' && (exp[k]._meta || {}).title === 'Enable 4 Steps LoRA?') { exp[k].inputs.value = true; nb++; }
  report.lite = { flips, switches_in_prompt: nb, compare: cmp(sigs(exp), s2), top: app.graph.nodes.length };
  if (report.lite.compare.same && nb === 24) { await put('workflows/shorts_kit_10nodes_lite.json', lite); report.saved = true; }
  else { report.saved = 'full만'; window.__n10 = { full, lite, p0, p2 }; }
  return report;
}
