// Contact form.
// The site is static (no server of its own), so messages go to Formspree, which
// emails them to me. If the form has no action URL, it falls back to opening a
// ready-made email in the visitor's mail app.
for (const form of document.querySelectorAll("form.ask")) {
  form.addEventListener("submit", async (event) => {
    event.preventDefault();
    const value = (id) => (document.getElementById(id)?.value || "").trim();
    const to = form.dataset.email;
    const status = form.querySelector(".sent");
    const button = form.querySelector("button");
    const subject = `${value("f-kind")}: ${value("f-topic") || "website message"}`;
    const endpoint = form.getAttribute("action");
    const show = (message, ok) => {
      status.hidden = false;
      status.textContent = message;
      status.style.color = ok ? "" : "#ff8a8a";
    };

    if (!endpoint) {
      const body = `Name: ${value("f-name")}\nEmail: ${value("f-email")}\nInterested in: ${value("f-kind")}\n` +
                   `Course/company/project: ${value("f-topic")}\n\n${value("f-msg")}`;
      location.href = `mailto:${to}?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;
      show(`Your email app should open with this message ready. If it doesn't, write to ${to}.`, true);
      return;
    }

    const data = new FormData(form);
    data.append("_subject", subject);   // Formspree uses this as the email's subject line
    button.disabled = true;
    button.textContent = "Sending...";
    try {
      const response = await fetch(endpoint, { method: "POST", body: data, headers: { Accept: "application/json" } });
      if (!response.ok) throw new Error(`Formspree returned ${response.status}`);
      form.reset();
      show("Thanks! Your message is on its way. I usually reply within a day or two.", true);
    } catch (error) {
      show(`Sorry, that didn't send. Please email me at ${to} instead.`, false);
    } finally {
      button.disabled = false;
      button.textContent = "Send message";
    }
  });
}
