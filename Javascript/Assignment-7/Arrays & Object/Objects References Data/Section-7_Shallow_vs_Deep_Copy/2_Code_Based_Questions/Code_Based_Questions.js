// ===== Section 7: Shallow Copy vs Deep Copy =====

// ---------- Code-Based Questions ----------
console.log("--- C5 ---");
var original = { name: "Priya", address: { city: "Surat" } };
var shallow = Object.assign({}, original);
shallow.address.city = "Ahmedabad";
console.log(original.address.city); // Ahmedabad

console.log("--- C6 ---");
var original2 = { name: "Priya", address: { city: "Surat" } };
var deep = JSON.parse(JSON.stringify(original2));
deep.address.city = "Rajkot";
console.log(original2.address.city); // Surat
