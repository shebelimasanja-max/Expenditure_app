const show=document.getElementById('show');
const Nusers=document.getElementById('users');
const Nmale=document.getElementById('Nmale')
const Nfemale=document.getElementById('Nfemale')
show.addEventListener('click',async function(params) {
    params.preventDefault();
    let response =await fetch('/admin',['GET']);
    const data=await response.json();
    Nusers.textContent=data.Number;
    Nmale.textContent=data.Nmale;
    Nfemale.textContent=data.Nfemale;
})