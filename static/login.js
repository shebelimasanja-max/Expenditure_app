const proceed=document.getElementById('proceed');
const clear=document.getElementById('clear');
let message=document.getElementById('response');
proceed.addEventListener('click',async function(params) {
    params.preventDefault();
    let userName=document.getElementById('user_name').value;
    let password=document.getElementById('password').value;
    let user=document.getElementById('login_role').value;
    const data_json={
        "user_name":userName,
        "password":password,
        "user":user
    }
    let response=await fetch('/login_acc',{
        method:['POST'],
        headers:{
            "Content-Type":'application/json'
        },
        body:JSON.stringify(data_json)
    })
    const data=await response.json();
    if (data.success){
        window.location.href=data.redirect_url;
    }
    else{
        message.textContent=data.message;
    message.style.color='green';
    } 
});

clear.addEventListener('click', function(event){
    event.preventDefault();
    document.getElementById('user_name').value='';
    document.getElementById('password').value='';
    message.textContent='';
    document.getElementById('tooglepassword').textContent="show";

})

const toggle=document.getElementById('tooglepassword')
toggle.addEventListener('click',function(event){
    const password=document.getElementById('password').value;
    const username=document.getElementById('user_name').value;
    if ((password.length)>0 & (username.length)>0){
        const type=document.getElementById('password').type;
        if (type=="password"){
            document.getElementById('password').type="text";
            toggle.textContent="hide";
        }
        else{
            document.getElementById('password').type="password";
            toggle.textContent="show";
        }
    }
    else{
        return
    }
})

const main=document.getElementById('main');
const sidebar=document.getElementById('sidebar');
const icon=document.getElementById('sidebar_svg');
const hide=document.getElementById('hide_sidebar');

main.addEventListener('click',function(event){
    event.preventDefault();
    sidebar.style.display='none';
    main.style.marginLeft="25px";
})

icon.addEventListener('click',function(event){
    event.preventDefault();
    sidebar.style.display='block';
    main.style.marginLeft="322px";
})

hide.addEventListener('click',function(event){
    event.preventDefault();
    sidebar.style.display='none';
    main.style.marginLeft="25px";
})

document.getElementById('user_name').addEventListener('click',function(event){
    event.preventDefault();
    document.getElementById('user_name').style.backgroundColor="grey";
})