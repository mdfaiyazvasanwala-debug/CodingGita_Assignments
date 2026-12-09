// ===== Section 2: Call by Value & Call by Reference (Call by Sharing) =====

// ---------- Code-Based Questions ----------
console.log("--- C5 ---");
function change(x) {
  x = 200;
}
var num = 50;
change(num);
console.log(num); // 50 (x is a copy of the value)

console.log("--- C6 ---");
function update(obj) {
  obj.city = "Delhi";
}
var person = { city: "Jaipur" };
update(person);
console.log(person.city); // Delhi (the property was changed through the shared reference)
