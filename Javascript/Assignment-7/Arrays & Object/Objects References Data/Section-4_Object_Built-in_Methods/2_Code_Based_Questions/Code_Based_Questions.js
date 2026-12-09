// ===== Section 4: Useful Object Built-in Methods =====

// ---------- Code-Based Questions ----------
console.log("--- C5 ---");
var car = {
  brand: "Tata",
  model: "Nexon",
  info: function () {
    console.log(this.brand + " " + this.model);
  }
};
car.info(); // Tata Nexon

console.log("--- C6 ---");
var user = { name: "Rohan", age: 22 };
console.log("name" in user);  // true
console.log("city" in user);  // false
