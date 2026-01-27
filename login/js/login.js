const $submit = document.getElementById('submit'),
    $password = document.getElementById('password'),
    $username = document.getElementById('username'),
    $visible = document.getElementById('visible');

$visible.addEventListener('change', (e) => {
    if (e.target === $visible) {
        if ($visible.checked === false) $password.type = 'password';
        else $password.type = 'Text';
    }
});

$submit.addEventListener('click', (e) => {
       e.preventDefault(); 
    if (e.target === $submit) {
        if ($password.value !== '' && $username.value !== '') {
        
            window.location.href = './html/home.html';
           return 
        }
    }
})