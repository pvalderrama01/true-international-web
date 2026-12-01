{
  // Menú en pantallas angostas
  const menuBtn = document.querySelector('.menu-btn');
  const nav = document.getElementById('nav');
  if (menuBtn && nav) {
    const setOpen = (open) => {
      nav.classList.toggle('open', open);
      menuBtn.setAttribute('aria-expanded', String(open));
    };
    menuBtn.addEventListener('click', () => setOpen(!nav.classList.contains('open')));
    nav.addEventListener('click', (e) => { if (e.target.closest('a')) setOpen(false); });
    document.addEventListener('keydown', (e) => { if (e.key === 'Escape') setOpen(false); });
  }

  // Formulario de cotización: se envía a Netlify Forms; si no se puede, ofrece enviarlo por correo.
  const form = document.getElementById('qform');
  if (form) {
    const status = form.querySelector('.fstatus');
    const fallback = form.querySelector('.ffallback');
    const submit = form.querySelector('button[type="submit"]');
    const mailLink = fallback.querySelector('[data-mail]');
    const copyBtn = fallback.querySelector('[data-copy]');
    const copyLabel = copyBtn.textContent;
    let summary = '';

    const buildSummary = () => {
      const lines = [];
      for (const el of form.elements) {
        if (!el.name || el.type === 'hidden' || el.name === 'empresa_web' || !el.value.trim()) continue;
        const label = el.closest('label');
        const name = label ? label.firstChild.textContent.trim() : el.name;
        lines.push(name + ': ' + el.value.trim());
      }
      return lines.join('\n');
    };

    copyBtn.addEventListener('click', async () => {
      try {
        await navigator.clipboard.writeText(summary);
        copyBtn.textContent = form.dataset.copied;
        setTimeout(() => { copyBtn.textContent = copyLabel; }, 2500);
      } catch (err) {
        copyBtn.textContent = copyLabel;
      }
    });

    form.addEventListener('submit', async (e) => {
      e.preventDefault();
      if (!form.reportValidity()) return;
      fallback.hidden = true;
      status.textContent = form.dataset.sending;
      submit.disabled = true;
      let sent = false;
      try {
        const res = await fetch('/', {
          method: 'POST',
          headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
          body: new URLSearchParams(new FormData(form)).toString(),
        });
        sent = res.ok;
      } catch (err) {
        sent = false;
      }
      submit.disabled = false;
      if (sent) {
        form.reset();
        status.textContent = form.dataset.ok;
        return;
      }
      status.textContent = '';
      summary = buildSummary();
      mailLink.href = 'mailto:' + form.dataset.email +
        '?subject=' + encodeURIComponent(form.dataset.mailSubject) +
        '&body=' + encodeURIComponent(summary);
      fallback.hidden = false;
    });
  }
}
