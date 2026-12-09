// ===== Section 8: Nested Objects, Arrays of Objects & Complex Structures =====

// ---------- Practical Questions ----------
console.log("--- P1 ---");
const student = { name: "Chetan", address: { city: "Pune", pincode: 411001 } };
console.log(student.address.city); // Pune

console.log("--- P2 ---");
const students = [
  { name: "Meera", marks: 88 },
  { name: "Kabir", marks: 76 },
  { name: "Ravi", marks: 69 }
];
console.log(students[1].name); // Kabir

console.log("--- P3 ---");
students.push({ name: "Ananya", marks: 92 });
students[0].marks = 90;
console.log(students);

console.log("--- P4 ---");
const batch = {
  batchName: "JS-Morning",
  students: [{ name: "Asha", marks: 80 }, { name: "Dev", marks: 72 }]
};
console.log(batch.students[0].name); // Asha
