const form = document.querySelector('form');
const aviso = form.querySelector('output');

form.addEventListener('invalid', () => {
  aviso.textContent = 'Preencha os campos com o apelido e o código de teste.';
}, true);
form.addEventListener('input', () => { aviso.textContent = ''; });
form.addEventListener('submit', event => {
  event.preventDefault();
  form.reset();
  aviso.textContent = 'Entrada simulada com sucesso. Nenhum dado foi salvo.';
});
