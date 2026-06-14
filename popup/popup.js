const enabledToggle = document.getElementById("enabledToggle");
const statusText = document.getElementById("statusText");
const termCount = document.getElementById("termCount");
const rescanButton = document.getElementById("rescanButton");

init();

async function init() {
  const settings = await chrome.storage.sync.get({ enabled: true });
  enabledToggle.checked = settings.enabled !== false;
  updateStatus(enabledToggle.checked);
  await loadTermCount();
  await syncCurrentTab();
}

enabledToggle.addEventListener("change", async () => {
  const enabled = enabledToggle.checked;
  await chrome.storage.sync.set({ enabled });
  updateStatus(enabled);
  await sendCommand({ command: "set-enabled", enabled });
});

rescanButton.addEventListener("click", async () => {
  rescanButton.disabled = true;
  rescanButton.textContent = "正在扫描";
  await sendCommand({ command: "rescan" });
  window.setTimeout(() => {
    rescanButton.disabled = false;
    rescanButton.textContent = "重新扫描当前页面";
  }, 600);
});

async function loadTermCount() {
  const response = await fetch(chrome.runtime.getURL("data/terms.json"));
  const payload = await response.json();
  termCount.textContent = String(payload.terms?.length || 0);
}

async function syncCurrentTab() {
  const result = await sendCommand({ command: "stats" });
  if (result?.ok) {
    enabledToggle.checked = result.enabled;
    updateStatus(result.enabled);
    termCount.textContent = String(result.terms);
  }
}

function updateStatus(enabled) {
  statusText.classList.toggle("is-off", !enabled);
  statusText.textContent = enabled ? "已开启：悬停技术词查看解释" : "已关闭：当前不会标记网页术语";
}

async function sendCommand(payload) {
  const [tab] = await chrome.tabs.query({ active: true, currentWindow: true });
  if (!tab?.id) return null;

  try {
    return await chrome.tabs.sendMessage(tab.id, {
      type: "BAIHUA_GLOSSARY_COMMAND",
      ...payload
    });
  } catch (_error) {
    return null;
  }
}
