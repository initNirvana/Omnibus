// 본문에 나온 용어에 점선 밑줄을 긋고 용어집의 풀이를 바로 보여 준다.
// 넓은 화면에서는 마우스를 올리면 말풍선으로, 휴대폰에서는 누르면 화면 가운데 팝업으로 뜬다.
(() => {
  const page = new URL("../glossary/", document.currentScript.src).href;
  const josa = "(?:들|은|는|이|가|을|를|의|에|와|과|도|만|로|으로|나|이나|란|이란|라|이라|라는|이라는|라고|이라고|다|이다|인|며|이며|고|이고|에서|까지|부터|보다|처럼|마다|에게|뿐)";
  const letter = "[\\p{L}\\p{N}]";
  const escape = (s) => s.replace(/[.*+?^${}()|[\]\\/]/g, "\\$&");

  // 용어집과 다른 뜻으로도 쓰이는 말. 한 글자나 두 글자 낱말과 함께, 용어집이 "나오는 곳"으로 적은 장에서만 찾는다.
  const vague = new Set(["가중치", "매개변수"]);
  const key = (name) => name.replaceAll(" ", "");

  const names = (title) => {
    const [ko, en = ""] = title.split(/ \((.*)\)$/);
    const parts = ko.split(/, |[와과] |(?<=[가-힣])\/(?=[가-힣])/);
    const short = en.split(", ").filter((s) => /^[A-Z][A-Za-z]*[A-Z]$/.test(s));
    // "심사 전이다"의 "전이"가 걸리므로 뺀다.
    return [ko, ...parts, ...short].filter((s) => s !== "전이");
  };

  const load = async () => {
    const response = await fetch(page);
    if (!response.ok) throw new Error(`용어집을 읽지 못했다: ${response.status}`);
    const doc = new DOMParser().parseFromString(await response.text(), "text/html");
    const terms = new Map(), found = [];
    for (const h3 of doc.querySelectorAll("article h3")) {
      const body = h3.nextElementSibling;
      const chapters = [...body.nextElementSibling.querySelectorAll("a")].map((a) => new URL(a.getAttribute("href"), page).pathname);
      const term = { id: h3.id, title: h3.textContent, html: body.innerHTML, chapters };
      for (const name of names(term.title)) {
        if (terms.has(key(name))) continue;
        terms.set(key(name), term);
        found.push(name);
      }
    }
    const any = found.sort((a, b) => b.length - a.length).map((s) => escape(s).replaceAll(" ", " ?")).join("|");
    return { terms, pattern: new RegExp(`(?<!${letter}|-)(?:${any})(?=${josa}{0,2}(?!${letter}|[-:]))`, "gu") };
  };

  const box = document.createElement("dialog");
  box.className = "term-box md-typeset";
  box.popover = "auto";
  const phone = matchMedia("(max-width: 44.9em), (hover: none)");
  let timer;
  const leave = (e) => { if (e.pointerType === "mouse") timer = setTimeout(() => box.hidePopover(), 200); };
  box.addEventListener("pointerenter", () => clearTimeout(timer));
  box.addEventListener("pointerleave", leave);
  // 팝업의 바깥, 닫기 단추, 용어집 링크를 누르면 닫는다.
  box.addEventListener("click", (e) => { if (e.target === box || e.target.closest("button, a")) box.close(); });
  addEventListener("scroll", () => box.isConnected && box.hidePopover(), { passive: true });

  const show = async (link, term) => {
    clearTimeout(timer);
    if (box.open) return;
    box.innerHTML = `<div><button type="button" aria-label="닫기">✕</button><strong></strong><p>${term.html}</p><a href="${link.href}">용어집에서 보기</a></div>`;
    box.querySelector("strong").textContent = term.title;
    box.style.cssText = "";
    if (phone.matches) {
      box.hidePopover();
      box.showModal();
      await window.MathJax?.typesetPromise?.([box]);
      return;
    }
    box.showPopover({ source: link });
    const place = () => {
      const at = link.getClientRects()[0], gap = 8;
      const left = Math.min(at.left, innerWidth - box.offsetWidth - gap);
      const above = at.top - box.offsetHeight - gap;
      box.style.left = `${Math.max(gap, left)}px`;
      box.style.top = `${above >= gap ? above : at.bottom + gap}px`;
    };
    place();
    if (box.querySelector(".arithmatex")) {
      await window.MathJax?.typesetPromise?.([box]);
      place();
    }
  };

  const mark = ({ terms, pattern }) => {
    const article = document.querySelector("article");
    if (!article || location.href.startsWith(page)) return;
    const fits = (name, term) => (name.length > 2 && !vague.has(name)) || term.chapters.includes(location.pathname);
    let seen = new Set();
    const walker = document.createTreeWalker(article, NodeFilter.SHOW_ELEMENT | NodeFilter.SHOW_TEXT, (node) => {
      if (node.nodeType === Node.TEXT_NODE) return NodeFilter.FILTER_ACCEPT;
      if (node.matches("h2")) seen = new Set();
      const skip = "h1, h2, h3, a, code, pre, th, .arithmatex, .status, td:nth-child(3):nth-last-child(2), [data-md-component]";
      return node.matches(skip) ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_SKIP;
    });
    const found = [];
    while (walker.nextNode()) {
      for (const m of walker.currentNode.data.matchAll(pattern)) {
        const term = terms.get(key(m[0]));
        if (seen.has(term) || !fits(key(m[0]), term)) continue;
        seen.add(term);
        found.push([walker.currentNode, m, term]);
      }
    }
    // 뒤에서부터 바꿔야 앞쪽 낱말의 위치가 밀리지 않는다.
    for (const [node, m, term] of found.reverse()) {
      const link = document.createElement("a");
      link.className = "term";
      link.href = `${page}#${term.id}`;
      const range = document.createRange();
      range.setStart(node, m.index);
      range.setEnd(node, m.index + m[0].length);
      range.surroundContents(link);
      link.addEventListener("click", (e) => {
        if (e.ctrlKey || e.metaKey || e.shiftKey) return;
        e.preventDefault();
        e.stopPropagation();
        show(link, term);
      });
      link.addEventListener("pointerenter", (e) => { if (e.pointerType === "mouse" && !phone.matches) show(link, term); });
      link.addEventListener("pointerleave", leave);
    }
  };

  let glossary;
  document$.subscribe(async () => {
    box.close();
    document.body.append(box);
    mark(await (glossary ??= load()));
  });
})();
