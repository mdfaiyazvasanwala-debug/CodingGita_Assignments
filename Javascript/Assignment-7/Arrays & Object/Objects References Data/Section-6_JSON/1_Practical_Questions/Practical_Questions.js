// ===== Section 6: JSON =====

// ---------- Practical Questions ----------
console.log("--- P1 ---");
const person = { name: "Chetan", age: 21, city: "Pune" };
const jsonStr = JSON.stringify(person);
console.log(jsonStr); // {"name":"Chetan","age":21,"city":"Pune"}

console.log("--- P2 ---");
const parsed = JSON.parse(jsonStr);
console.log(parsed.name); // Chetan

console.log("--- P3 ---");
{
  const obj = { name: "Meera", marks: 88 };
  const json = JSON.stringify(obj);
  const back = JSON.parse(json);
  back.marks = 99;
  console.log(obj, back); // original unchanged
}
console.log("--- P4 ---");
{
  const text = '{"name":"Kabir","marks":76}';
  const obj = JSON.parse(text);
  console.log(obj.marks); // 76
}
