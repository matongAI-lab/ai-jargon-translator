(function () {
  const EXTENSION_ROOT_ID = "baihua-glossary-root";
  const TERM_CLASS = "baihua-glossary-term";
  const PROCESSED_ATTR = "data-baihua-processed";
  const IGNORED_SELECTOR = [
    "script",
    "style",
    "noscript",
    "textarea",
    "input",
    "select",
    "option",
    "code",
    "pre",
    "[contenteditable='true']",
    `[${PROCESSED_ATTR}]`,
    `.${TERM_CLASS}`,
    `#${EXTENSION_ROOT_ID}`
  ].join(",");

  const state = {
    enabled: true,
    ready: false,
    termsByAlias: new Map(),
    termsByCanonical: new Map(),
    matcher: null,
    root: null,
    tooltip: null,
    activeTarget: null,
    hideTimer: 0,
    observer: null,
    scanTimer: 0
  };

  init();

  async function init() {
    const settings = await getSettings();
    state.enabled = settings.enabled !== false;

    await loadTerms();
    createTooltip();
    listenForHover();
    listenForSettings();

    if (state.enabled) {
      scanDocument();
      observeMutations();
    }
  }

  function getSettings() {
    return new Promise((resolve) => {
      chrome.storage.sync.get({ enabled: true }, resolve);
    });
  }

  async function loadTerms() {
    const response = await fetch(chrome.runtime.getURL("data/terms.json"));
    const payload = await response.json();
    const aliases = [];

    for (const item of payload.terms || []) {
      const normalizedTerm = normalizeKey(item.term);
      state.termsByCanonical.set(normalizedTerm, item);

      for (const alias of [item.term, ...(item.aliases || [])]) {
        const normalizedAlias = normalizeKey(alias);
        state.termsByAlias.set(normalizedAlias, normalizedTerm);
        aliases.push(alias);
      }
    }

    const uniqueAliases = Array.from(new Set(aliases))
      .sort((a, b) => b.length - a.length)
      .map(escapeRegExp);

    state.matcher = new RegExp(`(^|[^\\p{L}\\p{N}_])(${uniqueAliases.join("|")})(?=$|[^\\p{L}\\p{N}_])`, "giu");
    state.ready = true;
  }

  function createTooltip() {
    if (document.getElementById(EXTENSION_ROOT_ID)) return;

    const host = document.createElement("div");
    host.id = EXTENSION_ROOT_ID;
    document.documentElement.appendChild(host);

    const shadow = host.attachShadow({ mode: "open" });
    const style = document.createElement("style");
    style.textContent = `
      :host {
        all: initial;
        color-scheme: light;
        font-family: Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
      }

      .card {
        position: fixed;
        z-index: 2147483647;
        width: min(360px, calc(100vw - 24px));
        display: none;
        padding: 14px 14px 12px;
        border: 1px solid rgba(15, 23, 42, 0.12);
        border-radius: 8px;
        background: #fff;
        color: #172033;
        box-shadow: 0 18px 50px rgba(15, 23, 42, 0.2);
        box-sizing: border-box;
        line-height: 1.55;
      }

      .card[data-open="true"] {
        display: block;
      }

      .meta {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 10px;
        margin-bottom: 8px;
      }

      .term {
        min-width: 0;
        color: #0f172a;
        font-size: 15px;
        font-weight: 750;
        overflow-wrap: anywhere;
      }

      .category {
        flex: 0 0 auto;
        padding: 2px 7px;
        border-radius: 999px;
        background: #e6fffb;
        color: #0f766e;
        font-size: 11px;
        font-weight: 650;
      }

      .summary {
        margin: 0 0 8px;
        color: #111827;
        font-size: 13px;
        font-weight: 650;
      }

      .plain,
      .example {
        margin: 0;
        color: #334155;
        font-size: 13px;
      }

      .example {
        margin-top: 9px;
        padding-top: 9px;
        border-top: 1px solid #eef2f7;
        color: #475569;
      }

      .hint {
        margin-top: 10px;
        color: #64748b;
        font-size: 11px;
      }
    `;

    const card = document.createElement("aside");
    card.className = "card";
    card.setAttribute("role", "tooltip");
    card.innerHTML = `
      <div class="meta">
        <div class="term"></div>
        <div class="category"></div>
      </div>
      <p class="summary"></p>
      <p class="plain"></p>
      <p class="example"></p>
      <div class="hint">本地词库解释，后续可接入 AI 上下文解释。</div>
    `;

    card.addEventListener("mouseenter", () => window.clearTimeout(state.hideTimer));
    card.addEventListener("mouseleave", hideTooltip);

    shadow.append(style, card);
    state.root = host;
    state.tooltip = card;
  }

  function listenForHover() {
    document.addEventListener("mouseover", (event) => {
      const target = event.target.closest?.(`.${TERM_CLASS}`);
      if (!target || !state.enabled) return;
      showTooltip(target);
    });

    document.addEventListener("mouseout", (event) => {
      const target = event.target.closest?.(`.${TERM_CLASS}`);
      if (!target || !state.enabled) return;
      if (event.relatedTarget && state.root?.contains(event.relatedTarget)) return;
      scheduleHide();
    });

    document.addEventListener("focusin", (event) => {
      const target = event.target.closest?.(`.${TERM_CLASS}`);
      if (!target || !state.enabled) return;
      showTooltip(target);
    });

    document.addEventListener("focusout", (event) => {
      const target = event.target.closest?.(`.${TERM_CLASS}`);
      if (!target || !state.enabled) return;
      scheduleHide();
    });
  }

  function listenForSettings() {
    chrome.runtime.onMessage.addListener((message, _sender, sendResponse) => {
      if (!message || message.type !== "BAIHUA_GLOSSARY_COMMAND") return false;

      if (message.command === "set-enabled") {
        state.enabled = Boolean(message.enabled);
        if (state.enabled) {
          scanDocument();
          observeMutations();
        } else {
          hideTooltip();
          disconnectObserver();
          unwrapTerms();
        }
        sendResponse({ ok: true, enabled: state.enabled });
        return true;
      }

      if (message.command === "rescan") {
        scanDocument();
        sendResponse({ ok: true });
        return true;
      }

      if (message.command === "stats") {
        sendResponse({ ok: true, enabled: state.enabled, terms: state.termsByCanonical.size });
        return true;
      }

      return false;
    });
  }

  function scanDocument() {
    if (!state.ready || !state.enabled || !document.body) return;

    const walker = document.createTreeWalker(
      document.body,
      NodeFilter.SHOW_TEXT,
      {
        acceptNode(node) {
          if (!node.nodeValue || !node.nodeValue.trim()) return NodeFilter.FILTER_REJECT;
          const parent = node.parentElement;
          if (!parent || parent.closest(IGNORED_SELECTOR)) return NodeFilter.FILTER_REJECT;
          if (!state.matcher.test(node.nodeValue)) {
            state.matcher.lastIndex = 0;
            return NodeFilter.FILTER_REJECT;
          }
          state.matcher.lastIndex = 0;
          return NodeFilter.FILTER_ACCEPT;
        }
      }
    );

    const nodes = [];
    while (walker.nextNode()) nodes.push(walker.currentNode);
    for (const node of nodes) wrapTextNode(node);
  }

  function wrapTextNode(textNode) {
    const text = textNode.nodeValue;
    const fragment = document.createDocumentFragment();
    let lastIndex = 0;
    let match;

    state.matcher.lastIndex = 0;

    while ((match = state.matcher.exec(text)) !== null) {
      const leading = match[1] || "";
      const rawTerm = match[2];
      const termStart = match.index + leading.length;
      const termEnd = termStart + rawTerm.length;
      const canonicalKey = state.termsByAlias.get(normalizeKey(rawTerm));
      const term = state.termsByCanonical.get(canonicalKey);

      if (!term) continue;

      if (termStart > lastIndex) {
        fragment.appendChild(document.createTextNode(text.slice(lastIndex, termStart)));
      }

      const span = document.createElement("span");
      span.className = TERM_CLASS;
      span.tabIndex = 0;
      span.dataset.term = canonicalKey;
      span.textContent = text.slice(termStart, termEnd);
      span.setAttribute("aria-label", `${term.term}: ${term.summary}`);
      fragment.appendChild(span);

      lastIndex = termEnd;
    }

    if (lastIndex === 0) return;
    if (lastIndex < text.length) {
      fragment.appendChild(document.createTextNode(text.slice(lastIndex)));
    }

    const wrapper = document.createElement("span");
    wrapper.setAttribute(PROCESSED_ATTR, "true");
    wrapper.appendChild(fragment);
    textNode.replaceWith(wrapper);
  }

  function showTooltip(target) {
    const canonicalKey = target.dataset.term;
    const term = state.termsByCanonical.get(canonicalKey);
    if (!term || !state.tooltip) return;

    window.clearTimeout(state.hideTimer);
    state.activeTarget = target;

    state.tooltip.querySelector(".term").textContent = term.term;
    state.tooltip.querySelector(".category").textContent = term.category;
    state.tooltip.querySelector(".summary").textContent = term.summary;
    state.tooltip.querySelector(".plain").textContent = term.plain;
    state.tooltip.querySelector(".example").textContent = term.example ? `例子：${term.example}` : "";
    state.tooltip.dataset.open = "true";

    positionTooltip(target);
  }

  function positionTooltip(target) {
    const rect = target.getBoundingClientRect();
    const card = state.tooltip;
    const margin = 12;

    card.style.left = "0px";
    card.style.top = "0px";

    const cardRect = card.getBoundingClientRect();
    let left = rect.left + rect.width / 2 - cardRect.width / 2;
    let top = rect.bottom + 8;

    left = Math.max(margin, Math.min(left, window.innerWidth - cardRect.width - margin));

    if (top + cardRect.height > window.innerHeight - margin) {
      top = rect.top - cardRect.height - 8;
    }

    top = Math.max(margin, Math.min(top, window.innerHeight - cardRect.height - margin));

    card.style.left = `${Math.round(left)}px`;
    card.style.top = `${Math.round(top)}px`;
  }

  function scheduleHide() {
    window.clearTimeout(state.hideTimer);
    state.hideTimer = window.setTimeout(hideTooltip, 140);
  }

  function hideTooltip() {
    window.clearTimeout(state.hideTimer);
    if (state.tooltip) {
      state.tooltip.dataset.open = "false";
    }
    state.activeTarget = null;
  }

  function observeMutations() {
    if (state.observer || !document.body) return;
    state.observer = new MutationObserver(() => {
      window.clearTimeout(state.scanTimer);
      state.scanTimer = window.setTimeout(scanDocument, 300);
    });
    state.observer.observe(document.body, { childList: true, subtree: true });
  }

  function disconnectObserver() {
    state.observer?.disconnect();
    state.observer = null;
  }

  function unwrapTerms() {
    for (const term of document.querySelectorAll(`.${TERM_CLASS}`)) {
      term.replaceWith(document.createTextNode(term.textContent || ""));
    }

    for (const wrapper of document.querySelectorAll(`[${PROCESSED_ATTR}]`)) {
      wrapper.replaceWith(document.createTextNode(wrapper.textContent || ""));
    }

    document.body?.normalize();
  }

  function normalizeKey(value) {
    return String(value || "").trim().toLowerCase();
  }

  function escapeRegExp(value) {
    return String(value).replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
  }
})();
