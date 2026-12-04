(function () {
  "use strict";

  const contact = document.querySelector(".wa-float");
  const targets = Array.from(document.querySelectorAll(
    ".product-card-heading .badge, .product-price-row, .detail-price-block, .buy-grid .stack"
  ));
  if (!contact || !targets.length) return;

  const mobile = window.matchMedia("(max-width: 768px)");
  let scheduled = false;

  function update() {
    scheduled = false;
    const bubble = contact.getBoundingClientRect();
    const overlaps = mobile.matches && targets.some((target) => {
      const area = target.getBoundingClientRect();
      return area.left < bubble.right && area.right > bubble.left &&
        area.top < bubble.bottom && area.bottom > bubble.top;
    });
    contact.classList.toggle("product-overlap", overlaps);
  }

  function schedule() {
    if (scheduled) return;
    scheduled = true;
    window.requestAnimationFrame(update);
  }

  window.addEventListener("scroll", schedule, { passive: true });
  window.addEventListener("resize", schedule);
  window.addEventListener("load", schedule);
  window.addEventListener("pageshow", schedule);
  update();
}());
