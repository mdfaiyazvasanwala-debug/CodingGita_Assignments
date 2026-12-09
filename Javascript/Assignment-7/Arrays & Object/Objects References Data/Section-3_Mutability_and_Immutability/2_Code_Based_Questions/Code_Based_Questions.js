// ===== Section 3: Immutability & Mutability =====

// ---------- Code-Based Questions ----------
console.log("--- C5 ---");
var str = "Hello";
str[0] = "h";
console.log(str); // Hello
// Strings are immutable, so the assignment is silently ignored (an error in strict mode).

console.log("--- C6 ---");
var book = { title: "JS" };
Object.freeze(book);
book.title = "JavaScript";
book.pages = 300;
console.log(book); // { title: 'JS' }
// The frozen object cannot be changed or extended.
