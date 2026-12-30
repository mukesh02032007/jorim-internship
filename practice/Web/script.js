const form = document.getElementById("contact-form");

function check(id, isValid) {
    const field = document.getElementById(id);
    const ok = isValid(field.value.trim());
    field.classList.toggle("is-invalid", !ok);
    return ok;
}

form.addEventListener("submit", (e) => {
    e.preventDefault();
    const results = [
        check("name", v => v !== ""),
        check("email", v => /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v)),
        check("message", v => v !== "")
    ];
    if (results.every(Boolean)) {
        alert("Looks good! (Nothing is sent yet.)");
        form.reset();
    }
});