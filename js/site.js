(function () {
  const header = document.querySelector("header");
  const btn = document.querySelector("[data-menu]");
  const panel = document.querySelector("[data-panel]");

  const jump = document.querySelector('.hero a[href$="#izbor"]');
  const picker = document.getElementById("izbor");
  if (jump && picker) {
    jump.addEventListener("click", function (event) {
      const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
      const radio = picker.querySelector("input[type='radio']:checked");
      event.preventDefault();
      if (history.pushState) history.pushState(null, "", "#izbor");
      picker.scrollIntoView({ behavior: reduce ? "auto" : "smooth", block: "start" });
      if (radio) radio.focus({ preventScroll: true });
    });
  }

  const pickerForm = document.querySelector(".picker");
  if (pickerForm) {
    const status = pickerForm.querySelector("[data-picker-status]");
    pickerForm.addEventListener("change", function () {
      const on = pickerForm.querySelector("input[type='radio']:checked");
      if (status && on) status.textContent = on.getAttribute("data-announce") || "";
    });
  }

  if (header) {
    const mark = function () {
      header.classList.toggle("is-stuck", window.scrollY > 8);
      document.documentElement.style.setProperty("--bar", header.offsetHeight + "px");
    };
    mark();
    window.addEventListener("scroll", mark, { passive: true });
    window.addEventListener("resize", mark);
  }

  if (btn && panel) {
    const items = function () {
      return Array.from(panel.querySelectorAll("a"));
    };

    const open = function () {
      panel.hidden = false;
      document.documentElement.classList.add("menu-open");
      btn.setAttribute("aria-expanded", "true");
      btn.textContent = "Zatvori";
      window.requestAnimationFrame(function () {
        window.requestAnimationFrame(function () {
          panel.classList.add("is-open");
          const first = items()[0];
          if (first) first.focus();
        });
      });
    };

    const close = function (restore) {
      panel.classList.remove("is-open");
      btn.setAttribute("aria-expanded", "false");
      btn.textContent = "Sadržaj";
      document.documentElement.classList.remove("menu-open");
      const hide = function () {
        if (!panel.classList.contains("is-open")) panel.hidden = true;
      };
      panel.addEventListener("transitionend", hide, { once: true });
      window.setTimeout(hide, 240);
      if (restore) btn.focus();
    };

    btn.addEventListener("click", function () {
      if (btn.getAttribute("aria-expanded") === "true") close(false);
      else open();
    });

    document.addEventListener("keydown", function (event) {
      if (event.key === "Escape" && btn.getAttribute("aria-expanded") === "true") {
        close(true);
      }
    });

    panel.addEventListener("keydown", function (event) {
      if (event.key !== "Tab") return;
      const list = items();
      if (!list.length) return;
      const first = list[0];
      const last = list[list.length - 1];
      if (event.shiftKey && document.activeElement === first) {
        event.preventDefault();
        last.focus();
      } else if (!event.shiftKey && document.activeElement === last) {
        event.preventDefault();
        first.focus();
      }
    });

    panel.addEventListener("click", function (event) {
      if (event.target.closest("a")) close(false);
    });

    document.addEventListener("click", function (event) {
      if (btn.getAttribute("aria-expanded") !== "true") return;
      if (panel.contains(event.target) || btn.contains(event.target)) return;
      close(false);
    });
  }

  document.querySelectorAll("[data-notify]").forEach(function (form) {
    const input = form.querySelector("input[type='email']");
    const summary = form.querySelector("[data-summary]");
    const summaryText = form.querySelector("[data-summary-text]");
    const error = form.querySelector("[data-error]");
    const status = form.querySelector("[data-status]");
    const help = form.querySelector("[data-help]");
    if (!input || !summary || !error || !status || !help) return;

    const clear = function () {
      error.hidden = true;
      summary.hidden = true;
      input.removeAttribute("aria-invalid");
      input.setAttribute("aria-describedby", help.id);
    };

    input.addEventListener("input", function () {
      if (input.getAttribute("aria-invalid") === "true") clear();
    });

    form.addEventListener("submit", function (event) {
      event.preventDefault();
      const value = input.value.trim();
      const valid = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(value);
      status.textContent = "";
      if (!valid) {
        const empty = value.length === 0;
        const message = empty
          ? "Upiši email da te obavestimo."
          : "Upiši ispravnu adresu, na primer ime@domen.rs.";
        error.textContent = message;
        error.hidden = false;
        summary.hidden = false;
        summaryText.textContent = empty ? "Fali email." : "Email nije ispravan.";
        input.setAttribute("aria-invalid", "true");
        input.setAttribute("aria-describedby", help.id + " " + error.id);
        summary.focus();
        return;
      }
      clear();
      const subject = "InfoCash Akcelerator — obaveštenje";
      const body =
        "Molim obaveštenje kad krene nova grupa InfoCash Akceleratora.\n\nEmail: " +
        value;
      status.textContent =
        "Otvoren je mejl ka podrska@vladsdigital.com. Pošalji ga da te obavestimo kad krene nova grupa.";
      const mail = document.createElement("a");
      mail.href =
        "mailto:podrska@vladsdigital.com?subject=" +
        encodeURIComponent(subject) +
        "&body=" +
        encodeURIComponent(body);
      mail.click();
    });
  });
})();
