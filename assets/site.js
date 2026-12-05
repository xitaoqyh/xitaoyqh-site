const menuButton = document.querySelector(".menu-toggle");
const nav = document.querySelector(".site-nav");

if (menuButton && nav) {
  menuButton.addEventListener("click", () => {
    const open = nav.classList.toggle("open");
    menuButton.setAttribute("aria-expanded", String(open));
  });

  nav.addEventListener("click", (event) => {
    if (event.target.closest("a")) {
      nav.classList.remove("open");
      menuButton.setAttribute("aria-expanded", "false");
    }
  });
}

document.querySelectorAll("video").forEach((video) => {
  video.muted = true;
  video.playsInline = true;
  const playPromise = video.play();
  if (playPromise?.catch) {
    playPromise.catch(() => {});
  }
});

const inquiryForm = document.querySelector("[data-inquiry-form]");
if (inquiryForm) {
  inquiryForm.addEventListener("submit", (event) => {
    event.preventDefault();
    const data = new FormData(inquiryForm);
    const language = document.documentElement.lang;
    const subject =
      language === "ru"
        ? "Запрос на упаковку — " + (data.get("product") || "")
        : "Packaging inquiry — " + (data.get("product") || "");
    const lines = [
      "Name: " + (data.get("name") || ""),
      "Company: " + (data.get("company") || ""),
      "Email: " + (data.get("email") || ""),
      "WhatsApp: " + (data.get("whatsapp") || ""),
      "Product: " + (data.get("product") || ""),
      "Quantity: " + (data.get("quantity") || ""),
      "",
      "Specification:",
      data.get("message") || "",
    ];
    const mailto =
      "mailto:xitaoqyh@gmail.com?subject=" +
      encodeURIComponent(subject) +
      "&body=" +
      encodeURIComponent(lines.join("\n"));
    window.location.href = mailto;
  });
}
