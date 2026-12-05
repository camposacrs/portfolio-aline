const themeToggle = document.querySelector(".theme-toggle");
function updateThemeButton() {
  const dark = document.documentElement.dataset.theme === "dark";
  themeToggle.setAttribute("aria-pressed", String(dark));
  const english = document.documentElement.lang === "en";
  const titles = english ? ["Switch to light mode", "Switch to dark mode"] : ["Ativar modo claro", "Ativar modo escuro"];
  themeToggle.title = titles[dark ? 0 : 1];
}
updateThemeButton();
themeToggle.addEventListener("click", () => {
  const root = document.documentElement;
  root.dataset.theme = root.dataset.theme === "dark" ? "light" : "dark";
  updateThemeButton();
  try { localStorage.setItem("aline-theme", root.dataset.theme); }
  catch { /* The theme still works for this visit. */ }
});

const button = document.querySelector('button[aria-controls="menu"]');
const links = [...document.querySelectorAll("nav a")];
const sections = [...document.querySelectorAll("main section")];

button.addEventListener("click", () => {
  button.setAttribute("aria-expanded", button.getAttribute("aria-expanded") !== "true");
});
document.addEventListener("keydown", event => {
  if (event.key === "Escape" && button.getAttribute("aria-expanded") === "true") {
    button.setAttribute("aria-expanded", "false");
    button.focus();
  }
});
document.querySelector("nav").addEventListener("click", () => {
  button.setAttribute("aria-expanded", "false");
});

function highlightSection() {
  const boundary = document.querySelector("header").offsetHeight + 2;
  let current = sections.findLast(section => section.getBoundingClientRect().top <= boundary);
  if (window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 1) {
    current = sections.at(-1);
  }
  for (const link of links) {
    if (link.hash === "#" + current?.id) link.setAttribute("aria-current", "location");
    else link.removeAttribute("aria-current");
  }
}
window.addEventListener("scroll", highlightSection, { passive: true });
window.addEventListener("resize", highlightSection);
window.addEventListener("load", highlightSection);


document.querySelectorAll(".pub-actions button").forEach(toggle => {
  toggle.addEventListener("click", () => {
    const citation = document.getElementById(toggle.getAttribute("aria-controls"));
    citation.hidden = !citation.hidden;
    toggle.setAttribute("aria-expanded", String(!citation.hidden));
  });
});

const languageLink = document.querySelector(".language-switch");
function updateLanguageLink() {
  const url = new URL(languageLink.href);
  url.hash = location.hash;
  languageLink.href = url.href;
}
updateLanguageLink();
window.addEventListener("hashchange", updateLanguageLink);
