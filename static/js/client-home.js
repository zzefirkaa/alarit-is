console.log("client panel loaded");

document.querySelector(".logout").addEventListener("click", () => {
    localStorage.clear();
    sessionStorage.clear();
    window.location.href = "login.html";
});