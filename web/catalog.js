"use strict";
const allFilms = /* CATALOG_DATA */ [];
const films = allFilms.filter(item => "key" in item);
const index = new Map(allFilms.map(item => [item.id, item]));
const local = new Map();
const byId = id => document.getElementById(id);
const digit = "〇一二三四五六七八";
const seasonTitle = n => "第" + digit[n] + "季";
const clock = seconds => Math.floor(seconds/60) + "′" + String(Math.floor(seconds%60)).padStart(2, "0") + "″";
let part = "*", current = null, mediaURL = null, loopCue = false;
const film = byId("film");
const detail = byId("detail");

function make(tag, value, cls) {
  const el = document.createElement(tag);
  if (value !== undefined) el.textContent = value;
  if (cls) el.className = cls;
  return el;
}
function picture(row) {
  const el = make("img");
  el.alt = "";
  el.loading = "lazy";
  el.src = row.poster;
  return el;
}
function card(row, compact = false) {
  const link = make("button");
  link.setAttribute("aria-label", (compact ? "推荐" : "查看") + row.title + " · " + row.id);
  link.addEventListener("click", () => openFilm(row));
  if (compact) {
    link.append(picture(row));
    return link;
  }
  link.className = "card";
  const photo = make("span", undefined, "photo" + (local.has(row.id) ? " hasfile" : ""));
  photo.append(picture(row));
  const name = make("span", row.title, "name");
  name.append(make("small", clock(row.frames/60)));
  link.append(photo, name, make("span", row.series + " · " + seasonTitle(row.season)
    + " " + String(row.episode).padStart(2, "0"), "caption"));
  return link;
}
function render() {
  const season = Number(byId("season").value);
  const only = byId("only").checked;
  const needle = byId("search").value.trim().toLowerCase().split(/\s+/);
  const result = films.filter(row => {
    if ((season && row.season !== season) || (part !== "*" && part !== row.chapter) || (only && !local.has(row.id))) return false;
    const data = [row.id, row.title, row.series, row.section, seasonTitle(row.season), row.unit, row.note, row.cue[1], row.key].join(" ").toLowerCase();
    return needle.every(q => data.includes(q) || (q === "转脸" && /转头|转身|回头|回眸|转脸/.test(data)));
  });
  const cost = result.reduce((n, r) => n + r.size, 0);
  byId("total").textContent = result.length + " 集　·　" + (cost >= 1e9 ? (cost/1e9).toFixed(2) + " GB" : (cost/1e6).toFixed(1) + " MB");
  byId("clear").hidden = !season && !needle[0] && part === "*" && !only;
  byId("localfilter").hidden = !local.size;
  byId("grid").replaceChildren(...(result.length ? result.map(row => card(row)) :
    [make("div", "没有匹配的影片。可以重置筛选，或换一个词。", "none")]));
}
function resetSpeed() {
  film.playbackRate = 1;
  byId("speed").textContent = "半速";
  byId("speed").setAttribute("aria-pressed", "false");
}
function setLoop(value) {
  loopCue = value;
  byId("loop").setAttribute("aria-pressed", String(value));
}
function unload() {
  film.pause();
  setLoop(false);
  resetSpeed();
  if (mediaURL) {
    film.removeAttribute("src");
    film.load();
    URL.revokeObjectURL(mediaURL);
    mediaURL = null;
  }
}
function openFilm(row) {
  unload();
  current = row;
  const file = local.get(row.id);
  const isEpisode = Boolean(row.key);
  byId("meta").textContent = isEpisode ? row.series + "　/　" + seasonTitle(row.season) + "　第 " + row.episode + " 集" : "浮生有相　/　附片";
  byId("title").textContent = row.title.replace("浮生有相·", "");
  byId("synopsis").textContent = row.note || ({
    "trailer":"门外的人听见了第一声。阿照和阿衡的一生，从这里开始。",
    "compare-six":"六个镜头，同一时刻。上方为原版，下方为动作精修版。",
    "compare-turn":"把转脸和相邻镜头的衔接放在一起，原速对照。"
  })[row.id];
  byId("cue").textContent = isEpisode ? "回看　" + row.cue[0] + "–" + row.cue[2] + " 秒　" + row.cue[1] : "";
  byId("cue").hidden = !isEpisode;
  byId("art").src = row.poster || index.get("S04E04-A").poster;
  byId("art").hidden = Boolean(file);
  film.hidden = !file;
  byId("controls").hidden = !file;
  byId("jump").hidden = !isEpisode;
  byId("loop").hidden = !isEpisode;
  byId("get").href = row.url;
  byId("get").textContent = "下载原片　" + (row.size/1e6).toFixed(1) + " MB ↓";
  byId("filename").textContent = row.asset + "　·　" + (row.frames/60) + " 秒";
  byId("open").textContent = file ? "选择更多本地影片" : "选择已下载的影片";
  if (!detail.open) detail.showModal();
  detail.scrollTop = 0;
  if (file) {
    mediaURL = URL.createObjectURL(file);
    film.src = mediaURL;
    film.play().catch(() => {});
  }
}
function reel(id, title) {
  const link = make("a");
  link.href = index.get(id).url;
  link.rel = "noopener";
  link.target = "_blank";
  link.textContent = title;
  if (local.has(id)) {
    link.textContent = "▷ " + title.replace(" ↓", "");
    link.onclick = event => {
      event.preventDefault();
      openFilm(index.get(id));
    };
  }
  return link;
}
function reels() {
  byId("reels").replaceChildren(reel("trailer","60 秒先导片 ↓"),reel("compare-turn","转脸对照 ↓"),reel("compare-six","六镜对照 ↓"));
}
function importSelection(event) {
  let good = 0, bad = 0;
  for (const file of event.target.files) {
    const key = file.name.toLowerCase().normalize("NFC");
    const row = allFilms.find(r => key === r.asset.toLowerCase() || key === r.local.split("/").pop().toLowerCase());
    if (row && file.size === row.size) {
      local.set(row.id, file);
      good++;
    } else {
      bad++;
    }
  }
  event.target.value = "";
  const msg = "选入 " + good + " 支" + (bad ? "，" + bad + " 支名称或大小不符" : "");
  byId("loaded").textContent = msg;
  reels();
  render();
  if (detail.open && current) {
    if (local.has(current.id)) openFilm(current);
    else byId("filename").textContent = msg + "。请选择 " + current.asset;
  }
}
function jump() {
  if (!current || !current.cue || !mediaURL) return;
  film.currentTime = current.cue[0];
  film.play().catch(() => {});
}
function chapter(letter) {
  part = letter;
  document.querySelectorAll("[data-part]").forEach(b => b.setAttribute("aria-pressed", String(b.dataset.part === letter)));
  render();
}
for (let n = 1; n <= 8; n++) byId("season").add(new Option(seasonTitle(n), String(n)));
for (const id of ["S01E01-A","S04E04-A","S08E09-C"]) byId("triptych").append(card(index.get(id), true));
document.querySelectorAll("[data-part]").forEach(el => el.addEventListener("click", () => chapter(el.dataset.part)));
byId("clear").onclick = () => {
  byId("search").value = "";
  byId("season").value = "0";
  byId("only").checked = false;
  chapter("*");
};
byId("season").onchange = byId("search").oninput = byId("only").onchange = render;
byId("dismiss").onclick = () => detail.close();
detail.onclose = () => { unload(); current = null; };
byId("jump").onclick = jump;
byId("loop").onclick = () => {
  setLoop(!loopCue);
  if (loopCue) jump();
};
byId("speed").onclick = () => {
  if (film.playbackRate === 1) {
    film.playbackRate = .5;
    byId("speed").textContent = "原速";
    byId("speed").setAttribute("aria-pressed", "true");
  } else resetSpeed();
};
film.ontimeupdate = () => {
  if (mediaURL && loopCue && current && current.cue && film.currentTime >= current.cue[2]) jump();
};
film.onerror = () => {
  if (mediaURL) byId("filename").textContent = "浏览器无法播放，请用本地播放器打开 " + current.asset;
};
byId("file").onchange = importSelection;
byId("open").onclick = byId("choose").onclick = () => byId("file").click();
reels();
render();
