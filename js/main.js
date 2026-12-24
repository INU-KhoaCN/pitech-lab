/* PitechLab - bản tĩnh: toàn bộ tương tác bằng JavaScript thuần */
(function () {
  "use strict";

  const $ = (sel, root = document) => root.querySelector(sel);
  const $$ = (sel, root = document) => Array.from(root.querySelectorAll(sel));
  const go = (url) => { if (url && url !== "#") window.location.href = url; };
  const store = {
    get: (k) => { try { return localStorage.getItem(k); } catch (_) { return null; } },
    set: (k, v) => { try { localStorage.setItem(k, v); } catch (_) {} },
  };

  const MENU = {
    "Trang Chủ": "index.html",
    "Giới thiệu": "about.html",
    "Tầm nhìn sứ mệnh": "about.html",
    "Đội ngũ": "team.html",
    "Đối tác": "doi-tac.html",
    "Hoạt động nghiên cứu khoa học": "nghien-cuu.html",
    "Sản phẩm phần mềm": "san-pham.html",
    "Thực tập CNTT": "training-software-development.html",
    "Đào tạo": "dao-tao.html",
    "Các sự kiện": "blog.html",
    "Liên hệ": "contact.html",
  };
  const ADMIN = {
    "/admin": "admin.html",
    "/admin/courses": "admin-courses.html",
    "/admin/news": "admin-news.html",
    "/admin/contacts": "admin-contacts.html",
    "/admin/internship-applications": "admin-internship-applications.html",
    "/admin/users": "admin-users.html",
  };

  function toast(message) {
    let box = $("#static-toast");
    if (!box) {
      box = document.createElement("div");
      box.id = "static-toast";
      box.setAttribute("role", "status");
      document.body.appendChild(box);
    }
    box.textContent = message;
    box.classList.add("show");
    clearTimeout(box.timer);
    box.timer = setTimeout(() => box.classList.remove("show"), 2600);
  }

  /* ---------- Dark mode ---------- */
  function setDark(on) {
    document.body.classList.toggle("dark-mode", on);
    $$(".darkmode-switch").forEach((s) => s.classList.toggle("is-checked", on));
    store.set("darkMode", String(on));
  }

  /* ---------- Menu mobile ---------- */
  function toggleMobileMenu() {
    const nav = $("#navbar");
    const tpl = $("#tpl-mobile");
    if (!nav || !tpl) return;
    const open = $(".mobile-panel", nav);
    if (open) open.remove();
    else nav.appendChild(tpl.content.cloneNode(true));
    nav.classList.toggle("is-open", !open);
    document.body.classList.toggle("mobile-menu-open", !open);
  }

  /* ---------- Banner trang chủ ---------- */
  function initBanner() {
    const slides = $$(".banner-slide");
    const dots = $$(".slide-indicators span");
    if (slides.length < 2) return;
    let index = Math.max(0, slides.findIndex((s) => s.classList.contains("active")));
    const show = (i) => {
      index = (i + slides.length) % slides.length;
      slides.forEach((s, n) => s.classList.toggle("active", n === index));
      dots.forEach((d, n) => d.classList.toggle("active", n === index));
    };
    let timer = setInterval(() => show(index + 1), 5000);
    dots.forEach((d, i) => d.addEventListener("click", () => {
      clearInterval(timer);
      show(i);
      timer = setInterval(() => show(index + 1), 5000);
    }));
  }

  /* ---------- Slider đánh giá ---------- */
  function initTestimonials() {
    const track = $(".slider-container");
    const dots = $$(".slider-dots .dot");
    if (!track || !dots.length || !document.body.dataset.slides) return;
    const styles = JSON.parse(document.body.dataset.slides);
    let index = 0;
    const show = (i) => {
      index = (i + dots.length) % dots.length;
      track.setAttribute("style", styles[index] || "");
      dots.forEach((d, n) => d.classList.toggle("active", n === index));
    };
    dots.forEach((d, i) => d.addEventListener("click", () => show(i)));
    $(".control-btn.prev")?.addEventListener("click", () => show(index - 1));
    $(".control-btn.next")?.addEventListener("click", () => show(index + 1));
    setInterval(() => show(index + 1), 5000);
  }

  /* ---------- Lọc khóa học ---------- */
  function initCourseFilter() {
    const cards = $$(".courses-grid > [data-cat]");
    if (!cards.length) return;
    const cats = ["all", "backend", "frontend", "mobile", "fundamentals"];
    const prices = ["all", "free", "paid"];
    const catBtns = $$(".category-filter-btn");
    const priceBtns = $$(".price-option");
    const input = $(".search-input");
    let cat = "all", price = "all";
    const apply = () => {
      const q = (input?.value || "").trim().toLowerCase();
      let shown = 0;
      cards.forEach((c) => {
        const ok = (cat === "all" || c.dataset.cat === cat) &&
          (price === "all" || c.dataset.price === price) &&
          c.textContent.toLowerCase().includes(q);
        c.style.display = ok ? "" : "none";
        if (ok) shown++;
      });
      const summary = $(".courses-summary .summary-item");
      if (summary) summary.innerHTML = "<span>Tìm thấy:</span> " + shown + " khóa học";
    };
    catBtns.forEach((b, i) => b.addEventListener("click", () => {
      cat = cats[i];
      catBtns.forEach((x) => x.classList.toggle("active", x === b));
      apply();
    }));
    priceBtns.forEach((b, i) => b.addEventListener("click", () => {
      price = prices[i];
      priceBtns.forEach((x) => x.classList.toggle("active", x === b));
      apply();
    }));
    input?.addEventListener("input", apply);
  }

  /* ---------- Danh mục & tìm kiếm blog ---------- */
  function initBlog() {
    const tabs = $$(".topic-tabs button");
    const shell = $(".blog-shell");
    if (!shell) return;
    const search = () => {
      const q = ($(".blog-search input")?.value || "").trim().toLowerCase();
      $$(".spotlight-main, .side-story, .article-card").forEach((c) => {
        c.style.display = c.textContent.toLowerCase().includes(q) ? "" : "none";
      });
    };
    tabs.forEach((tab, i) => tab.addEventListener("click", () => {
      const tpl = $("#tpl-tab-" + i);
      if (!tpl) return;
      tabs.forEach((t) => t.classList.toggle("active", t === tab));
      $$(":scope > :not(.topic-bar):not(template)", shell).forEach((e) => e.remove());
      shell.appendChild(tpl.content.cloneNode(true));
      search();
    }));
    $(".blog-search input")?.addEventListener("input", search);
  }

  /* ---------- Chương trong chi tiết khóa học ---------- */
  function initCurriculum() {
    const headers = $$(".curriculum-section > .section-header");
    const allBtn = $(".btn-toggle-all");
    if (!headers.length) return;
    const setOpen = (header, open) => {
      const list = header.parentElement.querySelector(".section-lessons");
      if (list) list.style.display = open ? "" : "none";
    };
    const isOpen = (header) => header.parentElement.querySelector(".section-lessons")?.style.display !== "none";
    headers.forEach((h) => h.addEventListener("click", () => setOpen(h, !isOpen(h))));
    allBtn?.addEventListener("click", () => {
      const open = headers.some((h) => !isOpen(h));
      headers.forEach((h) => setOpen(h, open));
      allBtn.textContent = open ? "Thu gọn tất cả" : "Mở rộng tất cả";
    });
  }

  /* ---------- Click chung (dùng event delegation) ---------- */
  /* ---------- Đội ngũ: hồ sơ khoa học ---------- */
  let lastFocus = null;
  function openProfile(i) {
    const tpl = $("#tpl-modal-" + i);
    if (!tpl) return;
    $(".tpq-modal")?.remove();
    lastFocus = document.activeElement;
    document.body.appendChild(tpl.content.cloneNode(true));
    document.body.style.overflow = "hidden";
    $(".tpq-modal .tpq-close")?.focus();
  }
  function closeProfile() {
    const m = $(".tpq-modal");
    if (!m) return;
    m.remove();
    document.body.style.overflow = "";
    lastFocus?.focus?.();
  }
  document.addEventListener("keydown", (event) => {
    if (event.key === "Escape") return closeProfile();
    const card = event.target.closest?.(".tpq-card[data-modal]");
    if (card && (event.key === "Enter" || event.key === " ")) {
      event.preventDefault();
      openProfile(card.dataset.modal);
    }
  });

  document.addEventListener("click", (event) => {
    const t = event.target;
    const hit = (sel) => t.closest(sel);
    let el;

    // Đội ngũ: modal hồ sơ
    if (hit(".tpq-close") || t.classList.contains("tpq-modal")) {
      return closeProfile();
    }
    el = hit("[data-modal]");
    if (el) return openProfile(el.dataset.modal);

    if (hit(".mobile-menu-btn")) return toggleMobileMenu();
    if (hit(".darkmode-switch")) {
      event.preventDefault();
      return setDark(!document.body.classList.contains("dark-mode"));
    }

    // Menu desktop + mobile
    el = hit(".nav-link, .submenu-link, .submenu-link-2, .mobile-nav-link, .mobile-submenu-link");
    if (el) {
      const label = el.textContent.trim();
      const item = el.closest(".submenu-item, .nav-item, .mobile-nav-item, li");
      const sub = el.classList.contains("mobile-submenu-link")
        ? el.parentElement.querySelector(":scope > .mobile-submenu")
        : item?.querySelector(":scope > .submenu, :scope > .submenu-2, :scope > .mobile-submenu");
      if (sub) {
        event.preventDefault();
        const open = !sub.classList.contains("active");
        sub.classList.toggle("active", open);
        el.classList.toggle("active", open);
        return;
      }
      if (MENU[label]) { event.preventDefault(); return go(MENU[label]); }
      return;
    }
    $$(".submenu.active").forEach((s) => s.classList.remove("active"));

    // Tài khoản

    // Nút nổi
    if (hit("#upPageBtn")) return window.scrollTo({ top: 0, behavior: "smooth" });
    if (hit("#contactEmailBtn, #contactPhoneBtn")) return go("contact.html");

    // Đăng nhập / đăng ký
    el = hit(".btn-icon");
    if (el) {
      const input = el.parentElement.querySelector("input");
      if (input) input.type = input.type === "password" ? "text" : "password";
      return;
    }
    if (hit(".btn-google")) return toast("Bản tĩnh: không kết nối Google.");
    el = hit("button.btn-secondary, .auth-footer a, .auth-switch a");
    if (el && el.tagName === "BUTTON" && /Đăng nhập/.test(el.textContent)) return go("login.html");

    // Thẻ có liên kết
    el = hit("[data-href]");
    if (el) return go(el.dataset.href);

    // Menu khu quản trị
    el = hit(".ant-menu-item[data-menu-id]");
    if (el) {
      const id = el.dataset.menuId.toLowerCase();
      if (ADMIN[id]) return go(ADMIN[id]);
    }
    if (hit(".sider-header")) return go("admin.html");
    el = hit(".sider-action");
    if (el) return go(el.classList.contains("sider-action--danger") ? "index.html" : "admin-settings.html");

    // Các nút cần máy chủ
    el = hit("button, .ant-btn, .el-button");
    if (el && !el.closest("form, .slider-controls, .category-filters, .topic-tabs") && el.type !== "submit" &&
        !el.matches(".btn-toggle-all, .ant-switch")) {
      toast("Bản tĩnh: chức năng này cần máy chủ.");
    }
  });

  // Trang tĩnh không có máy chủ: biểu mẫu mở ứng dụng email với nội dung đã điền sẵn.
  const EMAIL = "innotech.ai.solution@gmail.com";
  document.addEventListener("submit", (event) => {
    event.preventDefault();
    const form = event.target;
    const lines = [];
    $$("input, select, textarea", form).forEach((field) => {
      if (field.type === "checkbox" || field.type === "radio" ? !field.checked : !field.value.trim()) return;
      const label = field.id && $(`label[for="${field.id}"]`, form);
      const name = (label ? label.textContent : field.placeholder || field.name || "").replace(/\*/g, "").trim();
      const value = field.tagName === "SELECT" ? field.selectedOptions[0]?.textContent.trim() : field.value.trim();
      lines.push(name ? `${name}: ${value}` : value);
    });
    if (!lines.length) return toast("Hãy điền thông tin trước khi gửi.");
    const subject = form.closest(".newsletter-section, .newsletter-form") || form.classList.contains("newsletter-form")
      ? "Đăng ký nhận tin" : location.pathname.includes("training") ? "Đăng ký thực tập" : "Liên hệ từ website";
    location.href = `mailto:${EMAIL}?subject=${encodeURIComponent(subject + " Pitech Lab")}&body=${encodeURIComponent(lines.join("\n"))}`;
    toast("Đang mở ứng dụng email để gửi thông tin.");
  });

  // Ảnh không tải được thì thay bằng nền màu, không hiện biểu tượng ảnh hỏng.
  document.addEventListener("error", (event) => {
    if (event.target.tagName === "IMG") event.target.classList.add("img-missing");
  }, true);

  // Đánh dấu mục menu của trang hiện tại
  const current = location.pathname.split("/").pop() || "index.html";
  $$(".nav-menu > .nav-item").forEach((item) => {
    const link = $(":scope > .nav-link", item);
    const labels = [link, ...$$(".submenu-link", item)].map((a) => a.textContent.trim());
    const active = labels.some((label) => MENU[label] === current);
    item.classList.toggle("active", active);
    link.classList.toggle("active", active);
  });

  if (store.get("darkMode") === "true") setDark(true);
  initBanner();
  initTestimonials();
  initCourseFilter();
  initBlog();
  initCurriculum();

  const nav = $("#navbar");
  if (nav) {
    const onScroll = () => nav.classList.toggle("is-scrolled", window.scrollY > 8);
    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();
  }
})();
