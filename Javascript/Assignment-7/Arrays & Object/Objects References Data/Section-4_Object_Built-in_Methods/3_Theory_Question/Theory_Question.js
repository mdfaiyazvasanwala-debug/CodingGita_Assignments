// ===== Section 4: Useful Object Built-in Methods =====

// ---------- Theory Question ----------
// Q7. Inside an object method, `this` refers to the object that called the method, so the
// method can read or change that object's own properties.
const person = {
  name: "Asha",
  greet() {
    console.log("Hello, I am " + this.name); // this === person
  }
};
person.greet(); // Hello, I am Asha
