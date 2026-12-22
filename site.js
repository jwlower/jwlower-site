// Contact form.
// The site is static (no server of its own), so messages go to Formspree, which
// emails them to me. If the form has no action URL, it falls back to opening a
// ready-made email in the visitor's mail app.
//
// How to read this file:
// This is the only JavaScript on the site, and it runs in the visitor's browser,
// not when the site is built. The browser reads the HTML and turns it into a tree
// of objects called the DOM (Document Object Model). JavaScript can find things
// in that tree, listen for events like clicks and form submissions, and change
// what's on the page.
//
// document.querySelectorAll("form.ask") finds every <form> with class "ask"
// (CSS selector syntax, the same as in styles.css). There's one per page, but a
// loop means it would still work if there were more.
for (const form of document.querySelectorAll("form.ask")) {
  // addEventListener("submit", ...) says: when this form is submitted, run this
  // function instead of doing nothing special. The function is written as an
  // arrow function, (event) => { ... }, and marked async so it can use `await`
  // further down to wait for the network without freezing the page.
  form.addEventListener("submit", async (event) => {
    // By default, submitting a form loads a whole new page. preventDefault()
    // stops that, so we can send the message in the background instead.
    event.preventDefault();
    // A tiny helper: get the trimmed text of the field with this id. The ?.
    // ("optional chaining") stops a crash if the element doesn't exist, and
    // || "" turns a missing value into an empty string.
    const value = (id) => (document.getElementById(id)?.value || "").trim();
    // data-email="..." on the form shows up in JavaScript as form.dataset.email.
    const to = form.dataset.email;
    const status = form.querySelector(".sent");
    const button = form.querySelector("button");
    // Template literals use backticks, and ${...} drops a value into the text,
    // just like f-strings in Python.
    const subject = `${value("f-kind")}: ${value("f-topic") || "website message"}`;
    const endpoint = form.getAttribute("action");
    // Shows a message under the button. The status paragraph has role="status"
    // in the HTML, so screen readers read the message out when it changes.
    const show = (message, ok) => {
      status.hidden = false;
      status.textContent = message;
      status.style.color = ok ? "" : "#ff8a8a";
    };

    // Fallback: with no Formspree address, build a mailto: link instead. Setting
    // location.href to it opens the visitor's email app with the message filled
    // in. encodeURIComponent makes spaces, line breaks and symbols safe to put in
    // a link. \n inside the strings is a line break.
    if (!endpoint) {
      const body = `Name: ${value("f-name")}\nEmail: ${value("f-email")}\nInterested in: ${value("f-kind")}\n` +
                   `Course/company/project: ${value("f-topic")}\n\n${value("f-msg")}`;
      location.href = `mailto:${to}?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;
      show(`Your email app should open with this message ready. If it doesn't, write to ${to}.`, true);
      return;
    }

    // FormData collects every field in the form (using each input's name), ready
    // to send. We add one extra field for the email's subject line.
    const data = new FormData(form);
    data.append("_subject", subject);   // Formspree uses this as the email's subject line
    // Disable the button while sending, so a double click can't send it twice.
    button.disabled = true;
    button.textContent = "Sending...";
    // try / catch / finally: run the risky network code in `try`. If anything
    // goes wrong (no internet, Formspree is down), JavaScript jumps to `catch`.
    // `finally` runs either way, so the button always comes back.
    try {
      // fetch() sends an HTTP request. `await` pauses this function (not the
      // whole page) until the reply arrives. The Accept header asks Formspree to
      // answer with JSON instead of redirecting to a "thanks" web page.
      const response = await fetch(endpoint, { method: "POST", body: data, headers: { Accept: "application/json" } });
      // response.ok is true for success codes (200 to 299). Anything else, we
      // treat as an error by throwing one, which jumps straight to `catch`.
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
