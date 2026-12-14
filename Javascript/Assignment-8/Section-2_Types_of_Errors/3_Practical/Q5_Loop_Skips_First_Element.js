// Question:

let numbers = [10, 20, 30, 40];


console.log("Wrong output:");
for (let i = 1; i < numbers.length; i++) {
  console.log(numbers[i]);      // 20, 30, 40
}

console.log("Correct output:");
for (let i = 0; i < numbers.length; i++) {
  console.log(numbers[i]);      // 10, 20, 30, 40
}
