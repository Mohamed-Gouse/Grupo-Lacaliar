import { animate, inView, stagger } from "motion";
import "./styles.css";

const reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

function setupMotion() {
  if (reduced || !document.documentElement.classList.contains("motion")) {
    return;
  }
  document.documentElement.classList.add("motion-ready");
  try {
    runMotion();
  } catch (error) {
    document.documentElement.classList.remove("motion");
  }
}

function runMotion() {

  const heroItems = [...document.querySelectorAll("[data-hero]")];
  if (heroItems.length) {
    animate(
      heroItems,
      { opacity: [0, 1], transform: ["translateY(22px)", "translateY(0px)"] },
      { delay: stagger(0.12), duration: 0.85, easing: [0.22, 1, 0.36, 1] },
    );
  }

  inView(
    "[data-reveal]",
    (element) => {
      animate(
        element,
        { opacity: [0, 1], transform: ["translateY(28px)", "translateY(0px)"] },
        { duration: 0.8, easing: [0.22, 1, 0.36, 1] },
      );
    },
    { margin: "0px 0px -8% 0px" },
  );
}

function setupHeader() {
  const header = document.querySelector("[data-header]");
  if (!header || header.dataset.headerTone !== "overlay") {
    return;
  }
  const update = () => {
    header.classList.toggle("is-overlay", window.scrollY < 40);
  };
  update();
  window.addEventListener("scroll", update, { passive: true });
}

function setupNav() {
  const toggle = document.querySelector("[data-nav-toggle]");
  const panel = document.querySelector("[data-nav-panel]");
  if (!toggle || !panel) {
    return;
  }

  const setOpen = (open) => {
    toggle.setAttribute("aria-expanded", open ? "true" : "false");
    toggle.setAttribute("aria-label", open ? "Close menu" : "Open menu");
    panel.hidden = !open;
    document.body.classList.toggle("nav-open", open);
    if (open) {
      panel.dataset.lastFocus = "1";
      toggle.dataset.returnFocus = "1";
      const first = panel.querySelector("a, button");
      first?.focus();
    } else if (toggle.dataset.returnFocus) {
      toggle.focus();
    }
  };

  toggle.addEventListener("click", () => {
    setOpen(toggle.getAttribute("aria-expanded") !== "true");
  });

  panel.querySelectorAll("[data-nav-close]").forEach((node) => {
    node.addEventListener("click", () => setOpen(false));
  });

  panel.addEventListener("keydown", (event) => {
    if (event.key === "Escape") {
      event.preventDefault();
      setOpen(false);
      return;
    }
    if (event.key !== "Tab" || panel.hidden) {
      return;
    }
    const focusable = [...panel.querySelectorAll("a, button")];
    if (!focusable.length) {
      return;
    }
    const first = focusable[0];
    const last = focusable[focusable.length - 1];
    if (event.shiftKey && document.activeElement === first) {
      event.preventDefault();
      last.focus();
    } else if (!event.shiftKey && document.activeElement === last) {
      event.preventDefault();
      first.focus();
    }
  });

  window.addEventListener("resize", () => {
    if (window.innerWidth >= 1024 && !panel.hidden) {
      setOpen(false);
    }
  });
}

setupHeader();
setupNav();
setupMotion();
