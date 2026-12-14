"use strict";

const element = id => document.getElementById(id);
const SAMPLE_RATE = 50;
const DURATION = 8;
const time = Array.from({ length: DURATION * SAMPLE_RATE + 1 }, (_, index) => index / SAMPLE_RATE);
const MASS = 1;
const STIFFNESS = 64;
const DISPLACEMENT = 8;
const DEFAULT_DAMPING = 0.6;
const CRITICAL_DAMPING = 2 * Math.sqrt(MASS * STIFFNESS);
const BLUE = "#185ac7";
const GRAY = "#637c99";
const GOLD = "#a85518";
const TEAL = "#117965";

function released(t, damping) {
  const gamma = damping / (2 * MASS);
  const delta = STIFFNESS / MASS - gamma ** 2;
  if (delta === 0) return DISPLACEMENT * Math.exp(-gamma * t) * (1 + gamma * t);
  if (delta > 0) {
    const omega = Math.sqrt(delta);
    return DISPLACEMENT * Math.exp(-gamma * t) *
      (Math.cos(omega * t) + gamma / omega * Math.sin(omega * t));
  }
  const root = Math.sqrt(-delta);
  const r1 = -gamma + root;
  const r2 = -gamma - root;
  return DISPLACEMENT * (r1 * Math.exp(r2 * t) - r2 * Math.exp(r1 * t)) / (2 * root);
}

const series = (label, color, values, style = "line") => ({ label, color, values, style });
const base = time.map(t => released(t, DEFAULT_DAMPING));
const airDifference = springRecords.air.map((y, index) => (y - base[index]) * 1000);
const noiseDifference = springRecords.noise.map((y, index) => y - base[index]);
const fitResidual = springRecords.common.map((y, index) => y - springRecords.fitted[index]);
const baseComparison = series("기본 조건", GRAY, base, "dash");
const criticalComparison = series("임계감쇠 (16 N·s/m)", GRAY, time.map(t => released(t, CRITICAL_DAMPING)), "dash");

function axisLabel(value, decimals) {
  const normalized = Math.abs(value) < 1e-9 ? 0 : value;
  return normalized.toFixed(decimals).replace("-", "−");
}

function setLegend(container, seriesList) {
  const items = seriesList.map(({ label, color, style }) => {
    const item = document.createElement("span");
    const swatch = document.createElement("i");
    swatch.className = style;
    swatch.style.setProperty("--series-color", color);
    swatch.setAttribute("aria-hidden", "true");
    item.append(swatch, label);
    return item;
  });
  container.replaceChildren(...items);
}

function chart(canvas, config) {
  const width = canvas.clientWidth;
  const height = canvas.clientHeight;
  if (!width || !height) return;
  const scale = Math.min(window.devicePixelRatio || 1, 2);
  canvas.width = Math.round(width * scale);
  canvas.height = Math.round(height * scale);
  const ctx = canvas.getContext("2d");
  ctx.setTransform(canvas.width / width, 0, 0, canvas.height / height, 0, 0);
  const plot = { left: config.decimals ? 49 : 39, top: 25, right: width - 15, bottom: height - 37 };
  const x = t => plot.left + (plot.right - plot.left) * t / DURATION;
  const y = v => plot.top + (plot.bottom - plot.top) * (config.max - v) / (2 * config.max);

  ctx.font = "12px Pretendard, sans-serif";
  ctx.fillStyle = "#4d637a";
  ctx.textBaseline = "middle";
  ctx.textAlign = "left";
  ctx.fillText(config.unit, 3, 9);

  ctx.textAlign = "right";
  for (let tick = -2; tick <= 2; tick++) {
    const value = tick * config.max / 2;
    const line = y(value);
    ctx.beginPath();
    ctx.strokeStyle = tick === 0 ? "#9ab0c7" : "#dee7f0";
    ctx.lineWidth = 1;
    ctx.moveTo(plot.left, line);
    ctx.lineTo(plot.right, line);
    ctx.stroke();
    ctx.fillText(axisLabel(value, config.decimals), plot.left - 7, line);
  }
  ctx.textAlign = "center";
  for (let tick = 0; tick <= DURATION; tick += 2) {
    const line = x(tick);
    ctx.beginPath();
    ctx.strokeStyle = "#e9eff6";
    ctx.moveTo(line, plot.top);
    ctx.lineTo(line, plot.bottom);
    ctx.stroke();
    ctx.fillText(String(tick), line, plot.bottom + 13);
  }
  ctx.fillText("시간 (s)", (plot.left + plot.right) / 2, height - 8);

  ctx.save();
  ctx.beginPath();
  ctx.rect(plot.left - 1, plot.top - 1, plot.right - plot.left + 2, plot.bottom - plot.top + 2);
  ctx.clip();
  for (const { color, values, style } of config.series) {
    ctx.strokeStyle = color;
    ctx.fillStyle = color;
    if (style === "dots") {
      ctx.globalAlpha = .72;
      ctx.beginPath();
      values.forEach((value, index) => {
        ctx.moveTo(x(time[index]) + 2, y(value));
        ctx.arc(x(time[index]), y(value), 2, 0, Math.PI * 2);
      });
      ctx.fill();
      ctx.globalAlpha = 1;
    } else {
      ctx.lineWidth = style === "dash" ? 1.7 : 2.3;
      ctx.setLineDash(style === "dash" ? [5, 4] : []);
      ctx.beginPath();
      ctx.moveTo(x(time[0]), y(values[0]));
      for (let index = 1; index < values.length; index++) {
        ctx.lineTo(x(time[index]), y(values[index]));
      }
      ctx.stroke();
      ctx.setLineDash([]);
    }
  }

  if (Number.isInteger(config.cursor)) {
    const cx = x(time[config.cursor]);
    const cy = y(config.series.at(-1).values[config.cursor]);
    ctx.beginPath();
    ctx.strokeStyle = "#7b95b4";
    ctx.lineWidth = 1;
    ctx.moveTo(cx, plot.top);
    ctx.lineTo(cx, plot.bottom);
    ctx.stroke();
    ctx.beginPath();
    ctx.fillStyle = config.series.at(-1).color;
    ctx.arc(cx, cy, 4.3, 0, Math.PI * 2);
    ctx.fill();
  }
  if (config.peaks) {
    ctx.strokeStyle = GOLD;
    ctx.fillStyle = "#fff";
    ctx.lineWidth = 2;
    for (const index of [36, 72]) {
      ctx.beginPath();
      ctx.arc(x(time[index]), y(springRecords.blind[index]), 4.5, 0, Math.PI * 2);
      ctx.fill();
      ctx.stroke();
    }
  }
  ctx.restore();
}

function show(target, visible) {
  element(target).hidden = !visible;
}

function rangeIndex() {
  return Math.round(Number(element("time").value) * SAMPLE_RATE);
}

let live;
let liveCSV;
let frame = 0;
let playing = false;
let dataChart;

function updateLivePlot() {
  if (!live) return;
  const index = rangeIndex();
  element("time-value").textContent = time[index].toFixed(2) + " / 8 s";
  element("time").setAttribute("aria-valuetext", time[index].toFixed(2) + "초");
  const current = live.series.at(-1).values[index];
  element("live-summary").textContent = live.summary + "  선택 시각 " +
    time[index].toFixed(2) + "\u00a0s · " + current.toFixed(live.readDigits) + "\u00a0" + live.readUnit;
  chart(element("live-chart"), { ...live, cursor: index });
}

function updateExperiment() {
  const mode = document.querySelector("input[name=condition]:checked").value;
  const damping = Number(element("damping").value);
  element("damping-value").textContent = damping.toFixed(1) + " N·s/m";
  element("damping").setAttribute("aria-valuetext", damping.toFixed(1) + " 뉴턴초 매 미터");
  document.querySelectorAll("[data-damping]").forEach(button => {
    button.setAttribute("aria-pressed", String(Number(button.dataset.damping) === damping));
  });
  show("decay-controls", mode === "decay");
  show("mode-note", mode !== "decay");

  if (mode === "decay") {
    const values = time.map(t => released(t, damping));
    const gamma = damping / (2 * MASS);
    const compareCritical = element("comparison").value === "critical";
    const reference = compareCritical ? CRITICAL_DAMPING : DEFAULT_DAMPING;
    const comparison = damping === reference ? [] : [compareCritical ? criticalComparison : baseComparison];
    const regime = damping === 0 ? "무감쇠" : damping < CRITICAL_DAMPING ? "부족감쇠" :
      damping === CRITICAL_DAMPING ? "임계감쇠" : "과감쇠";
    const envelope = damping > 0 && damping < CRITICAL_DAMPING ?
      " · 포락선 반감기 " + (Math.log(2) / gamma).toFixed(2) + " s." : ".";
    live = {
      title: "변위 궤적", unit: "변위 (mm)", max: 10, decimals: 0, readDigits: 2, readUnit: "mm",
      series: [...comparison, series("선택 조건", BLUE, values)],
      summary: regime + envelope,
    };
    liveCSV = { name: "spring-decay-" + damping.toFixed(1) + ".csv", keys: ["position_mm"], columns: [values] };
  } else if (mode === "drag") {
    element("mode-note").textContent = "정지한 공기 · 유효 항력 면적 0.10 m² · 센서 잡음 0 mm";
    const max = Math.max(...airDifference.map(Math.abs));
    live = {
      title: "이론 변위 차이", unit: "변위 차이 (µm)", max: 12, decimals: 0, readDigits: 2, readUnit: "µm",
      series: [series("공기저항 켬 − 끔", TEAL, airDifference)],
      summary: "50 Hz 기록의 최대 절대 차이 " + max.toFixed(2) + " µm.",
    };
    liveCSV = { name: "spring-air.csv", keys: ["position_mm", "reference_mm", "difference_um"],
      columns: [springRecords.air, base, airDifference] };
  } else {
    element("mode-note").textContent = "잡음 표준편차 0.04 mm · 공기저항 끔 · 배포본에서 모의 기록한 한 시계열";
    const mean = noiseDifference.reduce((sum, n) => sum + n, 0) / time.length;
    const variance = noiseDifference.reduce((sum, n) => sum + (n - mean) ** 2, 0) / (time.length - 1);
    live = {
      title: "센서값과 이론값의 차이", unit: "관측 편차 (mm)", max: .16, decimals: 2, readDigits: 3, readUnit: "mm",
      series: [series("관측값 − 이론값", GOLD, noiseDifference, "dots")],
      summary: "이 기록의 표본 표준편차 " + Math.sqrt(variance).toFixed(4) + " mm.",
    };
    liveCSV = { name: "spring-noise.csv", keys: ["position_mm", "reference_mm", "difference_mm"],
      columns: [springRecords.noise, base, noiseDifference] };
  }
  element("live-title").textContent = live.title;
  element("live-chart").setAttribute("aria-label", "시간별 " + live.unit);
  setLegend(element("live-legend"), live.series);
  updateLivePlot();
}

function stopPlayback() {
  cancelAnimationFrame(frame);
  playing = false;
  element("play").textContent = rangeIndex() === time.length - 1 ? "다시 재생" : "재생";
}

function play() {
  if (playing) {
    stopPlayback();
    return;
  }
  if (rangeIndex() === time.length - 1) element("time").value = 0;
  playing = true;
  element("play").textContent = "일시정지";
  const startTime = performance.now() - Number(element("time").value) * 1000;

  function tick(now) {
    const elapsed = Math.max(0, now - startTime);
    const index = Math.min(time.length - 1, Math.floor(elapsed * SAMPLE_RATE / 1000));
    if (index !== rangeIndex()) {
      element("time").value = time[index];
      updateLivePlot();
    }
    if (index === time.length - 1) stopPlayback();
    else frame = requestAnimationFrame(tick);
  }
  frame = requestAnimationFrame(tick);
}

function download({name, keys, columns}) {
  const rows = time.map((t, index) => [t.toFixed(2), ...columns.map(values => values[index])].join(","));
  const data = ["time_s," + keys.join(","), ...rows].join("\n") + "\n";
  const link = document.createElement("a");
  const url = URL.createObjectURL(new Blob([data], { type: "text/csv;charset=utf-8" }));
  link.href = url;
  link.download = name;
  link.click();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
}

function dataMode() {
  return document.querySelector("input[name=dataset]:checked").value;
}

function updateAnalysis() {
  const blind = dataMode() === "blind";
  const remaining = !blind && element("residual").checked;
  show("residual-control", !blind);
  show("blind-panel", blind);
  show("common-panel", !blind);
  element("data-description").textContent = blind ?
    "질량 1 kg의 무잡음 실험 한 건입니다." : "ERICA 시작 파일의 합성 관측값 401점입니다.";
  element("data-title").textContent = blind ? "블라인드 변위 기록" :
    remaining ? "공통 데이터의 적합 잔차" : "공통 데이터와 감쇠 코사인 적합";
  element("data-summary").textContent = blind ? "표시한 두 봉우리는 0.72초와 1.44초에 있습니다." :
    remaining ? "잔차는 관측값에서 적합값을 뺀 값입니다. RMSE는 0.038 mm입니다." :
      "전체 시계열 적합의 감쇠율은 0.2999 s⁻¹, 진동수는 1.2500 Hz입니다.";

  const data = blind ? [series("모의 변위", BLUE, springRecords.blind)] :
    remaining ? [series("관측값 − 적합값", GOLD, fitResidual, "dots")] :
      [series("감쇠 코사인 적합", BLUE, springRecords.fitted),
        series("합성 관측값", GOLD, springRecords.common, "dots")];
  dataChart = {
    series: data, peaks: blind, unit: remaining ? "잔차 (mm)" : "변위 (mm)",
    max: remaining ? .16 : 10, decimals: remaining ? 2 : 0,
  };
  element("data-chart").setAttribute("aria-label", "시간별 " + dataChart.unit);
  setLegend(element("data-legend"), data);
  chart(element("data-chart"), dataChart);
}

element("damping").addEventListener("input", updateExperiment);
element("comparison").addEventListener("change", updateExperiment);
element("conditions").addEventListener("change", () => {
  element("time").value = 0;
  stopPlayback();
  updateExperiment();
});
document.querySelectorAll("[data-damping]").forEach(button => button.addEventListener("click", () => {
  element("damping").value = button.dataset.damping;
  updateExperiment();
}));
element("play").addEventListener("click", play);
element("time").addEventListener("input", () => {
  stopPlayback();
  updateLivePlot();
});
element("reset").addEventListener("click", () => {
  element("time").value = 0;
  stopPlayback();
  element("damping").value = DEFAULT_DAMPING;
  element("comparison").value = "default";
  document.querySelector("input[name=condition][value=decay]").checked = true;
  updateExperiment();
});
element("export-live").addEventListener("click", () => download(liveCSV));
element("dataset").addEventListener("change", updateAnalysis);
element("residual").addEventListener("change", updateAnalysis);
element("export-data").addEventListener("click", () => {
  if (dataMode() === "blind") {
    download({name: "spring-blind.csv", keys: ["position_mm"], columns: [springRecords.blind]});
  } else {
    download({name: "erica-01-with-fit.csv", keys: ["position_mm", "fitted_mm", "residual_mm"],
      columns: [springRecords.common, springRecords.fitted, fitResidual]});
  }
});

const chapterLinks = Array.from(document.querySelectorAll(".chapters a, .mobile-nav a"));
const chapterSections = Array.from(document.querySelectorAll("main > section[id]"));

function updateChapter() {
  const threshold = element("main").getBoundingClientRect().width > 400 ? 150 : 180;
  const atBottom = window.scrollY + innerHeight >= document.documentElement.scrollHeight - 2;
  const current = atBottom ? chapterSections.at(-1) :
    chapterSections.findLast(section => section.getBoundingClientRect().top <= threshold) ?? chapterSections[0];
  chapterLinks.forEach(link => {
    if (link.hash === "#" + current.id) link.setAttribute("aria-current", "location");
    else link.removeAttribute("aria-current");
  });
}

window.addEventListener("scroll", updateChapter, { passive: true });
new ResizeObserver(() => {
  updateLivePlot();
  chart(element("data-chart"), dataChart);
  updateChapter();
}).observe(element("main"));
document.fonts.ready.then(() => {
  updateLivePlot();
  chart(element("data-chart"), dataChart);
});
updateExperiment();
updateAnalysis();
updateChapter();
