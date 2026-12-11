const create=document.getElementById('create');
const clear=document.getElementById('clear');
let message=document.getElementById('response');
create.addEventListener('click',async function(params) {
    params.preventDefault();
    let userName=document.getElementById('user_name').value;
    let password=document.getElementById('password').value;
    let gender=document.getElementById('gender').value;
    const data_json={
        "user_name":userName,
        "password":password,
        "gender":gender
    }
    let response=await fetch('/create_acc',{
        method:['POST'],
        headers:{
            "Content-Type":'application/json'
        },
        body:JSON.stringify(data_json)
    })
    const data=await response.json();
    message.textContent=data.message;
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
document.getElementById('user_name').addEventListener('click',function(event){
    event.preventDefault();
    document.getElementById('user_name').style.backgroundColor="grey";
})
