function copyLink(url, name) {
    navigator.clipboard.writeText(url).then(() => {
        showToast(name + " havolasi nusxalandi!");
    }).catch(() => {
        showToast("Nusxalandi: " + url);
    });
}

function showToast(msg) {
    const toast = document.getElementById('toast');
    toast.innerText = msg;
    toast.style.display = 'block';
    setTimeout(() => {
        toast.style.display = 'none';
    }, 2500);
}