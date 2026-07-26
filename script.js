const toggle = document.querySelector('.nav-toggle');
const nav = document.querySelector('#nav-principal');

function setMenu(open) {
  toggle.setAttribute('aria-expanded', String(open));
  toggle.querySelector('.sr-only').textContent = open ? 'Cerrar menú' : 'Abrir menú';
  nav.classList.toggle('is-open', open);
}

toggle.addEventListener('click', () => setMenu(toggle.getAttribute('aria-expanded') !== 'true'));
nav.addEventListener('click', event => { if (event.target.matches('a')) setMenu(false); });
document.addEventListener('keydown', event => { if (event.key === 'Escape') { setMenu(false); toggle.focus(); } });
