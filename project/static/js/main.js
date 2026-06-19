document.addEventListener("DOMContentLoaded", () => {
  const copyButtons = document.querySelectorAll("[data-copy-target]");

  copyButtons.forEach((button) => {
    button.addEventListener("click", async () => {
      const targetSelector = button.getAttribute("data-copy-target");
      const target = document.querySelector(targetSelector);

      if (!target) {
        return;
      }

      const text = target.innerText || target.textContent || "";

      try {
        await navigator.clipboard.writeText(text);
        const originalLabel = button.innerText;
        button.innerText = "Copied";
        setTimeout(() => {
          button.innerText = originalLabel;
        }, 1200);
      } catch (error) {
        console.error("Copy failed", error);
      }
    });
  });
});