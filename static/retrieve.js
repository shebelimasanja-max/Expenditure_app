const process=document.getElementById('process');
const clear=document.getElementById('clear');
let date_=document.getElementById('date_');
let amount=document.getElementById('amount');
let category=document.getElementById('category');
let plan=document.getElementById('plan');
let error=document.getElementById('error');
process.addEventListener('click',async function(params) {
    params.preventDefault();
    let date=document.getElementById('date').value;
    const data_json={
        "date":date,
    }
    let response=await fetch('/retrieve_operations',{
        method:['POST'],
        headers:{
            "Content-Type":'application/json'
        },
        body:JSON.stringify(data_json)
    })
    const data=await response.json();
    date_.textContent=data.date;
    amount.textContent=data.amount;
    category.textContent=data.category;
    plan.textContent=data.plan;
    error.textContent=data.message;
    error.style.color="red";

});

clear.addEventListener('click', function(event){
    event.preventDefault();
    document.getElementById('date').value='';
    document.getElementById('date_').textContent='__________';
    document.getElementById('amount').textContent='__________';
    document.getElementById('plan').textContent='__________';
    document.getElementById('category').textContent='__________';
    document.getElementById('error').textContent='';
})