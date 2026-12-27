(() => {
  const translations = JSON.parse(document.getElementById('messages').textContent);
  const languages = ['zh-Hant', 'zh-Hans', 'en'];
  const key = 'jk0666.language';
  const picker = document.querySelector('.languages');
  const buttons = [...picker.querySelectorAll('button')];
  let language;
  function preferred() {
    try {
      const saved = localStorage.getItem(key);
      if (languages.includes(saved)) return saved;
    } catch {}
    for (const tag of navigator.languages || [navigator.language]) {
      if (/^zh(-|$)/i.test(tag)) {
        return /^zh-Hant\b/i.test(tag) || (!/^zh-Hans\b/i.test(tag) && /-(TW|HK|MO)\b/i.test(tag)) ? languages[0] : languages[1];
      }
      if (/^en(-|$)/i.test(tag)) return 'en';
    }
    return 'en';
  }
  const texts = [];
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  while (walker.nextNode()) {
    const node = walker.currentNode;
    if (node.parentElement.closest('script,style,.languages')) continue;
    const source = node.nodeValue;
    const phrase = source.trim();
    if (Object.hasOwn(translations, phrase)) texts.push({node,source,phrase});
  }
  const labels = [...document.querySelectorAll('[aria-label]')].map(el => [el,el.getAttribute('aria-label')]);
  function translate(phrase) {
    return translations[phrase]?.[languages.indexOf(language)-1] ?? phrase;
  }
  function apply(lang) {
    language = lang;
    document.documentElement.lang = lang;
    for (const {node,source,phrase} of texts) node.nodeValue = source.replace(phrase,translate(phrase));
    for (const [el,label] of labels) el.setAttribute('aria-label',translate(label));
    for (const b of buttons) b.setAttribute('aria-pressed',String(b.lang === lang));
    picker.setAttribute('aria-label', ['語言','语言','Language'][languages.indexOf(lang)]);
  }
  for (const b of buttons) b.addEventListener('click', () => {
    apply(b.lang);
    try { localStorage.setItem(key,b.lang); } catch {}
  });
  window.addEventListener('pageshow',e => { if (e.persisted) apply(preferred()); });
  window.addEventListener('storage',e => { if (e.key === key) apply(preferred()); });
  apply(preferred());
  const copy = document.querySelector('.copy');
  if (copy) {
    const url = copy.textContent.trim();
    let timer;
    copy.addEventListener('click',async () => {
      try {
        await navigator.clipboard.writeText(url);
        clearTimeout(timer);
        copy.firstChild.nodeValue = translate('已複製源地址');
        timer = setTimeout(() => copy.firstChild.nodeValue = url,1600);
      } catch { window.prompt(translate('複製源地址'),url); }
    });
  }
})();
