// Question:
try {
  undefinedFunction();
} catch (e) {
  console.log("name   :", e.name);
  console.log("message:", e.message);
  console.log("stack  :", e.stack.split("\n")[0]);
}
