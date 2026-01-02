document.addEventListener('DOMContentLoaded',()=>{
    let show = document.getElementById("seepass")
    let pass = document.getElementById('pass')
    let labpass = document.getElementById('labpass')

    
    show.addEventListener('click',(e)=>{
        if (show.checked == true){
            pass.type = 'text'
            labpass.innerHTML = '<i class="bi bi-eye-slash"></i>'
            
        }else{
            pass.type = 'password'
            labpass.innerHTML = '<i class="bi bi-eye"></i>'
        }
    })
})