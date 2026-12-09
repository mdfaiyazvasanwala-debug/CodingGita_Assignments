// ===== Section 5: Copying Objects & Arrays =====

// ---------- Code-Based Questions ----------
console.log("--- C5 ---");
var obj1 = { x: 10 };
var obj2 = Object.assign({}, obj1);
obj2.x = 20;
console.log(obj1.x); // 10
console.log(obj2.x); // 20

console.log("--- C6 ---");
var a = [1, 2, 3];
var b = [...a];
b.push(4);
console.log(a); // [ 1, 2, 3 ]
console.log(b); // [ 1, 2, 3, 4 ]
