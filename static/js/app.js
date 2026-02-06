document.addEventListener("DOMContentLoaded", () => {
  // AOS (optional)
  if (window.AOS) {
    window.AOS.init({
      once: true,
      duration: 750,
      easing: "ease-out",
      offset: 90,
    });
  }

  // Sticky header shadow
  const header = document.querySelector(".header");
  const onScroll = () => {
    if (!header) return;
    header.classList.toggle("header--scrolled", window.scrollY > 8);
  };
  onScroll();
  window.addEventListener("scroll", onScroll, { passive: true });

  // Mobile nav
  const burger = document.querySelector("[data-burger]");
  const mobileNav = document.querySelector("[data-mobile-nav]");
  if (burger && mobileNav) {
    burger.addEventListener("click", () => {
      burger.classList.toggle("is-open");
      mobileNav.classList.toggle("is-open");
    });
    mobileNav.querySelectorAll("a").forEach((a) => {
      a.addEventListener("click", () => {
        burger.classList.remove("is-open");
        mobileNav.classList.remove("is-open");
      });
    });
  }

  // Swiper (optional)
  const swiperEl = document.querySelector(".swiper");
  if (swiperEl && window.Swiper) {
    new window.Swiper(".swiper", {
      loop: true,
      spaceBetween: 18,
      slidesPerView: 1.15,
      centeredSlides: false,
      autoplay: { delay: 3200, disableOnInteraction: false },
      pagination: { el: ".swiper-pagination", clickable: true },
      breakpoints: {
        640: { slidesPerView: 2.1 },
        1024: { slidesPerView: 3.1 },
      },
    });
  }

  // Counters
  const counterEls = document.querySelectorAll("[data-counter]");
  counterEls.forEach((el) => {
    const target = parseInt(el.getAttribute("data-counter"), 10);
    if (Number.isNaN(target)) return;

    let current = 0;
    const steps = 80;
    const step = Math.max(1, Math.floor(target / steps));

    const tick = () => {
      current += step;
      if (current >= target) current = target;
      el.textContent = current.toString();
      if (current < target) requestAnimationFrame(tick);
    };

    const io = new IntersectionObserver(
      (entries) => {
        for (const e of entries) {
          if (e.isIntersecting) {
            tick();
            io.disconnect();
            break;
          }
        }
      },
      { threshold: 0.4 }
    );

    io.observe(el);
  });

  // Hero parallax (optional)
  const hero = document.querySelector(".heroX");
  if (hero) {
    window.addEventListener(
      "scroll",
      () => {
        const y = window.scrollY || 0;
        hero.style.transform = `translateY(${Math.min(y * 0.02, 10)}px)`;
      },
      { passive: true }
    );
  }

  // Recruit modal
  (function initRecruitModal() {
    const modal = document.getElementById("recruitModal");
    if (!modal) return;

    const openBtn = document.querySelector("[data-open-recruit]");
    const closeEls = modal.querySelectorAll("[data-close-recruit]");
    const form = document.getElementById("recruitForm");

    let lastFocus = null;

    const focusables = () =>
      [...modal.querySelectorAll('a, button, input, textarea, select, [tabindex]:not([tabindex="-1"])')]
        .filter((el) => !el.disabled && el.offsetParent !== null);

    function openModal() {
      lastFocus = document.activeElement;
      modal.classList.add("is-open");
      modal.setAttribute("aria-hidden", "false");
      document.body.style.overflow = "hidden";

      const first = modal.querySelector("input, textarea, select, button");
      first && first.focus();
    }

    function closeModal() {
      modal.classList.remove("is-open");
      modal.setAttribute("aria-hidden", "true");
      document.body.style.overflow = "";
      lastFocus && lastFocus.focus();
    }

    if (openBtn) openBtn.addEventListener("click", openModal);
    closeEls.forEach((el) => el.addEventListener("click", closeModal));

    modal.addEventListener("mousedown", (e) => {
      // click outside dialog closes (backdrop)
      if (e.target === modal.querySelector(".rmodal__backdrop")) closeModal();
    });

    document.addEventListener("keydown", (e) => {
      if (!modal.classList.contains("is-open")) return;

      if (e.key === "Escape") {
        e.preventDefault();
        closeModal();
        return;
      }

      if (e.key === "Tab") {
        const els = focusables();
        if (!els.length) return;

        const first = els[0];
        const last = els[els.length - 1];

        if (e.shiftKey && document.activeElement === first) {
          e.preventDefault();
          last.focus();
        } else if (!e.shiftKey && document.activeElement === last) {
          e.preventDefault();
          first.focus();
        }
      }
    });

    if (window.__OPEN_RECRUIT_MODAL__ === true) openModal();

    // client-side required highlight (optional)
    if (form) {
      form.addEventListener("submit", (e) => {
        let ok = true;

        form.querySelectorAll(".field").forEach((f) => f.classList.remove("is-error"));

        form.querySelectorAll("input, textarea, select").forEach((el) => {
          if (el.hasAttribute("required")) {
            const v = (el.value || "").trim();
            if (!v) {
              ok = false;
              el.closest(".field")?.classList.add("is-error");
            }
          }
        });

        if (!ok) {
          e.preventDefault();
          const firstErr = form.querySelector(
            ".field.is-error input, .field.is-error textarea, .field.is-error select"
          );
          firstErr && firstErr.focus();
        }
      });
    }
  })();
});

document.addEventListener("DOMContentLoaded", () => {
  if (typeof Swiper === "undefined") return;

  const mainSel = ".mediaCineMain";
  const thumbsSel = ".mediaCineThumbs";

  const mainEl = document.querySelector(mainSel);
  if (!mainEl) return;

  const curEl = mainEl.querySelector(".cineFrac__cur");
  const totalEl = mainEl.querySelector(".cineFrac__total");
  const barEl = mainEl.querySelector(".cineProg__bar");

  const pad2 = (n) => String(n).padStart(2, "0");

  // Thumbs
  const thumbs = new Swiper(thumbsSel, {
    slidesPerView: "auto",
    spaceBetween: 10,
    watchSlidesProgress: true,
    freeMode: true,
  });

  // Main
  const swiper = new Swiper(mainSel, {
    loop: true,
    speed: 1100,
    effect: "fade",
    fadeEffect: { crossFade: true },
    autoplay: { delay: 4500, disableOnInteraction: false },
    navigation: {
      nextEl: ".cineNext",
      prevEl: ".cinePrev",
    },
    keyboard: { enabled: true },
    grabCursor: true,
    thumbs: { swiper: thumbs },
    on: {
      init(s) {
        const totalReal = s.slides.length - s.loopedSlides * 2;
        if (totalEl) totalEl.textContent = pad2(totalReal);
        if (curEl) curEl.textContent = pad2(s.realIndex + 1);
        if (barEl) barEl.style.width = "0%";
        requestAnimationFrame(() => {
          if (barEl) barEl.style.transition = `width ${s.params.autoplay.delay}ms linear`;
          if (barEl) barEl.style.width = "100%";
        });
      },
      slideChange(s) {
        if (curEl) curEl.textContent = pad2(s.realIndex + 1);
        if (barEl) {
          barEl.style.transition = "none";
          barEl.style.width = "0%";
          requestAnimationFrame(() => {
            barEl.style.transition = `width ${s.params.autoplay.delay}ms linear`;
            barEl.style.width = "100%";
          });
        }
      },
    },
  });

  /* ===== MEDIA EDITORIAL (scroll-driven) ===== */
(function initMediaEditorial() {
  const section = document.querySelector(".mediaEdit");
  if (!section) return;

  const stage = document.getElementById("mediaEditStage");
  const frames = stage ? [...stage.querySelectorAll(".mediaEdit__frame")] : [];
  if (!frames.length) return;

  const stepEl = document.getElementById("mediaStep");
  const totalEl = document.getElementById("mediaTotal");
  const dotsWrap = document.getElementById("mediaDots");

  const pad2 = (n) => String(n).padStart(2, "0");
  const total = frames.length;

  if (totalEl) totalEl.textContent = pad2(total);

  // dots
  if (dotsWrap) {
    dotsWrap.innerHTML = "";
    for (let i = 0; i < total; i++) {
      const d = document.createElement("span");
      d.className = "mediaEdit__dot" + (i === 0 ? " is-active" : "");
      dotsWrap.appendChild(d);
    }
  }
  const dots = dotsWrap ? [...dotsWrap.querySelectorAll(".mediaEdit__dot")] : [];

  const setActive = (idx) => {
    frames.forEach((f, i) => f.classList.toggle("is-active", i === idx));
    dots.forEach((d, i) => d.classList.toggle("is-active", i === idx));
    if (stepEl) stepEl.textContent = pad2(idx + 1);
  };

  let lastIdx = 0;
  let ticking = false;

  const update = () => {
    ticking = false;

    const rect = section.getBoundingClientRect();
    const vh = window.innerHeight || 1;

    // прогрес від 0 до 1 поки секція проходить екран
    const raw = (vh - rect.top) / (rect.height + vh);
    const p = Math.max(0, Math.min(0.999, raw));

    const idx = Math.min(total - 1, Math.floor(p * total));
    if (idx !== lastIdx) {
      lastIdx = idx;
      setActive(idx);
    }
  };

  const onScroll = () => {
    if (ticking) return;
    ticking = true;
    requestAnimationFrame(update);
  };

  update();
  window.addEventListener("scroll", onScroll, { passive: true });
  window.addEventListener("resize", onScroll);
})();

});

