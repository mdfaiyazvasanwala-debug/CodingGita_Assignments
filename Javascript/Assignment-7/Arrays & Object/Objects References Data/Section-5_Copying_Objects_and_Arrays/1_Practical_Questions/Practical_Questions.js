// ===== Section 5: Copying Objects & Arrays =====

// ---------- Practical Questions ----------
console.log("--- P1 ---");
{
  const s1 = { name: "Chetan", marks: 80 };
  const copy = Object.assign({}, s1);
  copy.marks = 95;
  console.log(s1, copy); // s1 marks 80, copy marks 95
}
console.log("--- P2 ---");
{
  const original = { name: "Priya", age: 20 };
  const copy = { ...original };
  copy.name = "Sneha";
  console.log(original, copy);
}
console.log("--- P3 ---");
{
  const arr1 = [10, 20, 30];
  const copy = arr1.slice();
  copy.push(40);
  console.log(arr1, copy); // [10,20,30] [10,20,30,40]
}
console.log("--- P4 ---");
{
  const arr = [1, 2, 3];
  const copy = [...arr];
  copy[0] = 100;
  console.log(arr, copy); // [1,2,3] [100,2,3]
}
