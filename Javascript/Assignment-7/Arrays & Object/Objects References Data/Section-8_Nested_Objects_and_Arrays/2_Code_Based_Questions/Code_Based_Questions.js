// ===== Section 8: Nested Objects, Arrays of Objects & Complex Structures =====

// ---------- Code-Based Questions ----------
console.log("--- C5 ---");
var student5 = { name: "Rohan", address: { city: "Pune", pincode: 411001 } };
console.log(student5.address.city); // Pune
student5.address.city = "Mumbai";
console.log(student5.address.city); // Mumbai

console.log("--- C6 ---");
var students6 = [
  { name: "Meera", marks: 88 },
  { name: "Kabir", marks: 76 }
];
students6.push({ name: "Ananya", marks: 92 });
console.log(students6[2].name); // Ananya
