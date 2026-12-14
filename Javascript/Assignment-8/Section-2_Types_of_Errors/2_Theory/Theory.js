// Question:

// 1. SYNTAX ERROR - the code breaks the grammar rules of JavaScript. The program does not
//    start at all; the engine reports it before running anything.
//      Example:  console.log("Hello";      ->  SyntaxError: missing ) after argument list
//
// 2. RUNTIME ERROR - the code is written correctly, but fails while it is running.
//    The program stops at that line.
//      Example:  console.log(price);  (price never declared)  ->  ReferenceError: price is not defined
//
// 3. LOGICAL ERROR - the program runs without any error message, but gives a wrong result
//    because the logic is wrong. These are the hardest to find.
//      Example:  let avg = a + b / 2;  gives 20 instead of 15.

try { console.log(price); } catch (e) { console.log("Runtime ->", e.name + ": " + e.message); }
let a = 10, b = 20;
console.log("Logical -> wrong average:", a + b / 2, "| correct:", (a + b) / 2);

try { eval('console.log("Hello";'); } catch (e) { console.log("Syntax ->", e.name + ": " + e.message); }
