// Reading progress bar + scroll-spy highlight for sticky article TOC.
(() => {
  const bar = document.getElementById("reading-progress-bar");
  const article = document.querySelector(".post--article");
  if (!article) return;

  if (bar) {
    let ticking = false;
    const update = () => {
      ticking = false;
      const rect = article.getBoundingClientRect();
      const total = Math.max(1, article.offsetHeight - window.innerHeight * 0.65);
      const progress = Math.min(1, Math.max(0, -rect.top / total));
      bar.style.transform = `scaleX(${progress.toFixed(4)})`;
    };
    const onScroll = () => {
      if (!ticking) {
        ticking = true;
        window.requestAnimationFrame(update);
      }
    };
    window.addEventListener("scroll", onScroll, { passive: true });
    window.addEventListener("resize", onScroll, { passive: true });
    update();
  }

  const toc = document.querySelector(".article-toc nav#TableOfContents");
  if (!toc || !("IntersectionObserver" in window)) return;

  const links = [...toc.querySelectorAll('a[href^="#"]')];
  const byId = new Map();
  for (const link of links) {
    const id = decodeURIComponent(link.getAttribute("href").slice(1));
    if (id) byId.set(id, link);
  }
  const headings = [...article.querySelectorAll("h2[id], h3[id]")].filter(h => byId.has(h.id));
  if (!headings.length) return;

  let active = null;
  const setActive = (id) => {
    if (active === id) return;
    active = id;
    for (const link of links) link.classList.remove("is-active");
    const next = byId.get(id);
    if (next) next.classList.add("is-active");
  };

  const observer = new IntersectionObserver(
    (entries) => {
      const visible = entries.filter(e => e.isIntersecting).sort((a, b) => a.boundingClientRect.top - b.boundingClientRect.top);
      if (visible.length) setActive(visible[0].target.id);
    },
    { rootMargin: "-90px 0px -65% 0px", threshold: 0 }
  );
  for (const heading of headings) observer.observe(heading);
  setActive(headings[0].id);
})();
