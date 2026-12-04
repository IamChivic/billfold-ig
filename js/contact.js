/* Contact form. The markup is a plain form that posts to Formspree, so it works
   with JavaScript switched off; this file only makes the same submit feel native —
   no page reload, an inline answer, and errors that stay next to the field.
   Nothing here runs unless you press send. */
(() => {
 const f = document.getElementById('cf');
 if (!f) return;
 const status = document.getElementById('cfStatus');
 const send = document.getElementById('cfSend');
 const action = (f.getAttribute('action') || '').trim();
 const say = (text, kind) => {
  if (!status) return;
  status.textContent = text;
  status.className = 'status' + (kind ? ' ' + kind : '');
 };

 /* A form pointing at a placeholder would look connected and quietly post nowhere,
    so refuse instead of pretending. The deny list matters: REPLACE_ME satisfies a
    plain "looks like an id" test, which is exactly how a fork would ship a form
    that accepts a message and drops it. */
 const PLACEHOLDER = /^(replace_?me|your_?form_?id|x{6,}|form_?id|example|todo)$/i;
 const id = (action.match(/^https:\/\/formspree\.io\/f\/([a-z0-9]{6,})$/i) || [])[1];
 if (!id || PLACEHOLDER.test(id)) {
  if (send) { send.disabled = true; send.textContent = 'Form not connected yet'; }
  say('This form has no Formspree endpoint configured, so it will not send. A fork sets it in one place: the action attribute on the form in contact.html. For now, use the GitHub link beside this button.', 'err');
  return;
 }

 /* Formspree sends people back here with ?sent=1 when JavaScript is off. */
 const url = new URL(location.href);
 if (url.searchParams.get('sent') === '1') {
  say('Thank you — your message was sent. If you asked a question, a reply will come to the address you gave.', 'ok');
  url.searchParams.delete('sent');
  history.replaceState(null, '', url.pathname + url.search + url.hash);
 }

 const markFields = (bad) => {
  f.querySelectorAll('[aria-invalid="true"]').forEach(el => el.removeAttribute('aria-invalid'));
  (bad || []).forEach(name => {
   const el = f.elements[name];
   if (el && el.setAttribute) el.setAttribute('aria-invalid', 'true');
  });
 };

 f.addEventListener('submit', async (event) => {
  event.preventDefault();
  if (send) { send.disabled = true; send.setAttribute('aria-busy', 'true'); }
  say('Sending…');

  try {
   const res = await fetch(action, {
    method: 'POST',
    body: new FormData(f),
    headers: { Accept: 'application/json' }
   });
   if (res.ok) {
    f.reset();
    markFields([]);
    say('Thank you — your message was sent. If you asked a question, a reply will come to the address you gave.', 'ok');
    if (send) send.textContent = 'Send another message';
    return;
   }
   /* Formspree reports field errors as {errors:[{field, message}]}. Show what it
      says rather than inventing our own wording, and flag the fields by name. */
   let detail = '';
   let fields = [];
   try {
    const data = await res.json();
    if (data && Array.isArray(data.errors) && data.errors.length) {
     detail = data.errors.map(e => e.message).filter(Boolean).join(' ');
     fields = data.errors.map(e => e.field).filter(Boolean);
    }
   } catch (_) { /* not JSON: fall through to the generic line */ }
   markFields(fields);
   say(detail || 'That did not go through. Check your details and try again — the form service returned ' + res.status + '.', 'err');
  } catch (_) {
   say('That did not send. You may be offline — the form needs a connection, even though the rest of Billfold does not. Try again, or open an issue on GitHub.', 'err');
  } finally {
   if (send) {
    send.disabled = false;
    send.removeAttribute('aria-busy');
    if (send.textContent === 'Sending…') send.textContent = 'Send message';
   }
   /* keep the answer inside the viewport on a phone with the keyboard up */
   if (status) status.scrollIntoView({ block: 'nearest' });
  }
 });
})();
