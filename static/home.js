const submit=document.getElementById('submit');
const clear=document.getElementById('clear');
const message=document.getElementById('response')

submit.addEventListener('click',async function(params) {
    params.preventDefault();
    let date=document.getElementById('date').value;
    let category=document.getElementById('category').value;
    let amount=document.getElementById('amount').value;
    let plan=document.getElementById('plan').value;
    const data_json={
        "date":date,
        "category":category,
        "amount":amount,
        "plan":plan
    }
    let response=await fetch('/record_expenditure',{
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
    document.getElementById('date').value='';
    document.getElementById('category').value='';
    document.getElementById('amount').value='';
    document.getElementById('plan').value='YES';
    document.getElementById('response').textContent='';
})