// ===== Section 6: JSON =====

// ---------- Code-Based Questions ----------
console.log("--- C5 ---");
var student = { name: "Sneha", marks: 91 };
var str = JSON.stringify(student);
console.log(str); // {"name":"Sneha","marks":91}

console.log("--- C6 ---");
var jsonText = '{"name":"Ravi","age":23}';
var obj = JSON.parse(jsonText);
console.log(obj.name); // Ravi
