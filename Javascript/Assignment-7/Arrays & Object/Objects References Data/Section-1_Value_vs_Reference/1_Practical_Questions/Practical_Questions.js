// ===== Section 1: Reference Datatype & Value Datatype =====

// ---------- Practical Questions ----------
console.log("--- P1 ---");
{
  let score = 85;
  let newScore = score;
  newScore = 95;
  console.log("score:", score, "newScore:", newScore); // 85 95 (numbers are copied)
}
console.log("--- P2 ---");
{
  const student = { name: "Chetan", age: 21 };
  const temp = student;
  temp.name = "Rahul";
  console.log(student, temp); // both show name "Rahul" (same object)
}
console.log("--- P3 ---");
{
  const marks = [70, 80, 90];
  const copyMarks = marks;
  copyMarks.push(95);
  console.log(marks, copyMarks); // both [70,80,90,95]
}
console.log("--- P4 ---");
{
  let city = "Pune";
  let newCity = city;
  newCity = "Mumbai";
  console.log(city, newCity); // Pune Mumbai
}
