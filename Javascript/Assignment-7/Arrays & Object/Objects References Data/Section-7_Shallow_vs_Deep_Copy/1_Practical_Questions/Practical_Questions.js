// ===== Section 7: Shallow Copy vs Deep Copy =====

// ---------- Practical Questions ----------
console.log("--- P1 ---");
{
  const person = { name: "Chetan", address: { city: "Pune" } };
  const shallow = Object.assign({}, person);
  shallow.address.city = "Mumbai";
  console.log(person.address.city); // Mumbai (nested object is shared)
}
console.log("--- P2 ---");
{
  const person = { name: "Chetan", address: { city: "Pune" } };
  const deep = JSON.parse(JSON.stringify(person));
  deep.address.city = "Mumbai";
  console.log(person.address.city); // Pune (fully independent)
}
console.log("--- P3 ---");
{
  const data = { name: "Asha", skills: ["HTML", "CSS"] };
  const shallow = { ...data };
  shallow.skills.push("JS");
  console.log(data.skills); // [ 'HTML', 'CSS', 'JS' ] -> original changed
}
console.log("--- P4 ---");
{
  const original = { name: "Ravi", address: { city: "Delhi" } };
  const shallow = Object.assign({}, original);
  const deep = JSON.parse(JSON.stringify(original));
  shallow.address.city = "Jaipur"; // affects original
  deep.address.city = "Surat";     // does not affect original
  console.log(original.address.city); // Jaipur
  console.log(shallow.address.city, deep.address.city); // Jaipur Surat
}
