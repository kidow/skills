"use strict";
const $ = (selector, root=document) => root.querySelector(selector);
const all = (selector, root=document) => [...root.querySelectorAll(selector)];
const cards = all("section");
const voiceFilters = all("header select[data-field]");
const dialogueAudio = all("section[data-speaker]:not([data-speaker='']) audio");
for (const track of dialogueAudio) {
    track.addEventListener("play", () => {
        for (const other of dialogueAudio) if (track !== other && !other.paused) other.pause();
    });
}
// Keep A/B auditions separate. Use the rendered master to hear layers together.
for (const card of cards) {
    if (!$(".sfx", card)) continue;
    card.addEventListener("play", event => {
        for (const track of all("audio", card)) {
            if (track !== event.target) track.pause();
        }
    }, true);
}
const [query, category, statusFilter] = all("header input,header select");
function filter() {
    let count = 0;
    for (const card of cards) {
        card.hidden = Boolean((category.value && category.value !== card.dataset.category)
            || (statusFilter.value && statusFilter.value !== card.dataset.status)
            || voiceFilters.some(f => f.value && f.value !== card.dataset[f.dataset.field])
            || !card.textContent.toLowerCase().includes(query.value.trim().toLowerCase()));
        if (card.hidden) {
            all("audio,video", card).forEach(media => media.pause());
            card.dispatchEvent(new Event("stop"));
        } else count++;
    }
    const shortlist = $("#shortlist");
    const candidates = shortlist ? all("section", shortlist) : [];
    const shown = candidates.filter(card => !card.hidden).length;
    if (shortlist) shortlist.hidden = !shown;
    const total = cards.length - candidates.length;
    $("header output").textContent = (count - shown) + " / " + total + (total === 1 ? " asset" : " assets")
        + (shortlist ? " · " + shown + (shown === 1 ? " candidate" : " candidates") : "");
    $("#empty").hidden = count > 0;
}
$("header").addEventListener("input", filter);
filter();
for (const video of all("video")) video.loop = true;
for (const box of all(".sprite")) {
    const clips = JSON.parse(box.dataset.clips);
    const [motion, speed] = all("select", box);
    const [play, prev, next] = all("button", box);
    const sheet = box.nextElementSibling;
    const image = $("img", sheet);
    const canvas = $("canvas", box);
    const output = $("output", box);
    clips.forEach(clip => motion.add(new Option(clip.name)));
    let frame = 0, timer;
    const current = () => clips[motion.selectedIndex];
    function stop() {
        clearTimeout(timer);
        play.textContent = "Play";
        timer = null;
    }
    function duration() {
        const ms = current().durations?.[frame];
        return Number.isFinite(ms) && ms > 0 && ms <= 60000 ? ms : 1000 / current().fps;
    }
    function draw(delta) {
        const {start, width, height, count} = current();
        const cols = Math.floor(image.naturalWidth / width);
        const coords = current().coords;
        const valid = coords ? Array.isArray(coords) && coords.length === count &&
            coords.every(p => Array.isArray(p) && p.length === 2 && p.every(Number.isInteger)
                && p[0] >= 0 && p[1] >= 0 && p[0] + width <= image.naturalWidth
                && p[1] + height <= image.naturalHeight)
            : start + count <= cols * Math.floor(image.naturalHeight / height);
        play.disabled = prev.disabled = next.disabled = !valid;
        canvas.hidden = !valid;
        if (!valid) {
            stop();
            output.textContent = "Check sheet dimensions or frame range";
            return;
        }
        frame = (frame + delta + count) % count;
        const i = start + frame;
        if (canvas.width !== width || canvas.height !== height) {
            canvas.width = width;
            canvas.height = height;
        }
        const ctx = canvas.getContext("2d");
        ctx.clearRect(0, 0, width, height);
        const [x, y] = coords?.[frame] ?? [i % cols * width, Math.floor(i / cols) * height];
        ctx.drawImage(image, x, y,
                      width, height, 0, 0, width, height);
        output.textContent = (frame + 1) + " / " + count + " · " + Math.round(duration()) + " ms";
    }
    function start() {
        stop();
        play.textContent = "Pause";
        if (current().loop === false && frame === current().count - 1) draw(1);
        function schedule() {
            timer = setTimeout(() => {
                if (current().loop === false && frame === current().count - 1) return stop();
                draw(1);
                if (timer) schedule();
            }, duration() / Number(speed.value));
        }
        schedule();
    }
    play.onclick = () => timer ? stop() : start();
    speed.onchange = () => { if (timer) start(); };
    prev.onclick = () => { stop(); draw(-1); };
    next.onclick = () => { stop(); draw(1); };
    motion.onchange = () => { stop(); frame = 0; draw(0); };
    box.closest("section").addEventListener("stop", stop);
    sheet.open = false;
    image.onload = image.onerror = () => draw(0);
    image.loading = "eager";
    draw(0);
}

for (const box of all(".model")) {
    const [points, faces] = JSON.parse(box.dataset.mesh);
    const [rotate, zoom, wire] = all("input", box);
    const ctx = $("canvas", box).getContext("2d");
    const center = [0,1,2].map(i => {
        const values = points.map(p => p[i]);
        return (Math.min(...values) + Math.max(...values)) / 2;
    });
    const centered = points.map(p => p.map((v,i) => v - center[i]));
    const radius = Math.max(...centered.map(p => Math.hypot(...p))) || 1;
    function paint() {
        const a = rotate.value * Math.PI / 180, s = Math.sin(a), c = Math.cos(a);
        const k = zoom.value * 1.55 / radius;
        const view = centered.map(([x,y,z]) => {
            const depth = z*c - x*s;
            return [280+k*(x*c+z*s), 180-k*(y*.94-depth*.34), depth*.94+y*.34];
        });
        const sorted = faces.map(f => [f, f.reduce((v,i) => v+view[i][2],0)/f.length]);
        sorted.sort((a,b) => a[1]-b[1]);
        ctx.clearRect(0,0,560,360);
        ctx.strokeStyle = "#214354";
        for (const [face, depth] of sorted) {
            ctx.beginPath();
            for (const i of face) ctx.lineTo(view[i][0],view[i][1]);
            ctx.closePath();
            if (!wire.checked) {
                ctx.fillStyle = "hsl(174 31% " + (54+depth/radius*24) + "%)";
                ctx.fill();
            }
            ctx.stroke();
        }
    }
    box.oninput = paint;
    paint();
}
