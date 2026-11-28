/* OrçamentoCerto — JavaScript puro, sem dependências.
 *
 * Ponto único de configuração do link de pagamento.
 * Troque o valor abaixo pelo seu link real da Hotmart/Gumroad.
 * Enquanto estiver vazio, os botões de compra apontam para a seção #comprar
 * e um aviso de status é exibido (nenhuma venda é processada aqui).
 */
(function () {
  "use strict";

  // CONFIG: cole aqui o link de pagamento (Hotmart ou Gumroad).
  var CHECKOUT_URL = "";

  function isConfigured(url) {
    return typeof url === "string" && /^https:\/\//i.test(url.trim());
  }

  function applyCheckoutLink() {
    var buttons = document.querySelectorAll("[data-buy-link]");
    var status = document.getElementById("buy-status");

    if (!isConfigured(CHECKOUT_URL)) {
      if (status) {
        status.textContent =
          "Link de pagamento ainda não configurado. Defina CHECKOUT_URL em assets/app.js.";
      }
      return;
    }

    var url = CHECKOUT_URL.trim();
    buttons.forEach(function (btn) {
      btn.setAttribute("href", url);
      btn.setAttribute("rel", "noopener noreferrer");
      btn.target = "_blank";
    });
    if (status) {
      status.textContent = "Você será direcionado para a plataforma de pagamento do titular.";
    }
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", applyCheckoutLink);
  } else {
    applyCheckoutLink();
  }
})();