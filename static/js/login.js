function togglePassword() {
  const input = document.getElementById("password");
  const icon = document.querySelector(".toggle-password");

  if (input.type === "password") {
    input.type = "text";
    icon.classList.add("show");
  } else {
    input.type = "password";
    icon.classList.remove("show");
  }
}

const phone = document.getElementById("phone");

phone.addEventListener("input", e => {
  e.target.value = e.target.value.replace(/\D/g, '').slice(0, 12);
});