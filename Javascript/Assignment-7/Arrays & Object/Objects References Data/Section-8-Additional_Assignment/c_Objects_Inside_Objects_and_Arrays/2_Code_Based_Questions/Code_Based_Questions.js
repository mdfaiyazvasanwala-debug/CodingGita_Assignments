// ===== Section 8 (Additional) - c. Objects Inside Objects and Arrays =====

console.log("--- C4 ---");
var college = {
  name: "Code Institute",
  batches: [{ id: "A1", strength: 30 }, { id: "B1", strength: 25 }]
};
college.batches[1].strength = 28;
console.log(college.batches[1].id);       // B1
console.log(college.batches[1].strength); // 28

console.log("--- C5 ---");
var platform = {
  name: "LearnHub",
  courses: [
    { title: "Python", duration: 40 },
    { title: "Java", duration: 50 },
    { title: "C++", duration: 45 }
  ]
};
var total = 0;
for (var i = 0; i < platform.courses.length; i++) {
  total += platform.courses[i].duration;
}
console.log(total); // 135

// ---------- Extra Mixed Questions (Filtering & Sorting) ----------
