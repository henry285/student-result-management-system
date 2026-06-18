(function(){
  const toggle = document.getElementById('theme-toggle');
  const current = localStorage.getItem('theme') || (window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light');
  if(current==='dark') document.documentElement.classList.add('dark'), document.body.classList.add('dark');
  if(toggle) toggle.addEventListener('click', ()=>{
    document.body.classList.toggle('dark');
    const theme = document.body.classList.contains('dark') ? 'dark' : 'light';
    localStorage.setItem('theme', theme);
  });
})();
