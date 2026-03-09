document.addEventListener("DOMContentLoaded",function(){

let buttons=document.querySelectorAll("button")

buttons.forEach(btn=>{

btn.addEventListener("click",function(){

btn.innerHTML="Processing..."

})

})

})