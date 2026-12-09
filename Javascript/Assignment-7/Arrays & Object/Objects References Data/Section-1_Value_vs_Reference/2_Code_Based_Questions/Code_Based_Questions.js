// ===== Section 1: Reference Datatype & Value Datatype =====

// ---------- Code-Based Questions ----------
console.log("--- C5 ---");
var a = 40;
var b = a;
b = 60;
console.log(a); // 40
console.log(b); // 60
// Reason: numbers are value types. `b = a` copies the value 40, so changing b does not affect a.

console.log("--- C6 ---");
var obj1 = { name: "Priya" };
var obj2 = obj1;
obj2.name = "Sneha";
console.log(obj1.name); // Sneha
// Reason: obj1 and obj2 hold the same reference, so both point to one object.
