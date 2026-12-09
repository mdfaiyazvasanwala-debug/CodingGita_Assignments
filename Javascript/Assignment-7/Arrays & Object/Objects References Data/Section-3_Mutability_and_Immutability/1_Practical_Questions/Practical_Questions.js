// ===== Section 3: Immutability & Mutability =====

// ---------- Practical Questions ----------
console.log("--- P1 ---");
{
  const user = { name: "Meera" };
  user.name = "Ananya";
  console.log(user); // { name: 'Ananya' } -> objects are mutable
}
console.log("--- P2 ---");
{
  const colors = ["Red", "Blue"];
  colors.push("Green");
  console.log(colors); // [ 'Red', 'Blue', 'Green' ]
}
console.log("--- P3 ---");
{
  const student = { name: "Chetan", marks: 80 };
  Object.freeze(student);
  student.marks = 99;     // ignored
  student.city = "Pune";  // ignored
  console.log(student);   // { name: 'Chetan', marks: 80 }
}
console.log("--- P4 ---");
{
  const numbers = [10, 20, 30];
  Object.freeze(numbers);
  try {
    numbers.push(40); // frozen arrays throw TypeError on push
  } catch (e) {
    console.log("push failed:", e.message);
  }
  numbers[0] = 99; // ignored
  console.log(numbers); // [ 10, 20, 30 ]
}
