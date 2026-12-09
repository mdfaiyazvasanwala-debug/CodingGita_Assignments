// ===== Section 4: Useful Object Built-in Methods =====

// ---------- Practical Questions ----------
console.log("--- P1 ---");
const student = { name: "Chetan", age: 21, course: "JavaScript" };
console.log(Object.keys(student)); // [ 'name', 'age', 'course' ]

console.log("--- P2 ---");
const laptop = { brand: "Dell", ram: 16, price: 55000 };
console.log(Object.values(laptop)); // [ 'Dell', 16, 55000 ]

console.log("--- P3 ---");
const pet = { type: "Dog", name: "Bruno", age: 3 };
for (const [key, value] of Object.entries(pet)) {
  console.log(key + ": " + value);
}

console.log("--- P4 ---");
const o1 = { a: 1, b: 2 };
const o2 = { c: 3, d: 4 };
const merged = Object.assign({}, o1, o2);
console.log(merged); // { a: 1, b: 2, c: 3, d: 4 }
