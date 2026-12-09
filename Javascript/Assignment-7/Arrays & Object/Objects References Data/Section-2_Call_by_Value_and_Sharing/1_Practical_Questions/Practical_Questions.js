// ===== Section 2: Call by Value & Call by Reference (Call by Sharing) =====

// ---------- Practical Questions ----------
console.log("--- P1 ---");
function updateNumber(n) {
  n = 100;
}
let value = 10;
updateNumber(value);
console.log(value); // 10

console.log("--- P2 ---");
function updateStudent(s) {
  s.marks = 95;
}
const stu = { name: "Chetan", marks: 70 };
updateStudent(stu);
console.log(stu); // { name: 'Chetan', marks: 95 }

console.log("--- P3 ---");
function addSubject(arr) {
  arr.push("JavaScript");
}
const subjects = ["HTML", "CSS"];
addSubject(subjects);
console.log(subjects); // [ 'HTML', 'CSS', 'JavaScript' ]

console.log("--- P4 ---");
function reassign(o) {
  o = { name: "New Object" }; // only the local parameter now points elsewhere
}
const original = { name: "Original" };
reassign(original);
console.log(original); // { name: 'Original' } -> unchanged
