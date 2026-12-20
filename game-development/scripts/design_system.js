"use strict";
const all = (s, root = document) => Array.from(root.querySelectorAll(s));
for (const bar of all(".meter")) {
    const slider = bar.querySelector("input");
    function update() {
        bar.querySelector("progress").value = slider.value;
        bar.querySelector("output").textContent = slider.value + "%";
    }
    slider.addEventListener("input", update);
    update();
}
for (const demo of all(".cooldown")) {
    const button = demo.querySelector("button");
    const progress = demo.querySelector("progress");
    const label = demo.querySelector("output");
    let frame;
    button.addEventListener("click", () => {
        cancelAnimationFrame(frame);
        const start = performance.now();
        const duration = Number(demo.dataset.ms);
        function tick(now) {
            const left = Math.max(0, duration - (now - start));
            progress.value = left / duration;
            label.textContent = left ? (left / 1000).toFixed(1) + " s" : "Ready";
            if (left) frame = requestAnimationFrame(tick);
        }
        tick(start);
    });
}
for (const demo of all(".states")) {
    const button = demo.querySelector("button");
    const select = demo.querySelector("select");
    function update() {
        button.dataset.state = select.value;
        button.disabled = ["disabled", "locked", "pending"].includes(select.value);
        button.textContent = button.dataset.label + " · " + select.value;
    }
    select.addEventListener("change", update);
    button.addEventListener("click", () => {
        select.selectedIndex = (select.selectedIndex + 1) % select.length;
        update();
    });
    update();
}
for (const media of all("audio,video")) {
    media.addEventListener("play", () => {
        for (const other of all("audio,video")) if (other !== media) other.pause();
    });
}
for (const sample of all(".font-sample")) {
    const face = new FontFace("local-" + sample.id, "url(" + sample.dataset.file + ")");
    face.load().then(loaded => {
        document.fonts.add(loaded);
        sample.style.fontFamily = loaded.family;
    }).catch(() => {
        sample.textContent = "Font unavailable. Check the local file.";
        sample.classList.add("flag");
    });
}
const only = document.querySelector("#only-open");
only.addEventListener("change", () => {
    for (const card of all("[data-reviewed]")) {
        card.hidden = only.checked && card.dataset.reviewed === "yes";
    }
});
