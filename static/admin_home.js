const show=document.getElementById('show');
const Nusers=document.getElementById('users');
show.addEventListener('click',async function(params) {
    params.preventDefault();
    let response =await fetch('/admin',['GET']);
    const data=await response.json();
    Nusers.textContent=data.Number;
})