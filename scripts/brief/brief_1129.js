// 一周简报（4 页）。数据截至见 CUTOFF（评测机快照）。基于 brief_1127.js，照计划 v22 下半第四部分对"第一部分"的四处改 +
// 并入卡 25、卡 9b 判定：重排按两种子均值 77（93/61）报、归"没到"；找同款按上半 1.3 第 4 点三句话、不与同类数直接相减；
// 电池时钟 96 标"训了一次"；T 块并入卡 9b 三任务合训 85、找同款并入卡 25（同桌换参照物）46。归类改回"超过 1、持平 3、没到 5"。
const pptxgen = require('/opt/npm-tools/node_modules/pptxgenjs');
const { applyTheme } = require('/root/.claude/skills/synced/9701b851-5d17-4514-adcc-8bed2fe5a792_f563679b-85d8-4e38-bf0a-ca2eb5fae4cd/pptx/scripts/apply_theme.js');

const OUT = process.argv[2] || 'brief.pptx';
const CUTOFF = process.argv[3] || '11-29 08:30';
const FONT = 'Microsoft YaHei';

const THEME = {
  name: 'MemBrief',
  headFontFace: FONT,
  bodyFontFace: FONT,
  colors: {
    dk1: '1B2A34', lt1: 'FFFFFF', dk2: '2F4858', lt2: 'EEF2F4',
    accent1: '1F7A8C', accent2: 'E07A1F', accent3: '2E7D4F', accent4: '6B7785',
    accent5: 'B23A2E', accent6: '7B5EA7', hlink: '1F7A8C', folHlink: '6B4E71',
  },
};
const H = THEME.colors;
const MUTED = '5B6B77';
const GRID = 'D5DCE1';

const pres = new pptxgen();
pres.layout = 'LAYOUT_WIDE';
pres.theme = { headFontFace: FONT, bodyFontFace: FONT };
pres.title = '一周简报：打榜进度';
const C = pres.SchemeColor;

pres.defineSlideMaster({
  title: 'CONTENT',
  background: { color: H.lt1 },
  margin: [0.4, 0.5, 0.4, 0.5],
  objects: [
    { placeholder: { options: { name: 'title', type: 'title', x: 0.5, y: 0.32, w: 12.33, h: 0.78,
        fontFace: FONT, fontSize: 30, bold: true, color: C.text1, align: 'left', valign: 'middle', margin: 0 },
      text: '' } },
  ],
});

const T = (text, o = {}) => ({ text, options: { fontFace: FONT, ...o } });

function keyPoints(slide, x, y, w, items, opt = {}) {
  const size = opt.fontSize || 14;
  const gap = opt.gap || 0.18;
  const heights = opt.heights;
  let cy = y;
  const start = opt.start || 1;
  items.forEach((txt, j) => {
    const i = j + start - 1;
    const h = heights[j];
    slide.addShape(pres.shapes.OVAL, { x, y: cy + 0.04, w: 0.32, h: 0.32, fill: { color: C.accent1 }, line: { color: C.accent1 },
      objectName: `kp-dot-${i + 1}` });
    slide.addText(String(i + 1), { x, y: cy + 0.04, w: 0.32, h: 0.32, fontFace: FONT, fontSize: 12, bold: true,
      color: C.background1, align: 'center', valign: 'middle', margin: 0, isTextBox: true, objectName: `kp-num-${i + 1}` });
    slide.addText(txt, { x: x + 0.45, y: cy, w: w - 0.45, h, fontFace: FONT, fontSize: size, color: C.text1,
      align: 'left', valign: 'top', margin: 0, lineSpacingMultiple: 1.15, isTextBox: true, objectName: `kp-text-${i + 1}` });
    cy += h + gap;
  });
  return cy;
}

function panel(slide, x, y, w, h, name) {
  slide.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h, rectRadius: 0.08, fill: { color: C.background2 },
    line: { color: C.background2 }, objectName: name });
}

const hdr = (text, o = {}) => ({ text, options: { bold: true, color: C.background1, fill: { color: C.text2 }, fontFace: FONT,
  fontSize: 11, valign: 'middle', align: 'center', ...o } });
const cell = (text, o = {}) => ({ text, options: { fontFace: FONT, fontSize: 12, color: C.text1, valign: 'middle', ...o } });

// ====================== 第 1 页 ======================
{
  const s = pres.addSlide({ masterName: 'CONTENT' });
  s.addText('打榜现状：1 个超过、3 个持平、5 个没到', { placeholder: 'title' });

  const tag = (label) => {
    const map = {
      '超过': { fill: H.accent3, color: 'FFFFFF' },
      '持平': { fill: H.accent1, color: 'FFFFFF' },
      '没到，接近': { fill: 'F3D9B1', color: H.dk1 },
      '没到': { fill: 'F2D4D0', color: H.dk1 },
    }[label];
    return { text: label, options: { fontFace: FONT, fontSize: 12, bold: true, align: 'center', valign: 'middle',
      color: map.color, fill: { color: map.fill } } };
  };
  const group = (text) => [{ text, options: { colspan: 6, fontFace: FONT, fontSize: 12, bold: true, color: C.accent1,
    fill: { color: C.background2 }, valign: 'middle', margin: [0, 0, 0, 0.08] } }];
  const row = (task, sota, ours, ver, diff, cls) => [
    cell(task, { bold: true }), cell(sota, { align: 'center' }), cell(ours, { align: 'center', bold: true }),
    cell(ver, { fontSize: 10.5 }), cell(diff, { align: 'center' }), tag(cls)];

  const rows = [
    [hdr('任务'), hdr('纯 WAM 最高\n（各家论文自报）'), hdr('我们最好\n（官方 100 个场景，评一遍）'), hdr('用的版本'),
     hdr('差'), hdr('归类\n（差 3 分以内算持平）')],
    group('记“自己做过的事”'),
    row('放回', '100', '100', '三帧、身体记录都是 100', '0', '持平'),
    row('交换', '100', '100', '身体记录（三帧 56）', '0', '持平'),
    row('盖方块', '98', '99', '身体记录（三帧 72）', '+1', '持平'),
    row('试电池', '48', '96', '时钟（训了一次；三帧 = 身体记录 91，无历史 54）', '+48', '超过'),
    row('重排', '100', '77', '身体记录 + 及时写入 + 按下前加权（两种子均值 93 / 61，训了一次）', '-23', '没到'),
    row('排序', '100', '91', '身体记录 + 及时写入（训了一次；三帧 77，身体记录 65）', '-9', '没到'),
    group('记“只见过一次的画面细节”'),
    row('T 块', '94–97', '85', '放回 + 交换 + T 块三任务合训（训了一次；三帧 51，身体记录 49）', '-9 至 -12', '没到'),
    row('找同款', '27–28', '46–49', '同桌换参照物 / 800 个生成场景，训 10 轮（只用 50 条官方示范时 16，见第 4 页）', '见说明', '没到'),
    group('两样都要'),
    row('按按钮', '87', '26', '身体记录（快写入版）', '-61', '没到'),
  ];
  const colW = [0.85, 1.2, 1.45, 3.0, 1.25, 1.2];
  const rowH = [0.62, 0.3, 0.38, 0.38, 0.38, 0.5, 0.62, 0.5, 0.3, 0.62, 0.62, 0.3, 0.38];
  s.addTable(rows, { x: 0.5, y: 1.3, w: colW.reduce((a, b) => a + b, 0), colW, rowH,
    border: { type: 'solid', pt: 0.75, color: GRID }, fontFace: FONT, objectName: 'leaderboard-table' });

  const px = 9.75, pw = 3.08, py = 1.3, ph = 5.45;
  panel(s, px, py, pw, ph, 'kp-panel');
  s.addText('要点', { x: px + 0.25, y: py + 0.18, w: 2, h: 0.35, fontFace: FONT, fontSize: 15, bold: true, color: C.accent1,
    margin: 0, isTextBox: true, objectName: 'kp-head' });
  keyPoints(s, px + 0.25, py + 0.55, pw - 0.45, [
    '记“自己做过的事”的六个任务，四个到同类最好；重排换种子均值 77（93 / 61，差 23）、排序写早到 91（差 9），都训了一次。',
    'T 块本周跳动最大：三任务合训到 85（原 49–51），离同类最好 9–12 分。',
    '找同款堵“背桌面”近路到 46–49（原 15–16），但是生成场景，不和 27–28 直接比；试电池 96 靠短记忆、一次训练。',
  ], { fontSize: 12, heights: [1.3, 0.85, 1.25], gap: 0.16 });
  s.addText(`数据截至 ${CUTOFF}。卡 36（T 块再加“放开加权”）评测中，约 09:00 出。`,
    { x: px + 0.25, y: py + ph - 0.78, w: pw - 0.45, h: 0.68, fontFace: FONT, fontSize: 10,
      color: MUTED, margin: 0, isTextBox: true, lineSpacingMultiple: 1.1, objectName: 'cutoff' });
}

// ====================== 第 2 页 ======================
{
  const s = pres.addSlide({ masterName: 'CONTENT' });
  s.addText('缺陷和观察：模型只读最便宜的那条线索', { placeholder: 'title' });

  const labels = ['0', '64', '256', '1024'];
  const common = {
    x: 0.5, y: 1.3, w: 5.3, h: 3.6,
    showTitle: true, title: '交换任务：中途停顿后的成功数（满分 50）', titleFontFace: FONT, titleFontSize: 13, titleColor: H.dk1,
    showLegend: true, legendPos: 'b', legendFontFace: FONT, legendFontSize: 11, legendColor: H.dk1,
    catAxisTitle: '中途停顿的帧数', showCatAxisTitle: true, catAxisTitleFontFace: FONT, catAxisTitleFontSize: 11,
    catAxisTitleColor: MUTED, catAxisLabelFontFace: FONT, catAxisLabelFontSize: 11, catAxisLabelColor: MUTED,
    valAxisMinVal: -10, valAxisMaxVal: 60, valAxisMajorUnit: 10, valAxisHidden: true,
    valGridLine: { style: 'none' }, catGridLine: { style: 'none' },
    showValue: true, dataLabelFontFace: FONT, dataLabelFontSize: 12, dataLabelColor: H.dk1, dataLabelFormatCode: '0',
    displayBlanksAs: 'gap', objectName: 'pause-chart',
  };
  s.addChart([
    { type: pres.charts.LINE, data: [{ name: '按时间记', labels, values: [50, 50, 7, 7] }],
      options: { chartColors: [H.accent2], lineSize: 3, lineDataSymbol: 'circle', lineDataSymbolSize: 9, dataLabelPosition: 'b' } },
    { type: pres.charts.LINE, data: [{ name: '按身体事件记（256 帧未测）', labels, values: [50, 50, null, 50] }],
      options: { chartColors: [H.accent1], lineSize: 3, lineDataSymbol: 'diamond', lineDataSymbolSize: 10, dataLabelPosition: 't' } },
  ], common);

  const rows = [
    [hdr('模型（任务）'), hdr('测试时改了什么'), hdr('结果'), hdr('说明')],
    [cell('按时间记（交换）', { bold: true }), cell('时间戳拨快 1.5 倍、拨慢一半、抹成同一个值；或整段关掉'),
     cell('都是 0/50', { align: 'center' }), cell('在读时间戳，离了它不行')],
    [cell('按时间记（交换）', { bold: true }), cell('历史里的身体读数换成当前的，时间戳不动'),
     cell('50/50', { align: 'center' }), cell('不读内容')],
    [cell('身体记录（交换）', { bold: true }), cell('关掉记录；只留最近 8 条'),
     cell('0/50；0/50', { align: 'center' }), cell('在读记录')],
    [cell('三帧（试电池）', { bold: true }), cell('遮首帧；遮两张近帧（不遮时 45/50）'),
     cell('45/50；14/50', { align: 'center' }), cell('读的是近帧')],
    [cell('身体记录（找同款）', { bold: true }), cell('同桌配齐所有目标，堵掉“背桌面”的近路'),
     cell('15 → 46', { align: 'center' }), cell('被逼着看首帧（判有帮助）')],
  ];
  const colW = [1.78, 2.35, 1.35, 1.3];
  s.addText('测试时改掉一条线索，看行为变不变（交换不改时 50/50）', { x: 6.05, y: 1.3, w: 6.78, h: 0.35, fontFace: FONT,
    fontSize: 13, bold: true, color: C.text1, margin: 0, isTextBox: true, objectName: 'intervention-head' });
  s.addTable(rows, { x: 6.05, y: 1.68, w: 6.78, colW, rowH: [0.4, 0.75, 0.55, 0.5, 0.62, 0.6],
    border: { type: 'solid', pt: 0.75, color: GRID }, fontFace: FONT, objectName: 'intervention-table' });

  panel(s, 0.5, 5.4, 12.33, 1.45, 'kp-panel');
  const kx = [0.75, 6.85];
  const kp = [
    '给钟读钟，给记录读记录，找同款上背训练场景：模型只读训练里最便宜的那条线索，并且完全依赖它。',
    '两种修法都对症：按身体事件记（停顿不垮、学得快，10 轮 78 对 43）；把“背桌面”的近路堵死，找同款就去看首帧（15 → 46）。',
  ];
  kp.forEach((t, i) => keyPoints(s, kx[i], 5.6, 5.75, [t], { fontSize: 13, heights: [1.15], start: i + 1 }));
}

// ====================== 第 3 页 ======================
{
  const s = pres.addSlide({ masterName: 'CONTENT' });
  s.addText('设计和结果：对上病灶，分数才动', { placeholder: 'title' });

  const labels = ['三帧', '加身体记录', '再把记录写早', '再加按下前加权'];
  s.addChart(pres.charts.BAR, [
    { name: '成功', labels, values: [29, 62, 47, 93] },
    { name: '重复按', labels, values: [34, 18, 27, 0] },
    { name: '漏按', labels, values: [33, 17, 15, 4] },
    { name: '其他（挪错块、按早了）', labels, values: [4, 3, 11, 3] },
  ], {
    x: 0.5, y: 1.3, w: 6.6, h: 5.6, barDir: 'bar', barGrouping: 'stacked', barGapWidthPct: 55,
    catAxisOrientation: 'maxMin',
    chartColors: [H.accent3, H.accent5, H.accent6, H.accent4],
    showTitle: true, title: '重排：100 个回合的结局（种子 17；换种子均值 77）', titleFontFace: FONT, titleFontSize: 13, titleColor: H.dk1,
    showLegend: true, legendPos: 'b', legendFontFace: FONT, legendFontSize: 11, legendColor: H.dk1,
    catAxisLabelFontFace: FONT, catAxisLabelFontSize: 12, catAxisLabelColor: H.dk1,
    valAxisHidden: true, valAxisMinVal: 0, valAxisMaxVal: 100, valGridLine: { style: 'none' }, catGridLine: { style: 'none' },
    showValue: true, dataLabelPosition: 'ctr', dataLabelFontFace: FONT, dataLabelFontSize: 12, dataLabelFontBold: true,
    dataLabelColor: 'FFFFFF', dataLabelFormatCode: '0;;;', objectName: 'rearrange-chart',
  });

  s.addText('本周三处“对上病灶、分数才动”（成功数，满分 100；都训了一次）', { x: 7.3, y: 1.3, w: 5.55, h: 0.35, fontFace: FONT,
    fontSize: 13, bold: true, color: C.text1, margin: 0, isTextBox: true, objectName: 'wins-head' });
  const rows = [
    [hdr('任务'), hdr('病灶'), hdr('对症的设计'), hdr('前 → 后'), hdr('判定')],
    [cell('重排', { bold: true, fontSize: 11 }), cell('漏按 + 重复按', { fontSize: 10.5 }), cell('记录 + 写早 + 按下前加权', { fontSize: 10.5 }),
     cell('29 → 93', { align: 'center', bold: true, fontSize: 11 }), cell('记录有帮助', { fontSize: 10, color: H.accent3 })],
    [cell('T 块', { bold: true, fontSize: 11 }), cell('第二块该放哪，只首帧见过', { fontSize: 10.5 }), cell('和放回、交换三任务合训', { fontSize: 10.5 }),
     cell('49 → 85', { align: 'center', bold: true, fontSize: 11 }), cell('合训有帮助', { fontSize: 10, color: H.accent3 })],
    [cell('找同款', { bold: true, fontSize: 11 }), cell('背桌面，不看首帧', { fontSize: 10.5 }), cell('同桌配齐目标，堵近路', { fontSize: 10.5 }),
     cell('15 → 46', { align: 'center', bold: true, fontSize: 11 }), cell('堵近路有帮助', { fontSize: 10, color: H.accent3 })],
  ];
  s.addTable(rows, { x: 7.3, y: 1.72, w: 5.55, colW: [0.78, 1.5, 1.6, 0.85, 0.82], rowH: [0.72, 0.6, 0.6, 0.6],
    border: { type: 'solid', pt: 0.75, color: GRID }, fontFace: FONT, objectName: 'wins-table' });

  panel(s, 7.3, 4.25, 5.55, 2.6, 'kp-panel');
  keyPoints(s, 7.5, 4.4, 5.2, [
    '重排：身体记录把“按没按过、搬到第几步”的错减半（29 → 62）；再把记录写早、再把“按下去之前那一小段”加权，漏按 15 → 4、重复按 27 → 0，成功 93（换种子均值 77）。',
    'T 块、找同款：各自对上自己的病灶——T 块合训借到放回 / 交换的监督，找同款被逼着看首帧。三处都有判定词。',
    '这些都只训了一次、评了一遍；重排里记忆占多少、靠“按”练得足占多少，两格对照 11-28 出数。',
  ], { fontSize: 11, heights: [1.1, 0.72, 0.6], gap: 0.12 });
}

// ====================== 第 4 页 ======================
{
  const s = pres.addSlide({ masterName: 'CONTENT' });
  s.addText('没到的五个任务：试过什么、卡在哪、下一步', { placeholder: 'title' });

  const c = (t, o = {}) => cell(t, { fontSize: 11, valign: 'middle', ...o });
  const rows = [
    [hdr('任务（差）'), hdr('已失败（原因）'), hdr('有希望 / 快成了'), hdr('还没评'), hdr('下一步')],
    [c('重排（-23）', { bold: true }), c('只把记录写早：33 对 62；换种子 61（种子 17 是 93），均值 77'),
     c('快成了：加按下前加权，种子 17 到 93', { color: H.accent3, bold: true }),
     c('记忆占多少的两格对照；写早换种子还成不成立'), c('先查种子 18 为何“加权没起作用”（漏 17、重按 22）')],
    [c('排序（-9）', { bold: true }), c('身体记录 65，低于三帧 77，差距区间含 0'),
     c('快成了：身体记录 + 及时写入 91 对 65，判“有帮助”；前两位 43/45', { color: H.accent3, bold: true }),
     c('训练时随机丢记录的版本'), c('及时写入已把前两位修好，等换种子核实')],
    [c('T 块（-9 至 -12）', { bold: true }), c('换历史形式 49–51；训练加倍 36 对 39、38 对 49'),
     c('快成了：三任务合训 85，判“有帮助”；再加“放开加权”评测中', { color: H.accent3, bold: true }),
     c('卡 36（放开加权）约 09:00；卡 37（合训 + 加权）'), c('合训已到 85，看加权能否再抬')],
    [c('找同款（官方档没到）', { bold: true }), c('放大图 11、姿态头 11、匹配图 12；200 个独立场景仍 15 对 13：都不看首帧'),
     c('有希望：同桌换参照物 46、800 生成场景 49，模型开始看首帧', { color: H.accent3, bold: true }),
     c('1600 个场景；同桌换参照物的种子 2'), c('三句话见下方要点，不与同类数直接相减')],
    [c('按按钮（-61）', { bold: true }), c('五种记录写法 8–26；次数写进指令 22 对 17'), c('暂无', { color: MUTED }),
     c('倒计数版（在训）；第二个基准的计数任务'), c('12-14 前到不了 87 就如实报告')],
  ];
  s.addTable(rows, { x: 0.5, y: 1.3, w: 12.33, colW: [1.6, 3.55, 2.6, 2.3, 2.28],
    rowH: [0.42, 0.72, 0.62, 0.72, 0.72, 0.62], border: { type: 'solid', pt: 0.75, color: GRID }, fontFace: FONT,
    objectName: 'gap-table' });

  panel(s, 0.5, 5.55, 12.33, 1.3, 'kp-panel');
  keyPoints(s, 0.75, 5.74, 7.4, [
    '找同款三句话：① 只用 50 条官方示范这一档没做出来（16；同类自报 27–28，还是预训练来的，不预训练时 5）；② 加到 800 个 / 同桌生成场景后到 46–49，模型开始看首帧；③ 这是生成场景、设置和同类不同，不做减法；选中物体后也只约六成做成。',
  ], { fontSize: 13, heights: [0.95] });
  keyPoints(s, 8.35, 5.74, 4.3, [
    '下周的规矩：先查清每个任务上模型读的是哪条线索，再开训练。',
  ], { fontSize: 13, heights: [0.95], start: 2 });
}

pres.writeFile({ fileName: OUT }).then(async () => {
  await applyTheme(OUT, THEME);
  console.log('written', OUT);
});
