/* Share row for a post. Copy link is the one that always works locally; native
   share appears only where the browser has it. Everything else in the row is a
   plain <a> — no embedded widget, no iframe, no tracking pixel — so the page still
   makes zero requests to anyone until you choose to click one. */
(() => {
 const row = document.querySelector('.share');
 if (!row) return;
 const note = row.querySelector('[data-share-note]');
 const copy = row.querySelector('[data-share-copy]');
 /* The label lives in its own span: writing textContent on the button would delete
    the icon that now sits in front of it. */
 const copyLabel = copy && (copy.querySelector('[data-label]') || copy);
 const nativeBtn = row.querySelector('[data-share-native]');
 const canonical = document.querySelector('link[rel="canonical"]');
 const url = (canonical && canonical.href) || location.href;
 const say = (text) => { if (note) note.textContent = text; };

 if (copy) {
  /* Unhidden only once this script has run, so a browser with JS off never shows
     a button that cannot copy. */
  copy.hidden = false;
  copy.addEventListener('click', async () => {
   try {
    if (navigator.clipboard && window.isSecureContext) {
     await navigator.clipboard.writeText(url);
    } else {
     /* http:// or an old browser: the selection trick still works and is why the
        address is never copied silently from the wrong place. */
     const field = document.createElement('textarea');
     field.value = url;
     field.setAttribute('readonly', '');
     field.style.cssText = 'position:fixed;top:-1000px;left:-1000px';
     document.body.append(field);
     field.select();
     const ok = document.execCommand('copy');
     field.remove();
     if (!ok) throw new Error('copy refused');
    }
    copyLabel.textContent = 'Copied';
    say('Link copied to the clipboard.');
    setTimeout(() => { copyLabel.textContent = 'Copy link'; }, 2000);
   } catch (_) {
    /* Installed as an app there is no address bar to copy from, so the fallback has
       to hand the URL over rather than point at chrome that is not there. */
    say('Could not copy automatically. Select the address below and copy it.');
    if (!note) return;
    let field = note.parentElement.querySelector('.share-url');
    if (!field) {
     field = document.createElement('input');
     field.className = 'share-url';
     field.readOnly = true;
     field.setAttribute('aria-label', 'Post address');
     note.after(field);
    }
    field.value = url;
    field.focus();
    field.select();
   }
  });
 }

 if (nativeBtn && typeof navigator.share === 'function') {
  nativeBtn.hidden = false;
  nativeBtn.addEventListener('click', () => {
   navigator.share({ title: document.title, url }).catch(() => { /* dismissed */ });
  });
 }
})();
